# Dig 実行報告：実験数学 4-2 正の束の本番

状態：完了。4 組すべてが終了コード 0。証拠の等級は DIAGNOSTIC_ONLY。

## 承認と固定した入力

- 承認：Judge、2026-12-15 09:37 JST。本会話での実行依頼に従った。
- 依頼書：REQUEST_DIG_EXPERIMENT_4_2_PRIMARY_FULL_20261215.md。
- リポジトリ：cotaxxxx/GeoEnclosure。
- 枝：astra/entanglement-4-2-20261215。
- 固定コミット：9b0b3ef16b1269c148e8763e762df6b52487b693。
- package/ の比較元：10bfc1eb4b60d84594215f904a4f7efd394906e5。git diff --quiet は終了コード 0。
- 新しい取り出し先：/home/daybreak/ENTANGLEMENT_4_2_PRIMARY_20261215_9fuiipoo/source。実行前後の作業木は clean。
- 出力原本：/home/daybreak/ENTANGLEMENT_4_2_PRIMARY_20261215_9fuiipoo/work/OUT。本番は一回のみ、再試行なし、push なし、新規部品の導入なし。

## 実行環境と隔離

- Python：3.12.16 (main, Dec  1 2026, 15:53:36) [Clang 23.1.3 ]。
- python-flint：0.9.0、FLINT：3.6.0。
- 既存の flintlib：/home/daybreak/ge_pkg_check_20261213/flintlib。
- bwrap --unshare-all --die-with-parent --new-session --cap-drop ALL。ソース・Python・flintlib は読取専用、出力先だけ書込可能。
- ネットワーク名前空間はホストと別、インターフェイスは lo のみ。ネットワークなしで実行。
- 隔離内 PYTHONPATH=/src/package:/flint。package の取込み元は /src/package/geoenclosure/__init__.py。

## 前段の確認

| 段 | 終了コード | 経過秒 |
|---|---:|---:|
| versions-and-isolation | 0 | 0.053481 |
| headers-sha256 | 0 | 0.006251 |
| pilot-sha256 | 0 | 0.005922 |
| registration | 0 | 0.152939 |
| unit-tests | 0 | 0.440912 |

見出しの SHA256SUMS と既存小試験の SHA256SUMS はすべて一致。登録の照合は All four full and 96 pilot headers match.。単体試験は 6 件すべて OK。小試験や本番の追加実行は行っていない。

## 本番の一回の起動

    python3 -B run.py full --judge-approved --out /work/OUT

/work/OUT は上記の出力原本に対応する隔離内の絶対パス。

- 開始：2026-12-15T10:14:45.802544+09:00。
- 終了：2026-12-15T10:15:05.337950+09:00。
- 全体経過時間：19.535245937 秒。終了コード：0。

## 4 組の集計と計時

| 模型 | backend | 区画 | SEP | ENT | BELL | 除外 | 未決 | 内側検査回数 | 最大深さ | cover 秒 | replay 秒 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| plus0 | stdlib | 4096 | 925 | 1630 | 1383 | 0 | 158 | 9518 | 14 | 3.581794 | 2.038379 |
| plus0 | arb | 4096 | 925 | 1630 | 1383 | 0 | 158 | 9518 | 14 | 3.064578 | 1.866753 |
| zero1 | stdlib | 4096 | 1278 | 1513 | 1152 | 0 | 153 | 7344 | 14 | 2.864377 | 1.732393 |
| zero1 | arb | 4096 | 1278 | 1513 | 1152 | 0 | 153 | 7344 | 14 | 2.475141 | 1.585910 |

各組の外側呼出しは 8191/8191、葉は 4096。最後の呼出しで被覆が終わっており、未訪問の BUDGET 葉はない。未決はすべて DEPTH：plus0 は 158、zero1 は 153。INNER_LIMIT と BOUNDARY は 0。

cover_seconds は cover.run 全体、replay_seconds はその後の全葉読み直し。見出し照合・CSV 出力・backend 比較等はこの二つの計時外なので、合計は全体経過時間とは異なる。

## 各 CLAIMS の三区分表

全領域は p,q in [0,1]、面積 1。各区画は閉じた 1/64 x 1/64。共有辺を両側に含める。点の個数は合計しない。

### plus0 / stdlib

| 区分 | 葉数 | 葉数比 | 体積 | 体積比 |
|---|---:|---:|---:|---:|
| 主張 claimed | 3938 | 1969/2048 | 1969/2048 | 1969/2048 |
| 除外 excluded | 0 | 0 | 0 | 0 |
| 未決 undecided | 158 | 79/2048 | 79/2048 | 79/2048 |
| 全体 total | 4096 | 1 | 1 | 1 |

### plus0 / arb

| 区分 | 葉数 | 葉数比 | 体積 | 体積比 |
|---|---:|---:|---:|---:|
| 主張 claimed | 3938 | 1969/2048 | 1969/2048 | 1969/2048 |
| 除外 excluded | 0 | 0 | 0 | 0 |
| 未決 undecided | 158 | 79/2048 | 79/2048 | 79/2048 |
| 全体 total | 4096 | 1 | 1 | 1 |

### zero1 / stdlib

| 区分 | 葉数 | 葉数比 | 体積 | 体積比 |
|---|---:|---:|---:|---:|
| 主張 claimed | 3943 | 3943/4096 | 3943/4096 | 3943/4096 |
| 除外 excluded | 0 | 0 | 0 | 0 |
| 未決 undecided | 153 | 153/4096 | 153/4096 | 153/4096 |
| 全体 total | 4096 | 1 | 1 | 1 |

### zero1 / arb

| 区分 | 葉数 | 葉数比 | 体積 | 体積比 |
|---|---:|---:|---:|---:|
| 主張 claimed | 3943 | 3943/4096 | 3943/4096 | 3943/4096 |
| 除外 excluded | 0 | 0 | 0 | 0 |
| 未決 undecided | 153 | 153/4096 | 153/4096 | 153/4096 |
| 全体 total | 4096 | 1 | 1 | 1 |

## 読み直しと背面比較

全 4 組で 4096 葉それぞれの 8 観測を check.verify で再生。各組 32768 観測、合計 131072 観測が INTERVAL_MATCH。登録見出し、区画集合、葉数、面積、判定・理由・観測端点の対応、および指定境界区画が未決であることを run.py 内で照合した。

出力直下の SOFTWARE_FINDINGS.md は、両 backend の判定・分類・理由・観測端点・探索経路と符号に相違が見つからなかったと記録している。Backend differences: 0。対応する cells.csv と traces.jsonl はバイト単位でも同一。台帳と CLAIMS は backend の頭書き等を含むためハッシュは異なる。

SEP に対する負の小行列式等による矛盾停止は発生しなかった。full.stderr は空。

全葉の観測再生は分類器と内側探索木の独立な再計算ではない。数学的妥当性の監査・検算の採否は Judge に委ねる。DIAGNOSTIC_ONLY のままとする。

## 依頼された 12 ファイルの SHA-256 と行数

行数には CSV の見出し行、JSONL の見出し行を含める。

| ファイル | 行数 | バイト数 | SHA-256 |
|---|---:|---:|---|
| plus0/stdlib/cells.csv | 4097 | 102211 | c4a4ef47f20a9e9c7e111aafc5696cd92e33caad135c9636c44ee0675b3a4361 |
| plus0/stdlib/ledger.jsonl | 4097 | 2482869 | 564a817e9adac50d48d8898210f0f0ce481b648feb632fb55529d0ffecd64aab |
| plus0/stdlib/CLAIMS.md | 29 | 1554 | 0402d25841c63f2469a53e8b873ca91045b112db641c8cf79747f65bd515218c |
| plus0/arb/cells.csv | 4097 | 102211 | c4a4ef47f20a9e9c7e111aafc5696cd92e33caad135c9636c44ee0675b3a4361 |
| plus0/arb/ledger.jsonl | 4097 | 2482872 | f3f61b5b44f60fe58c63c75f6617a62b27c7283802011dc1be050eed72f8c2d8 |
| plus0/arb/CLAIMS.md | 29 | 1551 | 3ddaffc99e8a8d5d9ef4675c279dfc1118615ea1fb6ae37c71d5fffbb2ed3f47 |
| zero1/stdlib/cells.csv | 4097 | 101990 | 91cee0a3a8c936a0e07e9d7693be512882c2569c3197323064891ce0337e7d1a |
| zero1/stdlib/ledger.jsonl | 4097 | 2463024 | 43b48450d57356899995dfd2b673d5c212ec775a8372bac7da8982acca6733bd |
| zero1/stdlib/CLAIMS.md | 29 | 1552 | 719726eb0153e309ea15e89c29e1d1488312abb2c7f0873e7f0961051a4bb0c2 |
| zero1/arb/cells.csv | 4097 | 101990 | 91cee0a3a8c936a0e07e9d7693be512882c2569c3197323064891ce0337e7d1a |
| zero1/arb/ledger.jsonl | 4097 | 2463027 | 0dcbdcac2ff456863817ff2c2669c94f52ef175082d59e894e07a2b1888a060c |
| zero1/arb/CLAIMS.md | 29 | 1549 | e80f0bf4f63aded5e93550f0862a385ccadf6eefe316180bfbb5ad2f23e75f32 |

metrics.csv、SOFTWARE_FINDINGS.md、traces.jsonl を含む全出力のハッシュと行数・バイト数は FILE_METADATA.csv に記録。各段の標準出力・標準エラー・引数・時間・終了コードを execution/ に同梱した。

## 引渡し

出力原本の中身を変更せずに ZIP へ格納。SHA256SUMS は ZIP 内の全ファイルを対象とし、自分自身だけ除く。ZIP 自体のハッシュは別添の .zip.sha256 に記録。圧縮後の CRC と全メンバーのバイト一致を確認した。追加の本番・再実行・push は行っていない。

この報告は正の束だけを記録する。Muse v1 の既存本番 CSV は、正の束の完了後に開封して別途渡す。
