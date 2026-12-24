"""Counterexample search for the additions of 0.7.0 (audit's script; checks use only Python's exact Fractions).
usage: python fuzz_ge_0_7_0.py BACKEND SEED TRIALS     Last line: TOTAL VIOLATIONS+ERRORS n (exit 1 if n > 0)."""
import json, random, sys, traceback
from collections import Counter
from fractions import Fraction as F
from geoenclosure import enclose as en, matrix

backend, seed, trials = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
rnd = random.Random(seed); n = Counter(); bad = []
def fail(kind, *info): n["violations"] += 1; bad.append([kind, *map(str, info)][:8]) if len(bad) < 20 else None
def rat():
    k = rnd.randrange(5)
    if k == 0: return F(rnd.randint(-40, 40), rnd.randint(1, 40))
    if k == 1: return F(rnd.choice((-1, 1)) * 2**rnd.randint(0, 200) + rnd.randint(-1, 1), 2**rnd.randint(0, 200))
    if k == 2: return F(rnd.randint(-10**22, 10**22), rnd.randint(1, 10**3))
    if k == 3: return F(rnd.randint(-10**3, 10**3), rnd.randint(1, 10**60))
    return F(rnd.randint(-999, 999), 10**rnd.randint(0, 6))
def decimals():
    q, p = rat(), rnd.choice((0, 1, 2, 5, 30)); step = F(1, 10**p); s = {}
    for d in ("down", "up"):
        t = en.decimal(en.exact(q), p, d); s[d] = F(t); body = t.lstrip("-")
        if (("." in t) != (p > 0)) or (p and len(t.split(".")[1]) != p) or "e" in t.lower() or (F(t) == 0 and t[0] == "-") or (len(body.split(".")[0]) > 1 and body[0] == "0"): fail("decimal form", q, p, d, t)
    if not (s["down"] <= q <= s["up"] and q - s["down"] < step and s["up"] - q < step): fail("decimal", q, p, s)
    n["decimal"] += 1
def significant():
    q, b = rat(), rnd.choice((1, 2, 3, 8, 53, 128)); v = {d: en.fraction(en.significant(en.exact(q), b, d)) for d in ("down", "up")}
    if not v["down"] <= q <= v["up"]: fail("significant side", q, b, v)
    for d, x in v.items():
        if q == 0:
            if x != 0: fail("significant zero", d, x)
            continue
        if x * q <= 0 or abs(x - q) > abs(q) * F(2) / 2**b: fail("significant size", q, b, d, x)
        m = abs(x.numerator)
        while m % 2 == 0: m //= 2
        if m.bit_length() > b or x.denominator & (x.denominator - 1): fail("significant grid", q, b, d, x)
        if (x == q) != (v["down"] == v["up"]): fail("significant equality", q, b, v)
    a, c = sorted((rat(), rat())); X = en.interval(en.exact(a), en.exact(c)); Y = en.coarsen(X, b); (l, h), (L, H) = [[en.fraction(t) for t in Z.bounds()] for Z in (X, Y)]
    if not L <= l <= h <= H: fail("coarsen", a, c, b)
    sg = lambda t: (t > 0) - (t < 0)
    if (sg(l), sg(h)) != (sg(L), sg(H)): fail("coarsen sign", a, c, b)
    n["significant"] += 1
def posdef(M):                                       # exact: all pivots of LDL^T are positive
    M = [r[:] for r in M]; k = len(M)
    for i in range(k):
        if M[i][i] <= 0: return False
        for r in range(i + 1, k):
            f = M[r][i] / M[i][i]
            for c in range(i, k): M[r][c] -= f * M[i][c]
    return True
def definite():
    k = rnd.randint(1, 5); A = [[F(rnd.randint(-9, 9), rnd.randint(1, 4)) for _ in range(k)] for _ in range(k)]; mu = F(rnd.randint(-6, 12), rnd.choice((1, 3, 50)))
    M = [[sum(A[t][i] * A[t][j] for t in range(k)) + (mu if i == j else 0) for j in range(k)] for i in range(k)]; w = F(rnd.randint(0, 40), rnd.choice((10, 100, 10**4)))
    R = [[None] * k for _ in range(k)]
    for i in range(k):
        for j in range(i, k): R[i][j] = R[j][i] = w * F(rnd.randint(0, 4), 4)
    H = [[en.interval(en.exact(M[i][j] - R[i][j]), en.exact(M[i][j] + R[i][j])) for j in range(k)] for i in range(k)]
    S0 = matrix.suggest(H); options = [None, [[en.exact(F(rnd.randint(-3, 3), rnd.randint(1, 3))) for _ in range(k)] for _ in range(k)]] + ([S0] if S0 is not None else [])
    for z, S in enumerate(options):
        r = matrix.definite(H, S)
        if bool(r) is not r.positive or r.positive is not (r.margin > 0): fail("definite result", r)
        n["definite"] += 1
        if not r: n["not shown"] += 1; continue
        n["shown"] += 1; n[("shown plain", "shown random S", "shown suggest")[z]] += 1
        for t in range(12):
            E = [[None] * k for _ in range(k)]
            for i in range(k):
                for j in range(i, k):
                    u = rnd.choice((-1, 1)) if t < 9 else F(rnd.randint(-8, 8), 8); E[i][j] = E[j][i] = M[i][j] + u * R[i][j]
            n["samples"] += 1
            if not posdef(E): fail("definite", z, M, R); break
    if w == 0 and posdef(M) and (S0 is None or not matrix.definite(H, S0)): n["suggest missed a positive definite point matrix"] += 1
errors = 0
with en.precision(128, backend=backend):
    for _ in range(trials):
        for f in (decimals, significant, definite):
            try: f()
            except Exception: errors += 1; bad.append(traceback.format_exc()[-900:]) if len(bad) < 20 else None
print(json.dumps({"backend": backend, "seed": seed, "trials": trials, "counts": dict(sorted(n.items())), "errors": errors, "examples": bad}, indent=1))
print("NONTRIVIAL", all(n[k] > 0 for k in ("shown", "not shown", "shown suggest", "samples")))
print("TOTAL VIOLATIONS+ERRORS", n["violations"] + errors); sys.exit(int(n["violations"] + errors > 0))
