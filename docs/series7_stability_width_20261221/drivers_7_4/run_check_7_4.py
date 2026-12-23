#!/usr/bin/env python3
"""GeoEnclosure experiment 7-4, driver of the CHECKER bundle (Muse, 7-3 v2.1).

The bundle is not modified.  The only input from the primary side is
points.csv (k, i, g_neg, g_pos).  This driver
  1. follows the valley itself, from the bundle's certified_reference(), with
     the bundle's newton_valley (float, lattice radius R_CONT = 750), using the
     g values of points.csv as way points;                 -> state/walk_*.json
  2. hands each point to the bundle's certify_valley.      -> cells_check.csv,
                                                              check_log.jsonl
P / N / U are the bundle's own labels.  The driver can only lower a label to
U, by the guard below; it never makes a P or an N.

Module variables of solver.py set from here (recorded for every stage):
  REF           the seven reference lengths -> the lengths of the column's
                valley at g_neg; y is rewritten to the same physical point and
                the tuple cache is emptied
  _TUPLE_CACHE  SmallCache: keeps radius 750 and the newest other radius
  RHO_TRIES     and the argument R_override, by STAGES, the same for all
Stages are tried in order, whatever the reason of a U, until P or N.

Guard: DESIGN_V2.md sec. 4 justifies the rounding margin MARGIN = 1e-9 by
(n + 200) u <= 1e-9, n = terms summed.  Stages 2-4 use more terms than the
1.4e6 assumed there, so n is recorded and a stage whose n breaks this
inequality would be turned into U (MARGIN_COUNT).

usage: python3 -B run_check_7_4.py MODE --bundle DIR --points points.csv
                                   --out DIR [--jobs N]
  MODE  walk        only step 1
        trial       the 7 trial columns, and the 3 columns k = -11, 0, 10
                    also without replacing REF (rebase_check.csv)
        production  all columns (--judge-approved TEXT)
Every point is saved on its own; a stopped run continues where it was.
"""
import sys
sys.dont_write_bytecode = True
import argparse, csv, hashlib, importlib.util, json, math, os, pathlib, platform, resource, time
from concurrent.futures import ProcessPoolExecutor, as_completed
from fractions import Fraction

SOLVER_SHA = '3753472401d3c734b999c64f01d63828d65b1a34776fb00a471301d785fe423d'
KMIN, KMAX = -100, 99
TRIAL = (-100, -50, -11, 0, 10, 50, 99)
SAME = (-11, 0, 10)                 # also run with the original REF
JUMP = 0.05                         # largest accepted change of a log length
PARTS = (1, 2, 4, 8, 16, 32, 64)    # subdivisions of a step
STAGES = ((1, None, None), (2, 2800.0, (0.01, 0.003)),
          (3, 3200.0, (0.01, 0.003)), (4, 3600.0, (0.01, 0.003)))

class SmallCache(dict):
    """after run_lowmem_7_3.py (audit): a pure cache, a dropped table is rebuilt"""
    KEEP = (750,)
    def __setitem__(self, key, value):
        for k in [k for k in self if k not in self.KEEP and k != key]:
            del self[k]
        super().__setitem__(key, value)

def sha(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
def dump(path, obj):
    path = pathlib.Path(path); tmp = path.with_name(path.name + '.tmp')
    with open(tmp, 'w') as f:
        json.dump(obj, f, sort_keys=True, allow_nan=False); f.write('\n'); f.flush(); os.fsync(f.fileno())
    os.replace(tmp, path)
def read(path): return json.loads(pathlib.Path(path).read_text())
def rss(): return round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1048576, 3)
def n1_of(k): return Fraction(2, 3) + Fraction(4 * k, 3)

_S = None
def load(bundle):
    global _S
    if _S is None:
        path = pathlib.Path(bundle) / 'solver.py'
        if sha(path) != SOLVER_SHA:
            raise SystemExit('solver.py hash mismatch')
        spec = importlib.util.spec_from_file_location('solver73', path)
        _S = importlib.util.module_from_spec(spec); sys.modules['solver73'] = _S
        spec.loader.exec_module(_S)
        _S._TUPLE_CACHE = SmallCache()
        _S.REF_ORIGINAL = tuple(_S.REF); _S.RHO_DEFAULT = tuple(_S.RHO_TRIES)
    return _S

def lengths(S, y): return [S.REF[m] * math.exp(y[m]) for m in range(7)]
def set_ref(S, y, ref):
    """same physical point y, written with the reference lengths ref"""
    L = lengths(S, y)
    S.REF = list(ref); S._TUPLE_CACHE = SmallCache()
    return [0.0 if L[m] == S.REF[m] else math.log(L[m] / S.REF[m]) for m in range(7)] + list(y[7:])

def points(path):
    P = {}
    for r in csv.DictReader(open(path, newline='')):
        k = int(r['k'])
        if int(r['i']) != k + 11: raise SystemExit(f'points.csv: i != k + 11 at k={k}')
        if r['g_neg'] != '':
            a, b = int(r['g_neg']), int(r['g_pos'])
            if b != a + 8 or (a - 78800 - (6 if (k + 11) % 2 else 2)) % 8:
                raise SystemExit(f'points.csv: not two neighbours of the lattice at k={k}')
            P[k] = (a, b)
    return P

# ------------------------------------------------- 1. following the valley
def follow(S, y, na, ga, nb, gb):
    for parts in PARTS:
        z = y
        for t in range(1, parts + 1):
            w, V, ok, emin, kind = S.newton_valley(z, na + (nb - na) * t / parts, ga + (gb - ga) * t / parts)
            if not ok or max(abs(w[m] - z[m]) for m in range(7)) > JUMP:
                break
            z = w
        else:
            return z, parts
    return None, None

def walk(bundle, pts, out, sign, y_ref, only_zero=False):
    """k = 0, sign, 2 sign, ... ; each column starts from the last one found"""
    S = load(bundle); st = pathlib.Path(out) / 'state'; prev = None
    for k in range(0, (KMAX if sign > 0 else KMIN) + sign, sign):
        path = st / f'walk_{k:+04d}.json'
        if path.exists():
            rec = read(path)
        elif k not in pts:
            rec = {'k': k, 'found': False, 'reason': 'no point in points.csv'}; dump(path, rec)
        else:
            if prev is None:
                y, n0, g0 = list(y_ref), 2 / 3, 79966.0
            else:
                S.REF = list(prev['REF']); S._TUPLE_CACHE = SmallCache()
                y, n0, g0 = prev['y_neg'], float(n1_of(prev['k'])), float(prev['g_neg'])
            n = float(n1_of(k)); a, b = pts[k]
            yn, p1 = follow(S, y, n0, g0, n, float(a))
            yp, p2 = follow(S, yn, n, float(a), n, float(b)) if yn else (None, None)
            if yp is None:
                rec = {'k': k, 'found': False, 'reason': 'WALK_LOST'}
            else:
                ref = lengths(S, yn); Lp = lengths(S, yp)
                yn = set_ref(S, yn, ref)
                rec = {'k': k, 'found': True, 'reason': '', 'g_neg': a, 'g_pos': b, 'REF': ref, 'y_neg': yn,
                       'y_pos': [math.log(Lp[m] / ref[m]) for m in range(7)] + list(yp[7:]), 'parts': [p1, p2]}
            dump(path, rec)
        if rec['found']: prev = rec
        if only_zero: break

# ------------------------------------------------------------- 2. evidence
def point(bundle, out, k, side, rebase):
    S = load(bundle); w = read(pathlib.Path(out) / 'state' / f'walk_{k:+04d}.json'); g = w['g_' + side]
    S.REF = list(w['REF']); S._TUPLE_CACHE = SmallCache(); y0 = list(w['y_' + side])
    if not rebase: y0 = set_ref(S, y0, S.REF_ORIGINAL)
    log = []
    for stage, R, rho in STAGES:
        t = time.time(); S.RHO_TRIES = list(rho or S.RHO_DEFAULT)
        try:
            c = S.certify_valley(list(y0), n1_of(k), g, R_override=R)
        except (ArithmeticError, ValueError) as exc:
            c = {'status': 'U', 'v': None, 'reason': f'EXCEPTION {type(exc).__name__}: {exc}', 'R': R}
        n = (c.get('npts') or 0) // 2          # z > 0 half; the doubling is exact
        status, reason = c['status'], c['reason']
        if (n + 200) * 2.0 ** -53 > S.MARGIN and status != 'U':
            status, reason = 'U', 'MARGIN_COUNT'
        v = c.get('v')
        log.append({'k': k, 'i': k + 11, 'j': (g - 78800 - (6 if (k + 11) % 2 else 2)) // 8, 'g_eff': g,
                    'side': side, 'rebase': rebase, 'stage': stage, 'R_override': R, 'RHO_TRIES': S.RHO_TRIES,
                    'REF': S.REF, 'status': status, 'bundle_status': c['status'], 'reason': reason,
                    'v_lo': S.fmt_lo(v[0]) if v else '', 'v_hi': S.fmt_hi(v[1]) if v else '',
                    'v_hex': [x.hex() for x in v] if v else None, 'R': c.get('R'), 'rho': c.get('rho'),
                    'npts': c.get('npts'), 'rounding_bound': (n + 200) * 2.0 ** -53,
                    'contraction': c.get('contraction'), 'y_start': y0, 'y': c.get('y'),
                    'seconds': round(time.time() - t, 2), 'peak_gb': rss()})
        if status != 'U': break
    dump(pathlib.Path(out) / 'state' / f'cell_{k:+04d}_{side}{"" if rebase else "_origref"}.json', log)
    return k, side, rebase, status, stage, round(sum(r['seconds'] for r in log)), rss()

def write_results(out, ks, pts, same):
    st = out / 'state'; rows = []; logs = []
    for k in ks:
        w = read(st / f'walk_{k:+04d}.json')
        for m, side in enumerate(('neg', 'pos')):
            if not w['found']:
                g = pts[k][m] if k in pts else ''
                j = (g - 78800 - (6 if (k + 11) % 2 else 2)) // 8 if g != '' else ''
                rows.append([k, k + 11, j, g, 'U', '', '', w['reason'], '', '', '']); continue
            log = read(st / f'cell_{k:+04d}_{side}.json'); logs += log; r = log[-1]
            rows.append([k, k + 11, r['j'], r['g_eff'], r['status'], r['v_lo'], r['v_hi'], r['reason'],
                         r['stage'], r['R'], '' if r['rho'] is None else r['rho']])
    comp = []
    for k in same:
        for side in ('neg', 'pos'):
            a = read(st / f'cell_{k:+04d}_{side}.json'); b = read(st / f'cell_{k:+04d}_{side}_origref.json'); logs += b
            for x in a:
                for y in b:
                    if x['stage'] == y['stage'] and x['v_hex'] and y['v_hex']:
                        p, q = [[float.fromhex(h) for h in z['v_hex']] for z in (x, y)]
                        comp.append([k, side, x['stage'], x['status'], y['status'], x['v_lo'], x['v_hi'], y['v_lo'],
                                     y['v_hi'], max(p[0], q[0]) <= min(p[1], q[1])])
    def put(name, head, body):
        with open(out / name, 'w', newline='') as f:
            w = csv.writer(f, lineterminator='\n'); w.writerow(head); w.writerows(body)
    put('cells_check.csv', ['k', 'i', 'j', 'g_eff', 'status', 'v_lo', 'v_hi', 'reason', 'stage', 'R', 'rho'], rows)
    if same:
        put('rebase_check.csv', ['k', 'side', 'stage', 'status_rebased', 'status_original', 'v_lo_rebased', 'v_hi_rebased',
                                 'v_lo_original', 'v_hi_original', 'overlap'], comp)
    with open(out / 'check_log.jsonl', 'w') as f:
        for r in logs: f.write(json.dumps(r, sort_keys=True) + '\n')

def main():
    a = argparse.ArgumentParser(); a.add_argument('mode', choices=['walk', 'trial', 'production'])
    for n in ('--bundle', '--points', '--out'): a.add_argument(n, required=True)
    a.add_argument('--jobs', type=int, default=1); a.add_argument('--judge-approved', default='')
    a = a.parse_args(); t0 = time.time()
    if a.mode == 'production' and not a.judge_approved: raise SystemExit('production needs --judge-approved')
    bundle = pathlib.Path(a.bundle).resolve(); out = pathlib.Path(a.out).resolve(); st = out / 'state'
    st.mkdir(parents=True, exist_ok=True); pts = points(a.points)
    note = {'mode': a.mode, 'python': sys.version, 'machine': platform.platform(), 'jobs': a.jobs,
            'sha256': {'solver.py': SOLVER_SHA, 'driver': sha(__file__), 'points.csv': sha(a.points)},
            'started_utc': time.strftime('%Y-%m-%d %H:%M:%S', time.gmtime()), 'judge_approved': a.judge_approved}
    if (out / 'points_sha256.txt').exists():
        if (out / 'points_sha256.txt').read_text() != sha(a.points):
            raise SystemExit('points.csv changed since this output folder was started')
    else: (out / 'points_sha256.txt').write_text(sha(a.points))
    S = load(bundle)
    if not (st / 'reference.json').exists():
        dump(st / 'reference.json', S.certified_reference())     # raises unless P
    y_ref = read(st / 'reference.json'); print('reference P', round(time.time() - t0, 1), 's', flush=True)
    walk(bundle, pts, out, 1, y_ref, only_zero=True)
    with ProcessPoolExecutor(2) as ex:
        for f in [ex.submit(walk, bundle, pts, out, s, y_ref) for s in (1, -1)]: f.result()
    note['walk_done_seconds'] = round(time.time() - t0, 1)
    lost = [k for k in range(KMIN, KMAX + 1) if not read(st / f'walk_{k:+04d}.json')['found']]
    print('walk done', note['walk_done_seconds'], 's; columns not reached:', lost, flush=True)
    note['columns_not_reached'] = lost
    if a.mode != 'walk':
        ks = list(TRIAL) if a.mode == 'trial' else list(range(KMIN, KMAX + 1))
        same = SAME if a.mode == 'trial' else ()
        jobs = [(k, s, True) for k in sorted(ks, key=lambda k: -abs(k)) for s in ('neg', 'pos') if k not in lost]
        jobs += [(k, s, False) for k in same for s in ('neg', 'pos') if k not in lost]
        jobs = [q for q in jobs if not (st / f'cell_{q[0]:+04d}_{q[1]}{"" if q[2] else "_origref"}.json').exists()]
        with ProcessPoolExecutor(a.jobs, max_tasks_per_child=1) as ex:
            for f in as_completed([ex.submit(point, bundle, out, *q) for q in jobs]):
                print('k=%d %s rebase=%s %s stage %d %d s peak %.2f GB' % f.result(), time.strftime('%H:%M:%S'), flush=True)
        write_results(out, ks, pts, [k for k in same if k not in lost])
    note['wall_seconds'] = round(time.time() - t0, 1)
    dump(out / f'run_check_{a.mode}_{time.strftime("%Y%m%dT%H%M%S", time.gmtime())}.json', note)
    print('done', note['wall_seconds'], 's', flush=True)

if __name__ == '__main__':
    main()
