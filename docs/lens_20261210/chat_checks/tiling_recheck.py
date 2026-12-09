"""chat の検査：台帳の葉が重ならないこと（体積の和が 1 であることと合わせて、敷き詰め）。
二分の向きは「k が最小の向き、同じなら γ, y1, y2 の順、幅零の向きは二分しない」で深さだけから決まる。
到達できる深さの組は、各向きの k が m か m+1 で、m+1 の向きが順番の先頭から並ぶものに限られる。
その最後の二分は「k が最大の向きのうち順番が最後のもの」なので、祖先は一列に決まる。
どの葉も到達できる組であること、どの葉の祖先も葉でないことを確かめる。
使い方: python3 -I tiling_recheck.py <台帳.jsonl.gz> <y1 の幅が零なら 1>
"""
import gzip, json, sys
dirs = [0, 2] if sys.argv[2] == '1' else [0, 1, 2]
def reachable(k):
    m = min(k[d] for d in dirs)
    big = [k[d] == m + 1 for d in dirs]
    if any(k[d] not in (m, m + 1) for d in dirs): return False
    return big == sorted(big, reverse=True)
leaves = set()
for l in gzip.open(sys.argv[1], 'rt'):
    L = json.loads(l); leaves.add((L[0], L[1], L[2], L[3], L[4], L[5]))
nested = unreach = 0
for t in leaves:
    k = [t[0], t[2], t[4]]; i = [t[1], t[3], t[5]]
    if not reachable(k): unreach += 1; continue
    while sum(k[d] for d in dirs) > 0:
        mx = max(k[d] for d in dirs)
        d = [x for x in dirs if k[x] == mx][-1]
        k[d] -= 1; i[d] //= 2
        if (k[0], i[0], k[1], i[1], k[2], i[2]) in leaves: nested += 1; break
print('葉', len(leaves), '到達できない深さの組', unreach, '祖先が葉である葉', nested)
