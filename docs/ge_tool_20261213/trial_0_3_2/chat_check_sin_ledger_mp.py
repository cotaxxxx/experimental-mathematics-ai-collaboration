# chat's own check (mpmath 60 digits): tiling from paths; observed enclosures of F = sin x - x/3 and
# F' = cos x - 1/3 contain the true range on each leaf (endpoints + interior critical points).
import json, sys
from fractions import Fraction as Q
import mpmath as m
m.mp.dps = 60
def mq(s): q = Q(s); return m.mpf(q.numerator) / q.denominator
F = lambda x: m.sin(x) - x / 3
Fp = lambda x: m.cos(x) - m.mpf(1) / 3
ac = m.acos(m.mpf(1) / 3)
cF = [s * ac + 2 * k * m.pi for s in (1, -1) for k in range(-2, 3)]
cFp = [k * m.pi for k in range(-3, 4)]
lines = open(sys.argv[1], "rb").read().split(b"\n")
h = json.loads(lines[0]); lo0, hi0 = map(Q, h["domain"][0])
edges = []; allok = True; roots = 0
for L in (json.loads(l) for l in lines[1:] if l.strip()):
    a, b = lo0, hi0
    for ax, side in L["path"]:
        mid = (a + b) / 2; a, b = (a, mid) if side == 0 else (mid, b)
    assert (a, b) == tuple(map(Q, L["box"][0]))
    edges.append((a, b)); A, B = mq(str(a)), mq(str(b))
    res = []
    for f, crit, obs in ((F, cF, L["observed"][0]), (Fp, cFp, L["observed"][1])):
        v = [f(p) for p in [A, B] + [c for c in crit if A < c < B]]
        eps = m.mpf(10) ** -50  # exact extrema (cos 0 = 1, cos pi = -1) meet the recorded bound exactly
        ok = mq(obs[0]) <= min(v) + eps and max(v) - eps <= mq(obs[1]); allok &= ok
        res.append((min(v), max(v), ok))
    s = "+" if res[0][0] > 0 else "-" if res[0][1] < 0 else "0"
    roots += L["label"] == "roots=1"
    print(f'{"[" + ", ".join(L["box"][0]) + "]":18} {L["decision"]:12} {L["label"] or "-":8} true sign of F: {s}  enclosures ok: {res[0][2]} {res[1][2]}')
edges.sort()
print("tiling", edges[0][0] == lo0 and edges[-1][1] == hi0 and all(edges[i][1] == edges[i+1][0] for i in range(len(edges)-1)),
      "| all enclosures contain the true range", allok, "| roots claimed", roots)
