#!/usr/bin/env python3
"""GeoEnclosure experiment 7-4, driver of the PRIMARY bundle (Codex, 7-3 v2).

The bundle is not modified.  This driver
  1. picks, in floating point, two neighbouring lattice values g_neg, g_pos =
     g_neg + 8 per column k with V < 0 and V > 0 on the followed valley, using
     only the bundle's solver.stationary;           -> points.csv
  2. hands each point to the bundle's cert(y,'main',i,j) under
     en.precision(128, backend='stdlib').           -> cells_primary.csv,
                                                       ledger_primary.jsonl
P / N / U are the bundle's own labels; nothing here decides a label.
solver.mainrow and the edge code are not used.

Columns: n1 = 2/3 + 4k/3, i = k + 11, k = -100..99.
g_eff = 78800 + 8 j + c, c = 6 (i odd) or 2 (i even); i and j may be negative.

usage: python3 -B run_primary_7_4.py MODE --bundle DIR --out DIR [--jobs N]
  MODE  points      float selection of the points, all 200 columns
        trial       anchor + evidence for the 7 trial columns
        production  anchor + evidence for all columns (--judge-approved TEXT)
        replay      re-evaluate every certificate in the ledger with the
                    bundle's own verify.replay (no new search)
Every column is saved on its own; a stopped run continues where it was.
"""
import sys
sys.dont_write_bytecode = True
import argparse, csv, hashlib, json, math, os, pathlib, platform, resource, subprocess, time
from concurrent.futures import ProcessPoolExecutor, as_completed
from fractions import Fraction as Q

SHA = {'solver.py': '5124d0ed28823130127db0d24d81d28b275ef35554c62848265df181a0cc4476',
       'model.py': '00b29954a0985f45d30546f75e9e1fcebd5519142fbd42af0393f357bbbab1a7',
       'lattice.cpp': 'f5fda889555a11db721e29025d0d807eafd1081fb3f38cbbdba321f9abef6efc',
       'run.py': 'e6c94e4e5c168cd8ca686076b98ada3801acacc635722dd4103e36d8ec3df5ca',
       'verify.py': '324c76b64da91d9a4e35f5f7317f88e7c170d57698b05bf02081d474d70b7f05',
       'build.sh': '6cb22fb110e14590a47cbe0fd09df832732d8abf30e10c977e6e7ac3336ee7a8',
       'geoenclosure-0.6.0.zip': 'b6ec8fe10672c962af8aa1131cbd7de2f325cc18704153582f3c3e8829827c0a'}
KMIN, KMAX = -100, 99
TRIAL = (-100, -50, -11, 0, 10, 50, 99)
JUMP = 0.05            # largest accepted change of any log length in one step
PARTS = (1, 2, 4, 8, 16, 32, 64)   # subdivisions of a step
MOVE = 120             # largest move in g while bracketing the sign change
TRIES = 60             # bracketing moves per column

def n1_of(k): return Q(2, 3) + Q(4 * k, 3)
def c_of(k): return 6 if (k + 11) % 2 else 2
def j_of(k, g):
    q = Q(g - 78800 - c_of(k), 8)
    if q.denominator != 1:
        raise ValueError(f'g={g} is not on the lattice of column k={k}')
    return int(q)
def snap(k, g):
    """largest lattice value of column k that is <= g"""
    return 78800 + c_of(k) + 8 * math.floor((g - 78800 - c_of(k)) / 8)

def sha(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
def dump(path, obj):
    path = pathlib.Path(path); tmp = path.with_name(path.name + '.tmp')
    with open(tmp, 'w') as f:
        json.dump(obj, f, ensure_ascii=False, sort_keys=True, allow_nan=False)
        f.write('\n'); f.flush(); os.fsync(f.fileno())
    os.replace(tmp, path)
def read(path): return json.loads(pathlib.Path(path).read_text())
def rss(): return round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1048576, 3)

_S = None
def load(bundle):
    """import the unmodified bundle after checking its hashes"""
    global _S
    if _S is None:
        for name, want in SHA.items():
            if sha(pathlib.Path(bundle) / name) != want:
                raise SystemExit(f'hash mismatch: {name}')
        if not (pathlib.Path(bundle) / 'lattice.so').exists():
            raise SystemExit('lattice.so missing: run build.sh of the bundle first')
        sys.path.insert(0, str(bundle))
        import solver, run
        solver.decimals = run.decimals        # the bundle's outward 18-digit form
        _S = solver
    return _S

# ------------------------------------------------ 1. points (floating point)
def shift(S, x, y):
    a, b = S.phys(x), S.phys(y)
    return max(abs(math.log(b[m] / a[m])) for m in range(7))
def follow(S, x, na, ga, nb, gb):
    """valley at (na,ga) -> (nb,gb) on a straight line; (y, V, parts) or None"""
    for parts in PARTS:
        y = x; E = None
        for t in range(1, parts + 1):
            z, E, r = S.stationary(y, na + (nb - na) * Q(t, parts), Q(ga) + Q(gb - ga) * Q(t, parts))
            if z is None or shift(S, y, z) > JUMP:
                break
            y = z
        else:
            return y, E.v, parts
    return None
def bracket(S, k, x, n0, g0, target):
    """find g with V(g) < 0 < V(g+8), entering column k near target"""
    n = n1_of(k); g = snap(k, target)
    r = follow(S, x, n0, g0, n, g)
    if r is None:
        return {'reason': f'valley lost on the way into the column (g={g})'}
    x, V, most = r
    for moves in range(TRIES):
        r = follow(S, x, n, g, n, g + 8)
        if r is None and V < 0:
            return {'reason': f'valley lost between g={g} and {g + 8} while V<0'}
        if r is not None:
            y, W, parts = r; most = max(most, parts)
            if V < 0 < W:
                return {'reason': '', 'g_neg': g, 'g_pos': g + 8, 'x_neg': x, 'x_pos': y,
                        'V_neg_float': V, 'V_pos_float': W, 'moves': moves, 'max_parts': most,
                        'root_float': g + 8 * V / (V - W)}
        slope = (W - V) / 8 if r is not None else 0.0
        step = snap(k, g - V / slope) - g if slope > 0 else (-8 if V >= 0 else 8)
        step = max(-MOVE, min(MOVE, step))
        if step == 0: step = -8 if V >= 0 else 8
        r = follow(S, x, n, g, n, g + step)
        if r is None:
            return {'reason': f'valley lost between g={g} and {g + step}'}
        x, V, parts = r; most = max(most, parts); g += step
    return {'reason': 'no sign change found within the fixed number of moves'}

def walk(bundle, out, sign, only_zero=False):
    """columns 0, sign, 2 sign, ... ; each starts from the last column found"""
    S = load(bundle); st = pathlib.Path(out) / 'state'
    with S.en.precision(128, backend='stdlib'):
        last = []          # up to two last found columns
        for m in range(0, (KMAX if sign > 0 else -KMIN) + 1):
            k = sign * m; path = st / f'points_{k:+04d}.json'
            if path.exists():
                rec = read(path)
            elif k == 0 and sign < 0:
                raise SystemExit('column 0 must be done first')
            else:
                t = time.time()
                if not last:
                    x, E, r = S.stationary(S.anchor_initial(), Q(2, 3), Q(79966))
                    if x is None: raise SystemExit('reference valley not found')
                    start = (x, Q(2, 3), 79966, 79966)
                else:
                    p = last[-1]; target = p['root_float']
                    if len(last) == 2:
                        a = last[0]
                        target += (p['root_float'] - a['root_float']) * (k - p['k']) / (p['k'] - a['k'])
                    start = (p['x_neg'], n1_of(p['k']), p['g_neg'], target)
                rec = {'k': k, **bracket(S, k, *start)}
                rec['seconds'] = round(time.time() - t, 3)
                dump(path, rec)
            if not rec['reason']:
                last = (last + [rec])[-2:]
            if only_zero:
                break
    return sign, rss()

def write_points(out):
    rows = []
    for k in range(KMIN, KMAX + 1):
        r = read(out / 'state' / f'points_{k:+04d}.json')
        rows.append([k, k + 11, r.get('g_neg', ''), r.get('g_pos', '')])
    with open(out / 'points.csv', 'w', newline='') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(['k', 'i', 'g_neg', 'g_pos']); w.writerows(rows)
    with open(out / 'points_log.jsonl', 'w') as f:
        for k in range(KMIN, KMAX + 1):
            f.write(json.dumps(read(out / 'state' / f'points_{k:+04d}.json'), sort_keys=True) + '\n')

def check_mapping(S, out):
    """the n1 and g that the bundle's make_eval builds from (i, j), read back
    from the function it returns, are exactly those of points.csv"""
    count = 0
    for row in csv.DictReader(open(out / 'points.csv')):
        k = int(row['k'])
        for key in ('g_neg', 'g_pos'):
            if row[key] == '': continue
            g = int(row[key]); fn = S.make_eval('main', k + 11, j_of(k, g), False)
            have = dict(zip(fn.__code__.co_freevars, (c.cell_contents for c in fn.__closure__)))
            if have['n1'] != n1_of(k) or have['g'] != Q(g) or have['edge'] is not False:
                raise SystemExit(f'(i,j) mapping wrong at k={k}, g={g}')
            count += 1
    return count

# ------------------------------------------------------------ 2. evidence
def anchor(bundle):
    S = load(bundle); t = time.time()
    with S.en.precision(128, backend='stdlib'):
        x, E, s = S.stationary(S.anchor_initial(), Q(2, 3), Q(79966))
        if x is None:
            return {'kind': 'anchor', 'i': 11, 'j': 145, 'status': 'U', 'reason': 'no float valley', 'search': [s]}
        c = S.cert(x, 'main', 11, 145)
        return {'kind': 'anchor', 'i': 11, 'j': 145, 'approx': x, 'physical': S.phys(x), 'approx_value': E.v,
                'search': [s], 'reason': S.cert_reason(c), **c, 'time': time.time() - t}

def column(bundle, out, k):
    """same record as the 'main' rows of the 7-3 ledger, for the two points"""
    S = load(bundle); p = read(pathlib.Path(out) / 'state' / f'points_{k:+04d}.json'); rows = []
    i, n = k + 11, n1_of(k)
    with S.en.precision(128, backend='stdlib'):
        for side in ('neg', 'pos'):
            t = time.time(); g = Q(p['g_' + side]); j = j_of(k, p['g_' + side]); seed = p['x_' + side]
            y, E, s = S.stationary(seed, n, g)
            r = {'kind': 'main', 'i': i, 'j': j, 'seed': {'n1': str(n), 'g': str(g), 'point': seed},
                 'search': [{'n1': str(n), 'g': str(g), **s}]}
            if y is None:
                r.update(status=s['code'], reason=s['reason'])
            else:
                c = S.cert(y, 'main', i, j)
                r.update(reason=S.cert_reason(c), approx=y, approx_value=E.v, **c)
            r['time'] = time.time() - t; rows.append(r)
    dump(pathlib.Path(out) / 'state' / f'cert_{k:+04d}.json', {'k': k, 'rows': rows, 'peak_gb': rss()})
    return k, [r['status'] for r in rows], sum(r['time'] for r in rows), rss()

def write_results(S, out, ks, anc):
    with open(out / 'cells_primary.csv', 'w', newline='') as f, open(out / 'ledger_primary.jsonl', 'w') as led:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['k', 'i', 'j', 'g_eff', 'status', 'v_lo', 'v_hi', 'reason'])
        put = lambda o: led.write(json.dumps(o, ensure_ascii=False, sort_keys=True, allow_nan=False) + '\n')
        put({'kind': 'header', 'format': 'experiment7-4/primary-1', 'evidence_grade': 'DIAGNOSTIC_ONLY',
             'bundle_sha256': SHA, 'columns': ks,
             'scope': 'local followed valley only; X is not a proof of absence; U unresolved'})
        put(anc)
        for k in ks:
            p = read(out / 'state' / f'points_{k:+04d}.json')
            if p['reason']:
                w.writerow([k, k + 11, '', '', '', '', '', 'NO_POINT: ' + p['reason']]); continue
            for r in read(out / 'state' / f'cert_{k:+04d}.json')['rows']:
                put(r); lo = hi = ''
                if r.get('attempts'):
                    a = r['attempts'][-1]['v']
                    lo, hi = S.decimals(a[0], 'down'), S.decimals(a[1], 'up')
                w.writerow([k, r['i'], r['j'], 78800 + 8 * r['j'] + c_of(k), r['status'], lo, hi, r['reason']])

def replay_one(bundle, line):
    load(bundle); import verify
    return verify.replay(json.loads(line))

def main():
    a = argparse.ArgumentParser()
    a.add_argument('mode', choices=['points', 'trial', 'production', 'replay'])
    a.add_argument('--bundle', required=True); a.add_argument('--out', required=True)
    a.add_argument('--jobs', type=int, default=2); a.add_argument('--judge-approved', default='')
    a = a.parse_args(); t0 = time.time()
    if a.mode == 'production' and not a.judge_approved:
        raise SystemExit('production needs --judge-approved')
    bundle = pathlib.Path(a.bundle).resolve(); out = pathlib.Path(a.out).resolve()
    (out / 'state').mkdir(parents=True, exist_ok=True)
    S = load(bundle)
    note = {'mode': a.mode, 'python': sys.version, 'machine': platform.platform(), 'jobs': a.jobs,
            'cxx': subprocess.run(['c++', '--version'], capture_output=True, text=True).stdout.splitlines()[0],
            'sha256': {**SHA, 'lattice.so': sha(bundle / 'lattice.so'), 'driver': sha(__file__)},
            'started_utc': time.strftime('%Y-%m-%d %H:%M:%S', time.gmtime()), 'judge_approved': a.judge_approved}
    pool = lambda: ProcessPoolExecutor(a.jobs, max_tasks_per_child=1)
    if a.mode == 'points':
        if not (out / 'state' / 'points_+000.json').exists():
            walk(bundle, out, 1, only_zero=True)
        with ProcessPoolExecutor(2) as ex:
            note['walk'] = [f.result() for f in [ex.submit(walk, bundle, out, s) for s in (1, -1)]]
        write_points(out)
        note['mapping_checked_points'] = check_mapping(S, out)
    elif a.mode == 'replay':
        lines = [l for l in open(out / 'ledger_primary.jsonl') if json.loads(l)['kind'] != 'header']
        with pool() as ex:
            res = [f.result() for f in [ex.submit(replay_one, bundle, l) for l in lines]]
        for r in res: print('replayed', r)
        note['replayed'] = res
    else:
        note['mapping_checked_points'] = check_mapping(S, out)
        if not (out / 'anchor.json').exists():
            dump(out / 'anchor.json', anchor(bundle))
        anc = read(out / 'anchor.json'); print('anchor', anc['status'], flush=True)
        if anc['status'] != 'P':
            raise SystemExit('STOP: the reference point is not P')
        ks = list(TRIAL) if a.mode == 'trial' else list(range(KMIN, KMAX + 1))
        todo = [k for k in ks if not read(out / 'state' / f'points_{k:+04d}.json')['reason']
                and not (out / 'state' / f'cert_{k:+04d}.json').exists()]
        note['columns'] = []
        with pool() as ex:
            for f in as_completed([ex.submit(column, bundle, out, k) for k in todo]):
                r = f.result(); note['columns'].append(r); print('column', *r, flush=True)
        write_results(S, out, ks, anc)
    note['wall_seconds'] = round(time.time() - t0, 1); note['parent_peak_gb'] = rss()
    dump(out / f'run_primary_{a.mode}_{time.strftime("%Y%m%dT%H%M%S", time.gmtime())}.json', note)
    print({k: note[k] for k in ('wall_seconds', 'parent_peak_gb', 'mapping_checked_points') if k in note})

if __name__ == '__main__':
    main()
