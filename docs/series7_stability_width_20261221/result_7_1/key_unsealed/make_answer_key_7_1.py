# Sealed answer of Experiment 7-1, check model gamma = 0: f0 = 1 - 2x/(x^2 + w).
# Exact rational arithmetic only (Python standard library). Usage: python3 -I make_answer_key_7_1.py OUTDIR
import sys, itertools, json
from fractions import Fraction as Fr
# ---- exact polynomial tools ----
def trim(p):
    p=list(p)
    while len(p)>1 and p[-1]==0: p.pop()
    return p
def add(a,b): n=max(len(a),len(b)); return trim([(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0) for i in range(n)])
def mul(a,b):
    r=[Fr(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b): r[i+j]+=x*y
    return trim(r)
def sc(c,a): return trim([c*x for x in a])
def ev(p,x):
    r=Fr(0)
    for c in reversed(p): r=r*x+c
    return r
def deriv(p): return trim([i*p[i] for i in range(1,len(p))]) if len(p)>1 else [Fr(0)]
def divmod_(a,b):
    a=trim(a); b=trim(b); q=[Fr(0)]*max(1,len(a)-len(b)+1); r=list(a)
    while len(r)>=len(b) and any(r):
        c=r[-1]/b[-1]; s=len(r)-len(b); q[s]=c
        for i,x in enumerate(b): r[i+s]-=c*x
        r=trim(r[:-1]) if len(r)>1 else [Fr(0)]
        if len(r)<len(b): break
    return trim(q),trim(r)
def resultant(a,b):
    a=trim(a); b=trim(b)
    if len(b)==1: return b[0]**(len(a)-1) if len(a)>1 else Fr(1)
    if len(a)<len(b): 
        s=(-1)**((len(a)-1)*(len(b)-1)); return s*resultant(b,a)
    _,r=divmod_(a,b)
    if r==[0] or (len(r)==1 and r[0]==0): return Fr(0)
    da,db,dr=len(a)-1,len(b)-1,len(r)-1
    return (-1)**(da*db)*b[-1]**(da-dr)*resultant(b,r)
def polys(w):
    w=Fr(w); x=[Fr(0),Fr(1)]; s=mul(x,x); u=add(s,[w]); um2x=add(u,[0,-2]); smw=add(s,[-w]); t3=add([3*w],sc(-1,s))
    S=add(add(sc(6,mul(mul(u,um2x),smw)), sc(-8,mul(x,mul(smw,smw)))), sc(4,mul(s,mul(um2x,t3))))
    H=[w,Fr(-2),Fr(1)]; A=smw; L=[w*w,-w,2*w,Fr(-3),Fr(1)]
    return {'S':S,'H':H,'A':A,'L':L}
def sturm(p):
    ch=[trim(p),deriv(p)]
    while len(ch[-1])>1 or ch[-1][0]!=0:
        _,r=divmod_(ch[-2],ch[-1]); r=sc(-1,r)
        if r==[0] or (len(r)==1 and r[0]==0): break
        ch.append(r)
    return ch
def nroots(p,lo,hi):  # distinct real roots in (lo,hi], p squarefree assumed by caller check
    ch=sturm(p)
    def V(x):
        v=[ev(q,x) for q in ch]; v=[t for t in v if t!=0]
        return sum(1 for a,b in zip(v,v[1:]) if (a>0)!=(b>0))
    return V(lo)-V(hi)

# ---- key ----
OUT = sys.argv[1]
W_LO, W_HI, NI = Fr(0), Fr(8, 5), 64
EDGE = [W_LO + (W_HI - W_LO) * i / NI for i in range(NI + 1)]

def gcd(a, b):
    while not (len(b) == 1 and b[0] == 0):
        _, r = divmod_(a, b); a, b = b, r
    return a
def sqfree(p):
    g = gcd(p, deriv(p))
    return divmod_(p, g)[0] if len(g) > 1 else p
def interp(fn, deg):
    pts = [Fr(k, 7) + Fr(1, 3) for k in range(deg + 2)]
    vals = [fn(t) for t in pts]; n = len(pts); c = list(vals)
    for j in range(1, n):
        for i in range(n - 1, j - 1, -1): c[i] = (c[i] - c[i - 1]) / (pts[i] - pts[i - j])
    poly = [Fr(0)]
    for i in range(n - 1, -1, -1): poly = add(mul(poly, [-pts[i], Fr(1)]), [c[i]])
    t = Fr(97, 13)                                   # check point outside the nodes
    assert ev(poly, t) == fn(t), "interpolation degree bound too small"
    return trim(poly)

# 1. event polynomials in w: discriminants, leading/constant coefficients, pairwise resultants
NAMES = ['S', 'H', 'A', 'L']   # sigma numerator, horizon, A = x^2 - w (f' = 2x A/(x^2+w)^2), light ring quartic
EV = {}
for a in NAMES:
    EV['disc_' + a] = interp(lambda t, a=a: resultant(polys(t)[a], deriv(polys(t)[a])), 44)
    EV['const_' + a] = interp(lambda t, a=a: polys(t)[a][0], 10)
for a, b in itertools.combinations(NAMES, 2):
    EV['res_' + a + b] = interp(lambda t, a=a, b=b: resultant(polys(t)[a], polys(t)[b]), 52)
event_roots = []   # isolating intervals of all event roots in [0, 8/5]
for k, p in EV.items():
    if len(p) == 1: continue
    q = sqfree(p)
    grid = [Fr(i, 400) for i in range(0, 641)]
    for lo, hi in zip(grid, grid[1:]):
        if ev(q, lo) == 0: event_roots.append((k, lo, lo))
        m = nroots(q, lo, hi) - (1 if ev(q, hi) == 0 else 0)
        while m > 1:
            mid = (lo + hi) / 2
            m1 = nroots(q, lo, mid)
            if m1 == 0: lo = mid
            elif m1 < m: break
            else: hi = mid
            m = nroots(q, lo, hi)
        if m >= 1:
            for _ in range(60):
                mid = (lo + hi) / 2
                if ev(q, mid) == 0: lo = hi = mid; break
                if nroots(q, lo, mid) >= 1: hi = mid
                else: lo = mid
            event_roots.append((k, lo, hi))
    if ev(q, grid[-1]) == 0: event_roots.append((k, grid[-1], grid[-1]))

# 2. exact structure at a rational w
def roots_in(p, lo, hi, bits=120):
    """isolate distinct roots of p in (lo, hi) to width 2^-bits"""
    p = sqfree(p); out = []
    def rec(a, b):
        n = nroots(p, a, b) - (1 if ev(p, b) == 0 else 0)
        if n == 0: return
        if n == 1 and b - a < Fr(1, 2 ** bits): out.append((a, b)); return
        if n == 1:
            m = (a + b) / 2
            if ev(p, m) == 0: out.append((m, m)); return
            if ev(p, a) != 0 and ev(p, a) * ev(p, m) < 0 or (ev(p, a) == 0 and nroots(p, a, m) - (1 if ev(p, m) == 0 else 0) == 1): rec(a, m)
            else: rec(m, b)
            return
        m = (a + b) / 2
        if ev(p, m) == 0: out.append((m, m))
        rec(a, m); rec(m, b)
    rec(lo, hi)
    return sorted(out)
def structure(w):
    P = polys(w); w = Fr(w)
    f = lambda x: 1 - 2 * x / (x * x + w)
    fp = lambda x: 2 * (x * x - w) / (x * x + w) ** 2
    lr = lambda x: 2 * f(x) - x * fp(x)
    BIG = Fr(10 ** 4)
    hr = roots_in(P['H'], Fr(0), BIG)
    xp = hr[-1][1] if hr else Fr(0)
    pts = []
    for name in ('S', 'A', 'L'):
        for lo, hi in roots_in(P[name], xp, BIG): pts.append(((lo + hi) / 2, lo, hi, name))
    pts.sort()
    for (m1, l1, h1, n1), (m2, l2, h2, n2) in zip(pts, pts[1:]): assert h1 < l2, "roots too close"
    # beyond the largest critical point everything keeps sign; check S membership at the far end
    bounds = [xp] + [p[0] for p in pts] + [BIG]
    inS = []
    for a, b in zip(bounds, bounds[1:]):
        m = (a + b) / 2
        inS.append(f(m) > 0 and fp(m) >= 0 and lr(m) > 0 and ev(P['S'], m) > 0)
    # bands and edge kinds
    kind = {'S': None, 'A': 'S', 'L': 'P'}
    bands = []; cur = None
    for k, b in enumerate(inS):
        if b and cur is None:
            left = pts[k - 1] if k >= 1 else None
            lk = 'S' if left and left[3] == 'A' else ('P' if left and left[3] == 'L' else 'I')
            cur = [lk, left]
        if not b and cur is not None:
            right = pts[k - 1]
            rk = 'S' if right[3] == 'A' else ('P' if right[3] == 'L' else 'O')
            bands.append((cur[0], rk, cur[1], right)); cur = None
    if cur is not None: bands.append((cur[0], '∞', cur[1], None))
    h = len(hr)
    a = sum(1 for (m, lo, hi, n) in pts if n == 'A' and f(m) > 0)
    e = '|'.join(l + '-' + r for l, r, _, _ in bands)
    return h, a, len(bands), e, bands

# 3. columns: undecided if an event root lies in the closed column [w_i, w_{i+1}] (or i = 0), else structure at midpoint
labels = {}; widths = {}
bad_cols = {0}
for k, lo, hi in event_roots:
    for i in range(NI):
        if not (hi < EDGE[i] or lo > EDGE[i + 1]): bad_cols.add(i)
# events that do not touch D are recorded and checked: structure at both column ends equals the midpoint
irrelevant = []
for i in sorted(bad_cols - {0}):
    pass
# Re-admit a column whose only event is a single discriminant root of one polynomial, with no crossing of the
# horizon (no res_*H root) and the same structure, including the number of roots of every polynomial in D, at both
# ends and the midpoint: the double root created there then lies outside D for every w of the column.
def droots(w):
    P = polys(w); hr = roots_in(P['H'], Fr(0), Fr(10 ** 4)); xp = hr[-1][1] if hr else Fr(0)
    return tuple(len(roots_in(P[n], xp, Fr(10 ** 4))) for n in ('S', 'A', 'L'))
readmitted = []
for i in sorted(bad_cols - {0}):
    here = [(k, lo, hi) for k, lo, hi in event_roots if not (hi < EDGE[i] or lo > EDGE[i + 1])]
    if len(here) == 1 and here[0][0].startswith('disc_') and here[0][1] > EDGE[i] and here[0][2] < EDGE[i + 1]:
        ws = (EDGE[i], (EDGE[i] + EDGE[i + 1]) / 2, EDGE[i + 1])
        if len({structure(t)[:4] for t in ws}) == 1 and len({droots(t) for t in ws}) == 1:
            bad_cols.discard(i); readmitted.append((i, here[0][0]))
for i in range(NI):
    if i in bad_cols: labels[i] = None; continue
    mid = (EDGE[i] + EDGE[i + 1]) / 2
    s = structure(mid)
    for wend in (EDGE[i], EDGE[i + 1]):
        assert structure(wend)[:4] == s[:4], ("structure differs at column end", i)
    labels[i] = 'h=%d,a=%d,b=%d,e=%s' % s[:4]
# columns marked only because of events outside D: re-admit if the structure is the same at both ends and midpoint
for i in sorted(bad_cols - {0}):
    roots_here = [k for k, lo, hi in event_roots if not (hi < EDGE[i] or lo > EDGE[i + 1])]
    s0, s1, sm = structure(EDGE[i]), structure(EDGE[i + 1]), structure((EDGE[i] + EDGE[i + 1]) / 2)
    irrelevant.append((i, roots_here, s0[:4], sm[:4], s1[:4]))
def dec(x, n=32):
    s = '-' if x < 0 else ''; x = abs(x); ip = int(x); fr = x - ip
    digs = ''
    for _ in range(n): fr *= 10; d = int(fr); digs += str(d); fr -= d
    return s + str(ip) + '.' + digs
for i in range(NI):
    if labels[i] is None: continue
    row = {}
    for tag, wend in (('w_lo', EDGE[i]), ('w_hi', EDGE[i + 1])):
        bands = structure(wend)[4]; vals = []
        for k, (lk, rk, L, R) in enumerate(bands):
            if R is not None:
                vals.append(('l%d' % (k + 1), (R[0] - (L[0] if L else 0))))
            if k + 1 < len(bands):
                nxt = bands[k + 1][2]
                vals.append(('g%d' % (k + 1), nxt[0] - R[0]))
        row[tag] = {n: dec(v) for n, v in vals}
    widths[i] = row
with open(OUT + '/ANSWER_KEY_7_1_CHECK_GAMMA0.csv', 'w', encoding='utf-8', newline='\n') as fh:
    fh.write('i,j,label\n')
    for i in range(NI):
        for j in range(NI):
            fh.write('%d,%d,%s\n' % (i, j, labels[i] if labels[i] else 'UNDECIDED'))
with open(OUT + '/ANSWER_KEY_7_1_WIDTHS_GAMMA0.json', 'w', encoding='utf-8', newline='\n') as fh:
    json.dump({'columns': {str(i): widths[i] for i in sorted(widths)}}, fh, indent=1, sort_keys=True)
with open(OUT + '/ANSWER_KEY_7_1_LOG.txt', 'w', encoding='utf-8', newline='\n') as fh:
    for k, lo, hi in sorted(event_roots, key=lambda t: t[1]):
        fh.write('event %s in [%s, %s] ~ %.15f\n' % (k, lo, hi, float((lo + hi) / 2)))
    fh.write('undecided columns: %s\n' % sorted(bad_cols))
    fh.write('re-admitted columns (event outside D): %s\n' % readmitted)
    for r in irrelevant: fh.write('column %d events %s ends/mid %s %s %s\n' % r)
    from collections import Counter
    fh.write('labels: %s\n' % dict(Counter(labels[i] for i in range(NI))))
print('done')
