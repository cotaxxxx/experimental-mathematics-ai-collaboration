"""Unattended harness: a local Ollama model builds the 6-1 primary bundle with GeoEnclosure 1.0.

Written by the audit (Claude) for the research PC. Standard library only. The harness never edits
the model's code and never adds hints: it sends fixed prompts, saves every reply, runs the model's
code only inside bwrap, and returns the run's output verbatim. Stops at the limits of the request
(REQUEST_DIG_OLLAMA_EXPERIMENT_6_1_TRIAL_20261219.md; v4 for trial 3: streaming, num_predict, tolerant block extraction; v5 for trial 4: --pkg-version).

Usage (research PC):
  python3 ollama_trial_6_1.py --work WORKDIR --pkg EXTRACTED_GE_DIR --design DESIGN.md \
      --request REQUEST_GEMINI_V1.md [--hints HINTS.md] [--model qwen2.5-coder:14b] [--hours 8]
WORKDIR must be a new empty folder. EXTRACTED_GE_DIR contains geoenclosure/, README.md, API.md,
LEDGER_FORMAT.md (the unzipped GeoEnclosure_software_1.0 package).
"""
import argparse, csv, hashlib, json, os, re, subprocess, sys, time, urllib.request, zipfile
from datetime import datetime, timezone, timedelta

JST = timezone(timedelta(hours=9))
COLS = ['i', 'j', 'status', 'h', 'p_u', 'p_s', 'a', 'm_plus', 'm_minus', 'reason']


def now():
    return datetime.now(JST).strftime('%Y-%m-%d %H:%M:%S JST')


def sha(b):
    return hashlib.sha256(b).hexdigest()


class Log:
    def __init__(self, work):
        self.t = open(os.path.join(work, 'transcript.md'), 'a', encoding='utf-8')
        self.s = open(os.path.join(work, 'STUMBLES.md'), 'a', encoding='utf-8')
        self.events = []

    def say(self, who, text):
        self.t.write(f'\n## {now()} — {who}\n\n{text}\n')
        self.t.flush()

    def stumble(self, stage, rnd, kind, detail):
        self.events.append({'time': now(), 'stage': stage, 'round': rnd, 'kind': kind, 'detail': detail[:2000]})
        self.s.write(f'\n### {now()} stage={stage} round={rnd} kind={kind}\n\n```\n{detail[:4000]}\n```\n')
        self.s.flush()


def chat(args, messages, log, who):
    """Stream the reply (v4): cap its length with num_predict and keep any partial reply on timeout."""
    body = json.dumps({'model': args.model, 'messages': messages, 'stream': True,
                       'options': {'num_ctx': args.num_ctx, 'temperature': 0.2,
                                   'num_predict': args.num_predict}}).encode()
    req = urllib.request.Request(args.url + '/api/chat', body, {'Content-Type': 'application/json'})
    t0 = time.time()
    parts, reason = [], None
    try:
        with urllib.request.urlopen(req, timeout=args.reply_timeout) as r:
            for line in r:
                if not line.strip():
                    continue
                msg = json.loads(line)
                parts.append(msg.get('message', {}).get('content', ''))
                if msg.get('done'):
                    reason = msg.get('done_reason')
                    break
                if time.time() - t0 > args.reply_timeout:
                    raise TimeoutError('timed out')
    except Exception as e:
        log.say(f'{who} (PARTIAL, {time.time() - t0:.0f} s, {e!r})', ''.join(parts))
        raise
    reply = ''.join(parts)
    note = ', cut at num_predict' if reason == 'length' else ''
    log.say(f'{who} ({time.time() - t0:.0f} s{note})', reply)
    return reply


def block(text, lang):
    """Fenced block of the given language (v4: tolerant of fences nested inside it).

    markdown: from the first ```markdown line to the last ``` of the reply.
    python: from the last ```python line to the next line that is only ```.
    Falls back to the last fenced block of any language.
    """
    tag = '```' + lang + '\n'
    low = text.lower()
    if lang == 'markdown' and tag in low:
        start = low.index(tag) + len(tag)
        end = text.rfind('```')
        if end > start:
            return text[start:end]
    if lang == 'python' and tag in low:
        start = low.rindex(tag) + len(tag)
        m = re.search(r'^```\s*$', text[start:], re.M)
        return text[start:start + m.start()] if m else text[start:]
    blocks = re.findall(r'```([A-Za-z0-9_+-]*)\n(.*?)```', text, re.S)
    hits = [b for l, b in blocks if l.lower() == lang] or [b for _, b in blocks]
    return hits[-1] if hits else None


def sandbox_cmd(args, run_dir, argv):
    if args.sandbox == 'none':  # only for testing the harness itself, never for the real trial
        return argv
    return ['bwrap', '--ro-bind', '/usr', '/usr', '--symlink', 'usr/bin', '/bin', '--symlink', 'usr/lib', '/lib',
            '--symlink', 'usr/lib64', '/lib64', '--symlink', 'usr/sbin', '/sbin',
            '--ro-bind-try', '/etc/alternatives', '/etc/alternatives', '--proc', '/proc', '--dev', '/dev', '--tmpfs', '/tmp',
            '--ro-bind', args.pkg, args.pkg, '--bind', run_dir, run_dir, '--unshare-all', '--die-with-parent',
            '--chdir', run_dir, '--setenv', 'PYTHONPATH', args.pkg, '--setenv', 'PYTHONDONTWRITEBYTECODE', '1',
            '--setenv', 'HOME', run_dir] + argv


def run(args, run_dir, argv, timeout):
    env = dict(os.environ, PYTHONPATH=args.pkg, PYTHONDONTWRITEBYTECODE='1')
    try:
        p = subprocess.run(sandbox_cmd(args, run_dir, argv), cwd=run_dir, env=env, capture_output=True,
                           text=True, timeout=timeout)
        return p.returncode, p.stdout, p.stderr
    except subprocess.TimeoutExpired as e:
        return 'TIMEOUT', e.stdout or '', e.stderr or ''


def check_trial(out_dir):
    """Structural checks only (no answers): 24 rows per model, columns, statuses, light-ring identity."""
    problems, counts = [], {}
    for m in ('main', 'gamma0'):
        path = os.path.join(out_dir, f'trial_{m}.csv')
        if not os.path.exists(path):
            problems.append(f'missing {os.path.basename(path)}'); continue
        rows = list(csv.DictReader(open(path, encoding='utf-8')))
        if not rows or list(rows[0].keys()) != COLS:
            problems.append(f'{m}: columns must be {COLS}'); continue
        if len(rows) != 24:
            problems.append(f'{m}: {len(rows)} rows, expected 24')
        c = u = 0
        for r in rows:
            if r['status'] == 'COUNTED':
                c += 1
                try:
                    h, pu, ps = int(r['h']), int(r['p_u']), int(r['p_s'])
                except ValueError:
                    problems.append(f'{m} cell ({r["i"]},{r["j"]}): non-integer counts'); continue
                if (h == 2 and pu - ps != 1) or (h == 0 and pu - ps != 0) or h not in (0, 2):
                    problems.append(f'{m} cell ({r["i"]},{r["j"]}): light-ring identity violated h={h} p_u={pu} p_s={ps}')
            elif r['status'] == 'UNDECIDED':
                u += 1
            else:
                problems.append(f'{m}: bad status {r["status"]!r}')
        counts[m] = {'counted': c, 'undecided': u}
    return problems, counts


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--work', required=True); ap.add_argument('--pkg', required=True)
    ap.add_argument('--design', required=True); ap.add_argument('--request', required=True)
    ap.add_argument('--model', default='qwen2.5-coder:14b'); ap.add_argument('--url', default='http://127.0.0.1:11434')
    ap.add_argument('--num-ctx', type=int, default=32768); ap.add_argument('--hours', type=float, default=8)
    ap.add_argument('--reply-timeout', type=int, default=1800); ap.add_argument('--run-timeout', type=int, default=1800)
    ap.add_argument('--num-predict', type=int, default=8192, help='v4: cap on reply length in tokens')
    ap.add_argument('--pkg-version', default='0.3.2', help='v5: expected geoenclosure version in --pkg')
    ap.add_argument('--stage-rounds', type=int, default=8); ap.add_argument('--total-rounds', type=int, default=30)
    ap.add_argument('--sandbox', choices=['bwrap', 'none'], default='bwrap')
    ap.add_argument('--hints', default=None, help='optional extra document (common mistakes sheet), added after API.md')
    args = ap.parse_args()
    args.work, args.pkg = os.path.abspath(args.work), os.path.abspath(args.pkg)
    if os.listdir(args.work):
        sys.exit('work folder must be empty')
    deadline = time.time() + args.hours * 3600
    log = Log(args.work)
    docs = {n: open(p, encoding='utf-8').read() for n, p in (
        ('README.md', os.path.join(args.pkg, 'README.md')), ('API.md', os.path.join(args.pkg, 'API.md')),
        ('DESIGN_EXPERIMENT_6_1.md', args.design), ('REQUEST.md', args.request))}
    if args.hints:  # trial 2: the only change is this one extra document
        docs = {**{k: docs[k] for k in ('README.md', 'API.md')},
                'HINTS_COMMON_MISTAKES.md': open(args.hints, encoding='utf-8').read(),
                **{k: docs[k] for k in ('DESIGN_EXPERIMENT_6_1.md', 'REQUEST.md')}}
    # LEDGER_FORMAT.md (~9k tokens) is left out so that documents + registration + code + output fit num_ctx;
    # API.md documents every public call. Rough token estimate: 4 ASCII chars or 1 other char per token.
    est = sum(sum(1 for c in t if ord(c) < 128) / 4 + sum(1 for c in t if ord(c) >= 128) for t in docs.values())
    if est > args.num_ctx - 12000:
        sys.exit(f'documents too long for num_ctx: about {est:.0f} tokens')
    meta = {'start': now(), 'model': args.model, 'num_ctx': args.num_ctx, 'num_predict': args.num_predict, 'pkg_version': args.pkg_version, 'harness': 'v5', 'sandbox': args.sandbox,
            'docs_sha256': {n: sha(t.encode()) for n, t in docs.items()}, 'docs_tokens_estimate': round(est)}
    try:
        tags = json.loads(urllib.request.urlopen(args.url + '/api/tags', timeout=60).read())
        meta['ollama_models'] = [{k: m.get(k) for k in ('name', 'digest', 'size')} for m in tags.get('models', [])]
        meta['ollama_version'] = json.loads(urllib.request.urlopen(args.url + '/api/version', timeout=60).read())
    except Exception as e:  # recorded, not fatal
        meta['ollama_info_error'] = repr(e)
    pkg_line = ('Use GeoEnclosure software 1.0 (package geoenclosure 0.3.2)' if args.pkg_version == '0.3.2' else
                f'Use the GeoEnclosure package geoenclosure {args.pkg_version} (the design and the request name package '
                f'0.3.2; this trial uses {args.pkg_version}, whose README.md and API.md follow)')
    system = ('You are the maker of the primary bundle of experiment 6-1. ' + pkg_line + ' through its public API only (what API.md documents; never import '
              'modules whose names start with an underscore). Standard library only; no network; nothing can be '
              'installed. LEDGER_FORMAT.md is not included (length); API.md documents every public call. '
              'The documents follow.\n\n' +
              '\n\n'.join(f'===== {n} =====\n{t}' for n, t in docs.items()))
    # Preflight: the sandbox itself must work before any model code is judged.
    pre = os.path.join(args.work, 'preflight'); os.makedirs(pre)
    rc, out, err = run(args, pre, ['python3', '-c', 'import geoenclosure; print(geoenclosure.__version__)'], 120)
    meta['preflight'] = {'exit': rc, 'stdout': out.strip(), 'stderr': err[-2000:]}
    if rc != 0 or out.strip() != args.pkg_version:
        json.dump(meta, open(os.path.join(args.work, 'PREFLIGHT_FAILED.json'), 'w'), indent=1)
        sys.exit(f'sandbox preflight failed: {meta["preflight"]}')
    log.say('SYSTEM (documents; full text)', system)
    total = 0

    def ask(stage, prompt):
        nonlocal total
        if time.time() > deadline:
            raise TimeoutError('total time limit')
        total += 1
        if total > args.total_rounds:
            raise TimeoutError('total round limit')
        log.say(f'HARNESS → model [{stage}]', prompt)
        return chat(args, [{'role': 'system', 'content': system}, {'role': 'user', 'content': prompt}], log, f'MODEL [{stage}]')

    result = {'stages': {}}
    try:
        # 1. derivation
        d = ask('derivation', 'Step 1. From f(x) = 1 - 2x^2/(x^3 + w(x + gamma)) derive the four polynomials H, A, P, M '
                'of DESIGN section 3 yourself (f = H/Q, f\' = 2xA/Q^2, 2f - xf\' = 2P/Q^2, 3ff\' - 2xf\'^2 + xff\'\' = '
                '2xM/Q^3 with Q = x^3 + w(x + gamma)). Show the result and say whether each agrees with the design.')
        open(os.path.join(args.work, 'derivation.md'), 'w', encoding='utf-8').write(d)
        result['stages']['derivation'] = 'reply saved (checked by the audit later)'
        # 2. registration
        reg = None
        for r in range(1, args.stage_rounds + 1):
            reply = ask('registration', 'Step 2. Write REGISTRATION.md as required by the REQUEST (items 1-5: derivation result, '
                        'answers to DESIGN section 3 points 1-5, how each of the six numbers is decided and why it is '
                        'constant over a cell, ledger headers per model, backend stdlib, and exactly 24 trial cells (i, j) '
                        'per model). In the design the polynomials are fixed; use them. Return it in one ```markdown block.')
            reg = block(reply, 'markdown')
            if reg and len(re.findall(r'\(\s*\d+\s*,\s*\d+\s*\)', reg)) >= 24:
                break
            log.stumble('registration', r, 'FORMAT', 'no markdown block or fewer than 24 (i, j) cells found')
            reg = None
        if not reg:
            raise RuntimeError('registration not obtained')
        open(os.path.join(args.work, 'REGISTRATION.md'), 'w', encoding='utf-8').write(reg)
        result['stages']['registration'] = {'sha256': sha(reg.encode())}
        # 3. code and small trial
        prompt = ('Step 3. Write ONE Python file solver.py implementing the primary bundle as registered:\n' + reg +
                  '\n\nRequirements: `python3 solver.py --trial --out OUTDIR` runs the 24 registered cells of both models '
                  '(main and gamma0) on backend stdlib, writes OUTDIR/trial_main.csv and OUTDIR/trial_gamma0.csv with '
                  'columns i,j,status,h,p_u,p_s,a,m_plus,m_minus,reason (24 rows each; status COUNTED or UNDECIDED), '
                  'and writes the GeoEnclosure ledgers with cover.run into new subfolders of OUTDIR. It must stop with an '
                  'exception if the light-ring identity (h=2: p_u-p_s=1; h=0: p_u-p_s=0) fails in a counted cell. '
                  'Return the complete file in one ```python block.')
        code, ok = None, False
        for r in range(1, args.stage_rounds + 1):
            reply = ask('code', prompt)
            new = block(reply, 'python')
            if not new:
                log.stumble('code', r, 'FORMAT', 'no python block'); continue
            code = new
            vdir = os.path.join(args.work, f'code_v{r:02d}'); os.makedirs(vdir)
            open(os.path.join(vdir, 'solver.py'), 'w', encoding='utf-8').write(code)
            if re.search(r'geoenclosure\._|from\s+geoenclosure\s+import\s+_|import\s+geoenclosure\._', code):
                log.stumble('code', r, 'PRIVATE_API', 'uses a module whose name starts with an underscore')
            run_dir = os.path.join(vdir, 'run'); os.makedirs(run_dir)
            open(os.path.join(run_dir, 'solver.py'), 'w', encoding='utf-8').write(code)
            t0 = time.time()
            rc, out, err = run(args, run_dir, ['python3', 'solver.py', '--trial', '--out', 'out'], args.run_timeout)
            open(os.path.join(vdir, 'run_log.txt'), 'w', encoding='utf-8').write(
                f'exit={rc} seconds={time.time() - t0:.1f}\n--- stdout ---\n{out}\n--- stderr ---\n{err}\n')
            problems = [] if rc == 0 else [f'exit code {rc}']
            counts = {}
            if rc == 0:
                problems, counts = check_trial(os.path.join(run_dir, 'out'))
            if not problems:
                ok = True
                result['stages']['trial'] = {'version': r, 'counts': counts, 'seconds': round(time.time() - t0, 1)}
                break
            kind = 'TIMEOUT' if rc == 'TIMEOUT' else ('EXCEPTION' if rc != 0 else 'OUTPUT')
            tail = (err or out)[-4000:]
            log.stumble('code', r, kind, '\n'.join(problems) + '\n' + tail)
            prompt = ('Your solver.py was run as `python3 solver.py --trial --out out` (no network, only the standard '
                      'library and geoenclosure). Result:\n' + '\n'.join(problems) + '\n--- output (last part) ---\n' +
                      tail + '\n--- your current solver.py ---\n```python\n' + code + '\n```\n'
                      'Fix it and return the complete corrected file in one ```python block.')
        result['stages']['code'] = {'passed_trial': ok, 'versions': len([d for d in os.listdir(args.work) if d.startswith('code_v')])}
    except Exception as e:
        result['stopped'] = repr(e)
        log.stumble('harness', total, 'STOP', repr(e))
    meta['end'], meta['rounds'] = now(), total
    result['meta'] = meta
    result['stumbles'] = log.events
    json.dump(result, open(os.path.join(args.work, 'RESULT.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    log.t.close(); log.s.close()
    files = sorted(os.path.relpath(os.path.join(dp, f), args.work) for dp, _, fs in os.walk(args.work) for f in fs)
    with open(os.path.join(args.work, 'SHA256SUMS.txt'), 'w') as f:
        for p in files:
            f.write(f'{sha(open(os.path.join(args.work, p), "rb").read())}  {p}\n')
    zpath = args.work.rstrip('/') + '.zip'
    with zipfile.ZipFile(zpath, 'w', zipfile.ZIP_DEFLATED) as z:
        for p in files + ['SHA256SUMS.txt']:
            z.write(os.path.join(args.work, p), p)
    print(json.dumps({'zip': zpath, 'sha256': sha(open(zpath, 'rb').read()), 'stopped': result.get('stopped'),
                      'trial': result['stages'].get('trial'), 'rounds': total}, ensure_ascii=False))


if __name__ == '__main__':
    main()
