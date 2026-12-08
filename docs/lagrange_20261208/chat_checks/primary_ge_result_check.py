"""chat audit: independent exact re-check of the GeoEnclosure-version ledger of the primary Lagrange run.
Written from DERIVATION.md sections 1, 5, 6 only; imports nothing from the bundle; no floating point.
usage: python3 -I primary_ge_result_check.py OUTPUT_DIR
All arithmetic is exact rational interval arithmetic (Q1, Q2 are polynomials; phi, phi' are rational on boxes
where u and v keep their sign)."""
import gzip, json, sys
from fractions import Fraction as F
from itertools import combinations
OUT = sys.argv[1]
plan = json.load(open(f"{OUT}/PLAN_INPUTS.json"))
E = [F(s) for s in plan["mu_slab_edges"]]; NS = len(E) - 1
assert E[0] == F(1, 10000) and E[-1] == F(1, 2)
def mu(j, km, im): return E[j] + (E[j + 1] - E[j]) * im / 2 ** km
def sqr(a, b): return (F(0) if a <= 0 <= b else min(a * a, b * b), max(a * a, b * b))
def Q(x0, x1, y0, y1, m0, m1):
    u = (x0 + m0, x1 + m1); v = (u[0] - 1, u[1] - 1); su, sv, sy = sqr(*u), sqr(*v), sqr(y0, y1)
    return (su[0] + sy[0] - 1, su[1] + sy[1] - 1), (sv[0] + sy[0] - 1, sv[1] + sy[1] - 1)
def q_excludes(*b):
    q1, q2 = Q(*b); return q1[0] > 0 or q1[1] < 0 or q2[0] > 0 or q2[1] < 0
def phi(x0, x1, m0, m1):
    """Rigorous enclosure of phi = x - (1-mu) s1/u^2 - mu s2/v^2 on a box where u, v keep sign; None otherwise."""
    u = (x0 + m0, x1 + m1); v = (u[0] - 1, u[1] - 1)
    if u[0] <= 0 <= u[1] or v[0] <= 0 <= v[1]: return None
    s1 = 1 if u[0] > 0 else -1; s2 = 1 if v[0] > 0 else -1
    iu = sorted((1 / (u[0] * u[0]), 1 / (u[1] * u[1]))); iv = sorted((1 / (v[0] * v[0]), 1 / (v[1] * v[1])))
    a = ((1 - m1) * iu[0], (1 - m0) * iu[1]); b = (m0 * iv[0], m1 * iv[1])      # both nonnegative intervals
    ta = (a[0], a[1]) if s1 > 0 else (-a[1], -a[0]); tb = (b[0], b[1]) if s2 > 0 else (-b[1], -b[0])
    return (x0 - ta[1] - tb[1], x1 - ta[0] - tb[0])
def dphi(x0, x1, m0, m1):
    u = (x0 + m0, x1 + m1); v = (u[0] - 1, u[1] - 1)
    if u[0] <= 0 <= u[1] or v[0] <= 0 <= v[1]: return None
    au = sorted((abs(u[0]), abs(u[1]))); av = sorted((abs(v[0]), abs(v[1])))
    return (1 + 2 * (1 - m1) / au[1] ** 3 + 2 * m0 / av[1] ** 3, 1 + 2 * (1 - m0) / au[0] ** 3 + 2 * m1 / av[0] ** 3)
def phi_sign(x0, x1, m0, m1, depth=8):
    p = phi(x0, x1, m0, m1)
    if p is None: return 0
    if p[0] > 0: return 1
    if p[1] < 0: return -1
    if depth == 0: return 0
    xm, mm = (x0 + x1) / 2, (m0 + m1) / 2
    s = {phi_sign(a, b, c, d, depth - 1) for a, b in ((x0, xm), (xm, x1)) for c, d in ((m0, mm), (mm, m1))}
    return s.pop() if len(s) == 1 else 0
def hull_phi_at(c, m0, m1, n=64):
    lo = hi = None
    for t in range(n):
        p = phi(c, c, m0 + (m1 - m0) * t / n, m0 + (m1 - m0) * (t + 1) / n)
        if p is None: return None
        lo = p[0] if lo is None else min(lo, p[0]); hi = p[1] if hi is None else max(hi, p[1])
    return lo, hi
def mag(iv): return max(abs(iv[0]), abs(iv[1]))
def imul(c, iv): return tuple(sorted((c * iv[0], c * iv[1])))
# ---------------------------------------------------------------- tubes
segs = {j: {i: [] for i in range(1, 6)} for j in range(NS)}; problems = []; nseg = 0
for line in open(f"{OUT}/TUBES_ge.jsonl"):
    r = json.loads(line)
    if r["t"] == "mirror": continue
    assert r["t"] == "seg", r["t"]
    i, j, km, im, k, g = r["i"], r["j"], r["km"], r["im"], r["k"], r["g"]
    m0, m1 = mu(j, km, im), mu(j, km, im + 1); cx, cy, w = F(r["cx"], 2 ** g), F(r["cy"], 2 ** g), F(1, 2 ** k)
    X = (cx - w, cx + w, cy - w, cy + w); tag = (i, j, km, im); nseg += 1
    if i in (1, 2, 3):
        ok = cy == 0 and {1: cx - w > -m0 and cx + w < 1 - m1, 2: cx - w > 1 - m0, 3: cx + w < -m1}[i]
        Phi = hull_phi_at(cx, m0, m1); A = dphi(cx - w, cx + w, m0, m1)
        if not ok or Phi is None or A is None: problems.append((tag, "geometry")); continue
        Y = 1 / ((A[0] + A[1]) / 2); e = mag(imul(Y, Phi)); YA = imul(Y, A); th = mag((1 - YA[1], 1 - YA[0])); rad = (e + w * th, F(0))
        if not rad[0] <= w / 2: problems.append((tag, "(3.1)")); continue
        if not q_excludes(cx - w, cx + w, F(0), w, m0, m1): problems.append((tag, "off-axis Q")); continue
    else:
        assert i == 4
        ok = (cy - w > 0 and cx - w <= F(1, 2) - m1 and F(1, 2) - m0 <= cx + w and (cy - w) ** 2 < F(3, 4) < (cy + w) ** 2)
        if not ok: problems.append((tag, "geometry")); continue
        q1, q2 = Q(cx, cx, cy, cy, m0, m1)
        uu = (cx - w + m0, cx + w + m1); vv = (uu[0] - 1, uu[1] - 1); yy = (cy - w, cy + w)
        A = [[(2 * uu[0], 2 * uu[1]), (2 * yy[0], 2 * yy[1])], [(2 * vv[0], 2 * vv[1]), (2 * yy[0], 2 * yy[1])]]
        um, vm = cx + (m0 + m1) / 2, cx + (m0 + m1) / 2 - 1; J = [[2 * um, 2 * cy], [2 * vm, 2 * cy]]; det = J[0][0] * J[1][1] - J[0][1] * J[1][0]
        Yi = [[J[1][1] / det, -J[0][1] / det], [-J[1][0] / det, J[0][0] / det]]; Phi = [q1, q2]; rad = []
        for a in range(2):
            lo = hi = F(0)
            for s in range(2):
                p = imul(Yi[a][s], Phi[s]); lo += p[0]; hi += p[1]
            e = mag((lo, hi)); th = F(0)
            for s in range(2):
                lo = hi = F(1 if a == s else 0)
                for m in range(2):
                    p = imul(Yi[a][m], A[m][s]); lo -= p[1]; hi -= p[0]
                th += mag((lo, hi))
            rad.append(e + w * th)
        if not all(x <= w / 2 for x in rad): problems.append((tag, "(3.1)")); continue
    Kb = (cx - rad[0], cx + rad[0], cy - rad[1], cy + rad[1])
    segs[j][i].append(dict(m0=m0, m1=m1, X=X, K=Kb))
    if i == 4: segs[j][5].append(dict(m0=m0, m1=m1, X=(X[0], X[1], -X[3], -X[2]), K=(Kb[0], Kb[1], -Kb[3], -Kb[2])))
print("tube segments re-derived:", nseg, "| problems:", len(problems), problems[:5])
inside = lambda a, b: b[0] <= a[0] and a[1] <= b[1] and b[2] <= a[2] and a[3] <= b[3]
disj = lambda a, b: a[1] < b[0] or b[1] < a[0] or a[3] < b[2] or b[3] < a[2]
gap = sep = conn = 0
for i in range(1, 6):
    chain = []
    for j in range(NS):
        s = sorted(segs[j][i], key=lambda t: t["m0"])
        if not s or s[0]["m0"] != E[j] or s[-1]["m1"] != E[j + 1] or any(a["m1"] != b["m0"] for a, b in zip(s, s[1:])): gap += 1
        chain += s
    for a, b in zip(chain, chain[1:]):
        if not (inside(a["K"], b["X"]) or inside(b["K"], a["X"])): conn += 1
for j in range(NS):
    for i, k in combinations(range(1, 6), 2):
        for a in segs[j][i]:
            for b in segs[j][k]:
                if a["m0"] <= b["m1"] and b["m0"] <= a["m1"] and not disj(a["X"], b["X"]): sep += 1
# adjacent slabs share an edge value of mu: separation there too
for j in range(NS - 1):
    for i, k in combinations(range(1, 6), 2):
        a = max(segs[j][i], key=lambda t: t["m1"]); b = min(segs[j + 1][k], key=lambda t: t["m0"])
        if not disj(a["X"], b["X"]): sep += 1
print("tube tiling gaps:", gap, "| separation failures:", sep, "| connection failures (incl. across slabs):", conn)
# ---------------------------------------------------------------- leaves
tot = {}; bad = 0; unconf = 0; vol_bad = 0; overlap = 0
for j in range(NS):
    cells = []; mirror = 0
    for line in gzip.open(f"{OUT}/SIGN_LEDGER_ge_{j:02d}.jsonl.gz", "rt"):
        h, kx, ix, ky, iy, km, im, kind, code = json.loads(line)
        tot[kind] = tot.get(kind, 0) + 1
        if kind == "M":
            assert (h, kx, ix, ky, iy, km, im) == (1, 0, 0, 0, 0, 0, 0); mirror += 1; continue
        assert h == 0
        x0, x1 = -2 + F(4 * ix, 2 ** kx), -2 + F(4 * (ix + 1), 2 ** kx); y0, y1 = F(2 * iy, 2 ** ky), F(2 * (iy + 1), 2 ** ky)
        m0, m1 = mu(j, km, im), mu(j, km, im + 1); cells.append((x0, x1, y0, y1, m0, m1))
        if kind == "F":
            ok = sqr(x0, x1)[0] + sqr(y0, y1)[0] >= 4
        elif kind == "N1":
            ok = sqr(x0 + m0, x1 + m1)[1] + sqr(y0, y1)[1] <= F(1, 9)
        elif kind == "N2":
            R = sqr(x0 + m0 - 1, x1 + m1 - 1)[1] + sqr(y0, y1)[1]; ok = R <= F(1, 100) and 16 * R ** 3 <= m0 * m0
        elif kind == "E":
            ok = q_excludes(x0, x1, y0, y1, m0, m1)
            if ok and y0 == 0:
                s = phi_sign(x0, x1, m0, m1)
                if s == 0: unconf += 1
        elif kind == "T":
            hit = [t for i in range(1, 5) for t in segs[j][i] if t["m0"] < m1 and m0 < t["m1"] and inside((x0, x1, y0, y1), t["X"])]
            need = [t for i in range(1, 5) for t in segs[j][i] if t["m0"] < m1 and m0 < t["m1"]]
            # the leaf must lie in X of every overlapping segment of ONE tube
            ok = any(all(inside((x0, x1, y0, y1), t["X"]) for t in segs[j][i] if t["m0"] < m1 and m0 < t["m1"]) and
                     any(t["m0"] < m1 and m0 < t["m1"] for t in segs[j][i]) for i in range(1, 5))
        else:
            ok = False
        bad += not ok
    assert mirror == 1
    vol = sum((c[1] - c[0]) * (c[3] - c[2]) * (c[5] - c[4]) for c in cells)
    vol_bad += vol != 4 * 2 * (E[j + 1] - E[j])
    for a, b in combinations(cells, 2):
        if a[0] < b[1] and b[0] < a[1] and a[2] < b[3] and b[2] < a[3] and a[4] < b[5] and b[4] < a[5]: overlap += 1
print("leaves by kind:", tot)
print("leaf condition failures:", bad, "| axis phi sign not confirmed:", unconf, "| slabs with wrong volume:", vol_bad, "| overlapping leaf pairs:", overlap)
ok = not problems and gap == sep == conn == bad == unconf == vol_bad == overlap == 0
print("VERDICT (ge ledger => exactly five zeros for every mu in [1/10000, 1/2]):", "CONFIRMED" if ok else "NOT CONFIRMED")
