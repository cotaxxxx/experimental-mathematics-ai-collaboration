"""chat の監査用：登録済みの台帳の写しを一行だけ書き換え、reader1 の audit が通さないことを確かめる。
DIAGNOSTIC_ONLY。登録済みのファイルは変えない（メモリ上の写しだけを変える）。
使い方：python3 -B tamper_check.py <束のディレクトリ> <登録済み出力のディレクトリ>"""
import json, sys
from pathlib import Path
sys.path.insert(0, sys.argv[1])
import reader1
run = Path(sys.argv[2])
rows0 = [json.loads(l) for l in (run/"ledger.jsonl").read_text().splitlines()]
result = json.loads((run/"result.json").read_text())

def attempt(name, edit):
    rows = json.loads(json.dumps(rows0)); edit(rows)
    rp = reader1.Replay()
    try:
        out = reader1.audit(rp, rows, result)["status"]; why = ""
    except (ValueError, ArithmeticError, KeyError, IndexError, TypeError) as ex:
        out, why = "UNCONFIRMED", str(ex)
    print(f"{name}: {out} {why} (calls {rp.calls}, at {rp.position.get('line')}/{rp.position.get('path')!r})")
    return out

def settag(line, tag):
    def f(rows): rows[line-1]["tag"] = tag
    return f
def drop(line):
    def f(rows): del rows[line-1]
    return f
ok = attempt("unchanged", lambda r: None) == "VERIFIED"
# 真である言い換え（行 4 は LOW だが、傾きも正）は通ってよい。偽の主張だけが落ちることを見る。
ok = ok and attempt("line 4 LOW->RISING (a true statement)", settag(4, "RISING")) == "VERIFIED"
tests = [("line 11 RISING->FALLING", settag(11, "FALLING")),
         ("line 45 CONCAVE->LOW", settag(45, "LOW")),
         ("line 45 CONCAVE->RISING", settag(45, "RISING")),
         ("line 4 LOW->FALLING", settag(4, "FALLING")),
         ("line 25 RISING->LOW", settag(25, "LOW")),
         ("line 43 FALLING->RISING", settag(43, "RISING")),
         ("drop line 30", drop(30))]
bad = [n for n, e in tests if attempt(n, e) != "UNCONFIRMED"]
print("SUMMARY:", "PASS" if ok and not bad else f"FAIL {bad}")
