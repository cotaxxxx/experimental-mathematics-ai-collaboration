# chat's own check for point probes F(q) = sin q - q/3 (probes 2.. in the ChatGPT header): each recorded interval contains the true value.
import json, sys
from fractions import Fraction as Q
import mpmath as m
m.mp.dps = 60
def mq(s): q = Q(s); return m.mpf(q.numerator) / q.denominator
lines = open(sys.argv[1], "rb").read().split(b"\n")
h = json.loads(lines[0]); probes = h["problem"]["probes"]
anchors = [p[1][1][1] for p in probes[2:]]
eps = m.mpf(10) ** -50; ok = True
for L in (json.loads(l) for l in lines[1:] if l.strip()):
    for q, obs in zip(anchors, L["observed"][2:]):
        v = m.sin(mq(q)) - mq(q) / 3
        ok &= mq(obs[0]) <= v + eps and v - eps <= mq(obs[1])
print("anchors", anchors, "| all point enclosures contain the true value", ok)
for q in anchors:
    v = m.sin(mq(q)) - mq(q) / 3; print(f"  F({q}) = {m.nstr(v, 12)}")
