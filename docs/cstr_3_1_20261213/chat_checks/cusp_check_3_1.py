"""Audit (chat): classify the 64x64 cells of the 3-1 answer check (single reaction, B=15)
against the exact cusp curve. Diagnostic only (float sampling with a margin).
Curve (theta>1): beta = 15(theta-1)/theta^2 - 1, t = ln(theta-1) - theta.
A cell met (within EPS) by the curve with beta in the window must not be COUNTED.
Away from the curve the count is 3 inside the cusp, 1 outside.
usage: python3 -I cusp_check_3_1.py cells_check.csv"""
import csv, math, sys
from fractions import Fraction as F
EPS = 1e-9
def curve(n=2_000_000):
    pts = []
    lo, hi = math.log(1e-12), math.log(60.0)
    for k in range(n + 1):
        u = lo + (hi - lo) * k / n          # theta - 1 = e^u
        th = 1 + math.exp(u)
        pts.append((u - th, 15 * (th - 1) / th**2 - 1))
    return pts
def count_at(t, b):
    Da = math.exp(t); n = 0; prev = None
    for k in range(200001):
        th = 16.0 * k / 200000
        x = Da * math.exp(th) / (1 + Da * math.exp(th))
        f = (1 + b) * th - 15 * x
        s = f > 0
        if prev is not None and s != prev: n += 1
        prev = s
    return n
def main(path):
    pts = curve()
    touched = set()
    for t, b in pts:
        if not (-12 - EPS <= t <= -2 + EPS and -EPS <= b <= 2.5 + EPS): continue
        i = int((t + 12) * 64 / 10); j = int(b * 64 / 2.5)
        for di in (-1, 0, 1):
            for dj in (-1, 0, 1):
                ii, jj = i + di, j + dj
                if 0 <= ii < 64 and 0 <= jj < 64:
                    t0 = -12 + 10 * ii / 64; t1 = t0 + 10 / 64; b0 = 2.5 * jj / 64; b1 = b0 + 2.5 / 64
                    if t0 - EPS <= t <= t1 + EPS and b0 - EPS <= b <= b1 + EPS: touched.add((ii, jj))
    rows = list(csv.DictReader(open(path)))
    bad = 0; agree = 0; und_touched = 0; und_free = 0; cnt_free = 0
    for r in rows:
        i, j = int(r['i']), int(r['j'])
        if (i, j) in touched:
            if r['status'] == 'COUNTED': bad += 1; print('COUNTED_ON_CURVE', i, j, r['count'])
            else: und_touched += 1
            continue
        if r['status'] != 'COUNTED': und_free += 1; continue
        t = (float(F(r['t_lo'])) + float(F(r['t_hi']))) / 2; b = (float(F(r['beta_lo'])) + float(F(r['beta_hi']))) / 2
        exp_n = count_at(t, b); cnt_free += 1
        if exp_n == int(r['count']): agree += 1
        else: bad += 1; print('MISMATCH', i, j, r['count'], exp_n)
    print(f'cells touched by curve: {len(touched)}; undecided among them: {und_touched}')
    print(f'counted cells off the curve: {cnt_free}, agree: {agree}; undecided off the curve: {und_free}; errors: {bad}')
if __name__ == '__main__': main(sys.argv[1])
