# 依頼書：Dig 宛　Muse の確認器（fix1）で 2-2 の四つの台帳を読む

- 日付：2026-12-13。承認：Judge「fix1 で今読む」（ボタン、20:0x JST）。
- 経緯：Muse から「直した版」として届いた zip（20:02 JST）は、fix1 とバイト単位で同じだった（SHA-256 `9c09981a…05f4`）。一行の直し（python_flint_version が "0.9.0" でない arb の台帳を拒否する）は入っていない。今回の四つの台帳は、版が "0.9.0" か null なので、判定は変わらない。直しは Muse に再依頼し、部品の公開までに入れる。
- 確認器：experimental-mathematics-ai-collaboration の `docs/ge_tool_20261213/muse_zips/geoenclosure-ledger-checker-20261213-fix1.zip`（SHA-256 `9c09981a19b8cc2dcbfe7b6dc453968c66d76cdf08ace392e372649799ad05f4`）。
- 台帳：GeoEnclosure の枝 `dig/ge-package-v0-1-acceptance-20261213` @ a1b969a の `package/evidence/acceptance_full/`。
- 環境：前回の `~/ge_pkg_check_20261213/flintlib`（python-flint 0.9.0）と、システムの Python 3.14.4。新しく入れるものはない。

## 手順

```bash
set -eu
W=~/ge_pkg_check_20261213; M="$W/muse_checker_fix1"; mkdir "$M"; cd "$M"
curl -sSLo checker.zip https://raw.githubusercontent.com/cotaxxxx/experimental-mathematics-ai-collaboration/main/docs/ge_tool_20261213/muse_zips/geoenclosure-ledger-checker-20261213-fix1.zip
sha256sum checker.zip     # 9c09981a19b8cc2dcbfe7b6dc453968c66d76cdf08ace392e372649799ad05f4
python3 -I -c "import zipfile; zipfile.ZipFile('checker.zip').extractall('x')"
cd x/geoenclosure-ledger-checker && sha256sum -c SHA256SUMS.txt
A="$W/src/package/evidence/acceptance_full"
git -C "$W/src" rev-parse HEAD      # a1b969a03ced50856a919c8c3d4f207f9f4fecf7
PYTHONPATH="$W/flintlib" /usr/bin/python3 -B tests.py 2>&1 | tail -5; echo "exit ${PIPESTATUS[0]}"
for c in arb-full stdlib-full r1-full r2-full; do
  echo "== $c"
  PYTHONPATH="$W/flintlib" /usr/bin/python3 -B checker.py "$A/$c/ledger.jsonl" "$A/$c/CLAIMS.md" --all-leaves 2>&1 | tail -6
  echo "exit ${PIPESTATUS[0]}"
done
```

## 期待値

- 自己試験は失敗 0。
- 四つの台帳はどれも終了コード 0（形式の照合に合格し、全葉の包み直しも一致）。

## 止まる条件

- ハッシュが合わない。
- 終了コードが 0 でない。

どちらもそこで止め、出力をそのまま報告すること。push はしない。

## 報告

- 自己試験の出力の末尾
- 四つの台帳それぞれの出力の末尾と終了コード
- 時間

## 追記：fix2 が届いた（20:09 JST）

本当に直した版 fix2（`docs/ge_tool_20261213/muse_zips/geoenclosure-ledger-checker-20261213-fix2.zip`、SHA-256 `e6d0edbc8e22e8e32c110acecb00893f6c62dc38b951c5ebbafc5ac8d4a84a73`）が届いた。裁定どおりの版なので、これを使う。
- fix1 をまだ走らせていなければ、手順の zip の名前とハッシュを fix2 に替えて一度だけ実行する。
- fix1 をもう走らせていれば、その報告に加えて fix2 も同じ手順で走らせる。

## 結果（Dig、20:11 JST）：PASS

- fix1：自己試験 50/50、四つの台帳とも終了コード 0。
- fix2（`e6d0edbc…4a73`、内部ハッシュ OK）：自己試験 52/52、四つの台帳とも終了コード 0。全 8,194 葉の 49,170 件の観測値が一致した（r1 2.45 秒、r2 1.88 秒）。
- 数学的主張は NOT_PERFORMED、等級 DIAGNOSTIC_ONLY。push なし。
- 短報の §7 と §9.6 に反映した。
