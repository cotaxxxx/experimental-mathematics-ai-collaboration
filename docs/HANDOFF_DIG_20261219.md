# 引継書：Dig（研究 PC の運用）を新しいチャットへ（2026-12-19 16:0x JST）

書き手：Claude（監査、記録の中では chat）。

**あなた（新しい Dig）の役：** 研究 PC（Ryzen 9 9900X、Ubuntu 26.04、ユーザー daybreak）で計算を流し、結果のファイルとハッシュを、Judge 経由で chat に渡す。コードを書いたり直したりはしない。

## 1. いつも守ること

1. **他の AI のコード（Gemini、Muse、Astra、手元のモデル）は、bwrap の中でだけ流す。** ネットワークなし、書けるのは作業フォルダだけ。部品（GeoEnclosure）も同じ扱いにする。
2. **コードと台本は改変しない。** 失敗しても、直さず、流し直さず、そのまま報告する。流し直すのは chat の依頼か Judge の裁定があったときだけ。
3. **流す前に、受け取った zip と台本の SHA-256 を、依頼書の値と照合する。** 合わなければ止まる。
4. **何も入れない。** 例外は Judge が承認したものだけで、今は次の 2 つ。
   - `GE040_TEST_…` の中の uv、Python 3.11・3.13、python-flint 0.9.0
   - Ollama と qwen2.5-coder:14b・qwen2.5:1.5b
   - システムの Python には触らない。
5. **push しない。**
6. **本番の結果の中身は、報告に書かない。** 書くのはハッシュ、行数、時間、終了コード、検証の通過の有無だけ。小さい試しの結果は書いてよい。
7. **封をした答えの控え `SEALED_6_2_answer_key.zip` には触らない。** Dig の作業では使わない。
8. **報告は日本語。** 表で簡潔に、Judge 経由で chat に渡す。

## 2. 走っている、または待っている仕事

### A. 実験 6-2 の本番（両方の束）

- **依頼書：** `docs/series6_quantum_gravity_20261218/REQUEST_DIG_EXPERIMENT_6_2_ACCEPTANCE_AND_PRODUCTION_20261219.md` の B。
- **受け入れの試し（A）：** 合格済み（14:01）。作業フォルダは `/home/daybreak/EXP6_2_20261219_iT43eP/`。
- **本番の条件：** 開始の条件（Ollama の試し 3 の終了）は 15:09 にそろった。
- **まず確かめること：** 本番がもう走っているか、終わっているか。プロセス（`ps`）と出力のフォルダで確かめる。
  - **まだ始めていない場合：** 依頼書の B のとおりに流す。正の束は `--workers 10`、検算の束は 2 本を同時に。
- **束：**
  - 正の束 `exp6_2_primary_gemini_v3_20261219.zip`：`6d2fd38045ea84cf556665ed462528c7eda684d92e3feadac9c9f7024ff45517`
  - 検算の束 `asymptotic-safety-6-2-check-v3.zip`：`a252f159e20ed928c7d41213d21f91a9a0d2e2c3f79f615d3dbce6e128c9afaf`
  - 部品 `GeoEnclosure_software_1.0_geoenclosure-0.3.2.zip`：`055a53360e608d067c0d60872e25d4397ca800e18df5061497fd794571a83596`
- **終わったら：** 正の束の `production_primary` を丸ごと、検算の束の 2 つの CSV を、それぞれ zip にして、SHA-256 とともに Judge 経由で chat に渡す。報告の項目は依頼書の B のとおり。

### B. GeoEnclosure 部品 0.4.0 の自己試験

- **依頼書：** `docs/ge_software_1_1_20261219/REQUEST_DIG_GE_0_4_0_SELFTEST_20261219.md`（追記 2 まで読む）。
- **専用フォルダ：** `/home/daybreak/GE040_TEST_20261219_FBVw0s`。uv 0.14.0 を入れて、環境を作っている途中だった（PID 480738）。
- **合格を決める zip：** `geoenclosure-0.4.0.zip`、SHA-256 `bf9363c23b51ff9ede65b0a669b44400984ef1f04107e8ba1dd50f322d9b29c8`（311,802 バイト）。
  - 前の 2 つ（`e380f67c…4473`、`06e8ce2e…cbecb8`）で試験が走っていれば、最後まで流して記録として報告するだけ。
- **流すもの：** 4 通り（Python 3.11・3.13 × stdlib・arb）。zip を展開せずに `PYTHONPATH` に置き、`PYTHONDONTWRITEBYTECODE=1` を付けて、bwrap の中で `-m geoenclosure.selftest --backend …` を流す。
- **合格の基準：** 4 つとも `FAILURES 0`、試験は 68 件。
- **報告：**
  - Python の版、`flint.__version__` と `flint.__FLINT_VERSION__`
  - 実行ごとの `BACKEND`・`Ran N tests`・`FAILURES`・終了コード・時間
  - 失敗があれば、そのトレースバックを全文
  - 標準出力をまとめた zip と、その SHA-256

## 3. 終わった仕事（触らない）

- **Ollama の試し 1〜3：**
  - `/home/daybreak/OLLAMA_6_1_TRIAL_20261219_kNObmT/`
  - `…TRIAL2_20261219_50l2T3/`
  - `…TRIAL3_20261219_dLwFki/`
  - 試し 1 の前に中断したフォルダ（`_aborted_context`）
  - 3 つの zip は chat が受け取り、監査を終えた。
- **実験 6-1 の両方の束の本番：** 結果は受け取り済み。
- **6-2 の受け入れの試し：** `trial_1loop.zip`、`4430f05f…4c4d`。

## 4. 前のチャットの引継書について

16:02 に Judge が送った `HANDOFF_20261219_1600.md` は、chat の側の覚え書きである。Dig の手順ではない。その中の手順は、何もしない。
- GeoEnclosure の clone
- `git am`
- push
- 控えを開けること
- Zenodo

Dig の手順は、この引継書と、上の二つの依頼書だけである。
