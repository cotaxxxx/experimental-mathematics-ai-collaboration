"""chat の検査：Astra の検算の束（GeoEnclosure 5380554）の入口の原票 7 点を読み直す。
束のコードは読み込まない。原票 JSON と PLAN_INPUTS.json だけを読む。
(1) 計画書に書かれた条件（時間は上限だけ）での合否
(2) 実装が足した下限 0 < CPU 秒 を入れたときの合否
(3) chat 自身の式 Φ(χ)=0, r>0 による像の数（浮動小数の数値計算。証明ではない）
使い方: python3 -I astra_entry_recheck.py <束のディレクトリ>
"""
import json, math, sys
from fractions import Fraction as F
from pathlib import Path
home = Path(sys.argv[1])
cfg = json.loads((home / 'PLAN_INPUTS.json').read_text())
lim = cfg['entry_limits']

def chat_count(g, y1, y2, n=200000):
    """Φ(χ)=2γ sinχ cosχ+(1+γ)y1 sinχ−(1−γ)y2 cosχ の符号変化を全周で数え、r>0 のものだけ残す。"""
    def phi(x):
        return 2*g*math.sin(x)*math.cos(x) + (1+g)*y1*math.sin(x) - (1-g)*y2*math.cos(x)
    def rad(x):
        c, s = math.cos(x), math.sin(x)
        return (1 + y1*c + y2*s) / ((1-g)*c*c + (1+g)*s*s)
    off = 0.123456789e-3          # 格子点が根に重ならないようにずらす
    xs = [off + 2*math.pi*i/n for i in range(n+1)]
    cnt = 0
    for x0, x1 in zip(xs, xs[1:]):
        f0, f1 = phi(x0), phi(x1)
        if f0 == 0 or f0*f1 < 0:
            lo, hi = x0, x1
            for _ in range(60):
                m = (lo+hi)/2
                if phi(lo)*phi(m) <= 0: hi = m
                else: lo = m
            if rad((lo+hi)/2) > 1e-12: cnt += 1
    return cnt

rows, cpus = [], []
for i, plan in enumerate(cfg['entry']):
    r = json.loads((home / 'entry_results' / f'point_{i}.json').read_text())
    exp = {'star': 'in' if plan[3] else 'out', 'circle': 'in' if plan[4] else 'out', 'count': plan[5]}
    sig = lambda v: {k: v[k] for k in ('star', 'circle', 'count')}
    agree = all(sig(r[k]['value']) == exp for k in ('solver', 'reader'))
    lo, hi = map(F, r['reader']['value']['detail']['cube_sum'])
    width_ok = 0 <= hi - lo <= F(cfg['cube_width'])
    ts, tr = r['solver']['cpu'], r['reader']['cpu']
    cpus += [ts, tr]
    upper = ts <= lim['each_cpu'] and tr <= lim['each_cpu'] and ts + tr <= lim['pair_cpu'] and r['wall'] <= lim['wall']
    lower = ts > 0 and tr > 0
    base = r['point'] == plan[:3] and r['status'] == 'COMPLETE' and agree and width_ok
    g, y1, y2 = (float(F(s)) for s in plan[:3])
    cc = chat_count(g, y1, y2)
    rows.append((plan[:3], exp['count'], r['solver']['value']['count'], r['reader']['value']['count'], cc, ts, tr, base and upper, base and upper and lower))
    print(f"point {i} {plan[:3]} 期待 {exp['count']} solver {rows[-1][2]} reader {rows[-1][3]} chat数値 {cc} cpu {ts!r} {tr!r} 計画書の条件 {'合' if rows[-1][7] else '否'} 下限つき {'合' if rows[-1][8] else '否'}")
tmax_s = max(json.loads((home/'entry_results'/f'point_{i}.json').read_text())['solver']['cpu'] for i in range(7))
tmax_r = max(json.loads((home/'entry_results'/f'point_{i}.json').read_text())['reader']['cpu'] for i in range(7))
est = lim['forecast_overhead'] + lim['forecast_factor']*(cfg['calls']['solver']*tmax_s + cfg['calls']['reader']*tmax_r)
print('計画書の条件での合格数', sum(r[7] for r in rows), '/ 7; 下限つき', sum(r[8] for r in rows), '/ 7')
print('費用の見積もり', est, '上限', lim['forecast_cpu'], '合' if est <= lim['forecast_cpu'] else '否')
print('chat の数値と期待の一致', sum(r[1] == r[4] for r in rows), '/ 7')
nz = sorted(c for c in cpus if c > 0)
print('0 でない CPU 秒の最小', nz[0], '; 全値を最小値で割った商', [round(c/nz[0], 2) for c in sorted(cpus)])
