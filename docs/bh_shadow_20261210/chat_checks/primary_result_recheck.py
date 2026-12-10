"""chat audit: recheck of Dig's research-PC primary result (dig/bh-shadow-primary-result-20261210 @ cca10bd).
Reads the ledgers as data. (1) GE columns: exact tiling of [0,1023/1024]x[-8,8] (areas sum to 1, no column inside
another, beta chain 0..8 per column); (2) volumes and counts recomputed; (3) sampled leaves of both versions checked
against the rim value m(a,alpha) computed independently with mpmath (not a proof)."""
import gzip, json, sys, random
from fractions import Fraction as Fr
import mpmath as mp
mp.mp.dps = 30
run = sys.argv[1]
AMAX = Fr(1023, 1024); EPS = Fr(1, 2)
def bnd(dim, k, j):
    lo, hi = ((Fr(0), AMAX), (Fr(-8), Fr(8)), (Fr(0), Fr(8)))[dim]
    w = (hi - lo) / (1 << k); return lo + j*w, lo + (j+1)*w
def rows(name):
    with gzip.open(f"{run}/LEDGER_{name}.jsonl.gz", "rt") as f:
        for line in f: yield json.loads(line)
def m_value(a, al):
    a = mp.mpf(a); al = mp.mpf(al); rp = 1 + mp.sqrt(1 - a**2); w = a + al
    if rp**2 + a*w <= 0: return -w**2
    P = lambda x: x**3 - 3*x**2 + 2*a**2*x - a*w*(x - 1)
    lo, hi = rp, mp.mpf(8)
    while P(hi) <= 0: hi *= 2
    for _ in range(110):
        mid = (lo + hi)/2
        if P(mid) < 0: lo = mid
        else: hi = mid
    x = (lo + hi)/2
    return (x**2 + a*w)**2/(x**2 - 2*x + a**2) - w**2
out = {}
# ---- GE ledger
cols = {}; counts = {}
for r in rows("ge"):
    k = r[0]; counts[k] = counts.get(k, 0) + 1
    key = tuple(r[1:5]); cols.setdefault(key, []).append((k, Fr(float.fromhex(r[7])), Fr(float.fromhex(r[8]))))
area = sum(Fr(1, 1 << (ka + kl)) for ka, ja, kl, jl in cols)
inside = 0
for ka, ja, kl, jl in cols:
    for k in range(0, max(ka, kl)):
        for la, ll in ((k, k), (k + 1, k)):
            if (la, ll) != (ka, kl) and la <= ka and ll <= kl and (la, ja >> (ka - la), ll, jl >> (kl - ll)) in cols:
                inside += 1
chain_bad = 0; vol = {"I": Fr(0), "O": Fr(0), "B": Fr(0)}
for key, lv in cols.items():
    lv.sort(key=lambda t: t[1]); x = Fr(0)
    for k, b1, b2 in lv:
        if b1 != x or b2 < b1: chain_bad += 1
        x = b2
    if x != 8: chain_bad += 1
    ar = Fr(1, 1 << (key[0] + key[2]))
    for k, b1, b2 in lv: vol[k] += ar * (b2 - b1) / 8
out["ge"] = {"columns": len(cols), "leaves": counts, "area_sum_is_1": area == 1, "columns_inside_another": inside,
             "beta_chain_defects": chain_bad, "volume_fraction": {k: float(v) for k, v in vol.items()}}
# sampled GE leaves (all-a uniform sample + extra from a > 0.99)
random.seed(20261210)
keys = list(cols); hi_a = [c for c in keys if bnd(0, c[0], c[1])[0] > Fr(99, 100)]
sample = random.sample(keys, 1500) + random.sample(hi_a, min(500, len(hi_a)))
bad = []
for key in sample:
    (a0, a1), (l0, l1) = bnd(0, key[0], key[1]), bnd(1, key[2], key[3])
    pts = [(a0, l0), (a1, l1), (a0 + (a1 - a0)*Fr(random.random()), l0 + (l1 - l0)*Fr(random.random()))]
    for a, al in pts:
        m = m_value(mp.mpf(a.numerator)/a.denominator, mp.mpf(al.numerator)/al.denominator)
        for k, b1, b2 in cols[key]:
            B1, B2 = mp.mpf(b1.numerator)/b1.denominator, mp.mpf(b2.numerator)/b2.denominator
            ok = {"I": B2**2 < m, "O": B1**2 > m, "B": B1**2 >= m - 0.5 and B2**2 <= m + 0.5}[k]
            if not ok: bad.append([str(a), str(al), k, float(b1), float(b2), float(m)])
out["ge_sample"] = {"columns_sampled": len(sample), "from_a_above_0.99": min(500, len(hi_a)),
                    "columns_with_a_above_0.99": len(hi_a), "violations": len(bad), "examples": bad[:5]}
# ---- naive ledger
nc = {}; nleaves = []; nvol = Fr(0); ntot = Fr(0)
for r in rows("naive"):
    nc[r[0]] = nc.get(r[0], 0) + 1
    v = Fr(1, 1 << (r[1] + r[3] + r[5])); ntot += v
    if r[0] in ("I", "O"):
        nvol += v
        if random.random() < 0.02: nleaves.append(r)
nbad = []
for r in nleaves[:2000]:
    (a0, a1), (l0, l1), (b0, b1) = bnd(0, r[1], r[2]), bnd(1, r[3], r[4]), bnd(2, r[5], r[6])
    for t in (Fr(0), Fr(1), Fr(random.random())):
        a = a0 + (a1 - a0)*t; al = l0 + (l1 - l0)*Fr(random.random())
        m = m_value(mp.mpf(a.numerator)/a.denominator, mp.mpf(al.numerator)/al.denominator)
        B0, B1 = mp.mpf(b0.numerator)/b0.denominator, mp.mpf(b1.numerator)/b1.denominator
        if not ({"I": B1**2 < m, "O": B0**2 > m}[r[0]]): nbad.append([r[0], str(a), str(al), float(b0), float(b1), float(m)])
out["naive"] = {"leaves": nc, "volume_sum_is_1": ntot == 1, "read_volume_fraction": float(nvol),
                "sampled_leaves": len(nleaves[:2000]), "violations": len(nbad), "examples": nbad[:5]}
res = json.load(open(f"{run}/RESULT.json"))
out["ratio_budget_over_ge_tests"] = 67108864 / res["versions"]["ge"]["tests"]
print(json.dumps(out, indent=1))
