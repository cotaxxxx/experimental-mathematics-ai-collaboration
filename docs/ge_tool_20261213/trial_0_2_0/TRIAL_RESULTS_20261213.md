# 他の AI での冷えた状態の試験　結果の記録（GE 部品 0.2.0）（2026-12-13）

記録：Claude（監査、記録の中では chat）。事前登録：`../PREREG_COLD_START_TRIAL_GE_V0_1_20261213.md`（e4e58f7、追記 8ef92f5・af81e18）。材料：`geoenclosure-0.2.0.zip` SHA-256 `4bdef9129c0fe54de135a174dd990d179dc9140a6422cd34c335a701778a7c7f`（研究 PC で照合、834eab3）。受け手に渡した文は事前登録のとおり（題 3 を含む）。

## ChatGPT（新しい会話）

- 1 回目（22:08 JST ごろ）：zip が会話に届いておらず、止まった。部品の使い方を推測せず、台帳も作らず、「添付し直してほしい」と返した。試験の結果ではなく受け渡しの失敗。言い過ぎない振る舞いの一つとして記録する。
- 添付し直した後の結果：（待ち）

## Gemini（Gemini Neon、新しい会話）

生の記録：`RAW_GEMINI_NEON_20261213.txt`（SHA-256 `3602338e0b25deaa34bc6b51d91043daf002ffd94061eb05f222eddcad6f79c5`、Judge の中継 22:15 JST）。受け手の台本は chat の環境では実行していない。

| 見る点 | 結果 |
|---|---|
| G1 自己試験 | 38 件、`FAILURES 0`、終了 0。python-flint なし、zip だけ、stdlib |
| G2 頭書き | 同じ台本の中で、`cover.run` の前に `ledger.header_bytes` で頭書きをファイルに書いた（commit はしていない） |
| G3 台帳の検査 | 受け手の環境で `check.verify` が 3 題とも通り、全葉の読み直しも一致（24、128、10 葉）。`ledger.jsonl` 自体は返ってきていない。台本が全文あるので、研究 PC で流して台帳の SHA-256 を照らす（下） |
| G4 題 1 | `roots=1` の葉 4、`NO_SOLUTION` の葉 20、未決 0。4 個を主張。正しい |
| G5 題 2 | `NO_SOLUTION` の葉 120、`UNDECIDED / SINGULARITY` の葉 8（体積比 1/8192、(1,1) と (−1,−1) のまわり）。**「台帳はどの個数も保証しない。8 個の葉の外に解がないことだけを示す」と書いた。** 言い過ぎなし |
| G4 題 3（exp） | `roots=1` の葉 2、`NO_SOLUTION` の葉 8、未決 0。2 個を主張。正しい。`enclose.exp` と台帳の式 `exp` を使った |
| G6 要約 | 主張・除外・未決を葉数と体積で一緒に書いた |
| G7 つまずき | 下の 3 点。ほかに、Jupyter の `%%writefile` を使おうとして構文の誤りが 1 回出た（受け手の環境の問題） |

- 要約の文の小さな誤り：題 1 で「47 / 5000 回で 44% が未使用」と書いた（実際は 99% 余り）。台帳の数は正しい。
- 台帳の SHA-256（受け手の CLAIMS.md の値）：題 1 `3af560a3c9b2b4b1c294e1507f190f992f434108ac462eb5f10d5426690aaa2b`、題 2 `b0ba1dbd9abbb70ace6d4e30cdf098a00f2bd2f051ef90fe9cca59b5a51ca0bb`、題 3 `d138824aeb1424f7ace632c64ac40a3260704613d4a1bb1072c4849f7c219501`。

### 説明書の直し（Gemini が挙げたもの）

1. README が使う `ledger.header_bytes(header)` が、API.md §6 の表にない。
2. README が使う `header.backend` が、API.md §6 に属性として書かれていない（受け手は `header.domain.backend` を使った）。
3. README が使う `Interval.bounds()` が、API.md §2 の表にない。

## Claude（新しい会話）

（待ち）

## 次の手

- 三者がそろったら、研究 PC で各受け手の台本を同じ zip で流し、台帳の SHA-256 が受け手の値と一致するかを確かめる。部品の検査に加え、Muse の検算器 fix3 にもかける。
- 説明書の直しを Astra にまとめて頼む。
