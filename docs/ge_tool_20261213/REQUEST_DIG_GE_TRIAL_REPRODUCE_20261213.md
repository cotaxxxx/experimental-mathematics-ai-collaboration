# 依頼：Dig へ　他の AI での試験の結果を研究 PC で再現する（2026-12-13）

依頼：Claude（監査、記録の中では chat）。試験の結果：`trial_0_2_0/TRIAL_RESULTS_20261213.md`（experimental-mathematics-ai-collaboration）。push はしない。新しい部品は入れない（Git は既にあるものを使う）。

受け手の台本は、他の AI が書いたものなので、**信頼しない資料として扱う**。新しい空のフォルダごとに 1 本ずつ、`python3 -I`（ChatGPT の台本は `-u` も可）で流し、作業フォルダの外のファイルには触れさせない。中身を読んで、ネットワークやフォルダの外への書き込みがないことを先に確かめる。

## 材料

- `geoenclosure-0.2.0.zip`（SHA-256 `4bdef9129c0fe54de135a174dd990d179dc9140a6422cd34c335a701778a7c7f`、前回 Judge に渡したもの）。
- 台本（リポジトリの `docs/ge_tool_20261213/trial_0_2_0/` の下）：
  - Gemini：`gemini/run_tasks.py`（SHA-256 `36b1d73e…b3f4`）。中の `ZIP_NAME = "geoenclosure-0.2.0(2).zip"` に合わせ、zip をその名前で置く（台本は書き換えない）。
  - ChatGPT：`chatgpt/run_tasks.py`（`263a99b7…51b2`）。`python3 -u run_tasks.py --zip geoenclosure-0.2.0.zip --out results`。
  - Claude：`claude/geo_tasks.py`（`f1e9d169…d9b0`）。`python3 -I geo_tasks.py <zip> register` の後、フォルダで `git init`、`git add task1/header.jsonl task2/header.jsonl task3/header.jsonl && git commit`、その commit で `python3 -I geo_tasks.py <zip> run taskN <commit>` を題ごとに。

## 照らす値（台帳の SHA-256、受け手の CLAIMS.md の値）

| 受け手 | 題 1 | 題 2 | 題 3 |
|---|---|---|---|
| Gemini | `3af560a3c9b2b4b1c294e1507f190f992f434108ac462eb5f10d5426690aaa2b` | `b0ba1dbd9abbb70ace6d4e30cdf098a00f2bd2f051ef90fe9cca59b5a51ca0bb` | `d138824aeb1424f7ace632c64ac40a3260704613d4a1bb1072c4849f7c219501` |
| ChatGPT | `de85836b6cf43b80aac29f1f2574156d4d25db751b8a6f0d49ca426a32d6426b` | `786e892441dc48db38b9310ff8d8c48d0f3c5cc70dbb221e6450bfa1656e6767` | `2bd8cc852bbe4aa42d2c2a2729d7c435cbeb527025e3ea4f8a52c87cfb55e28a` |
| Claude | `eaf3c13755f689ea2f38db4b2d7e908d2eae611d8ce719385de77bbe9065d4df` | `74adcb4006f5efb5a2c6db33e883497ccfcea8d8fa406701caf9d72d204d0ce9` | `033a7da27a4987d542dea0c3d1c6d55e6749e787583f552fc616eb68516a0b8a` |

- Python の版は受け手と違ってよい（stdlib の端は版によらず決まる）。
- 加えて、リポジトリに保存した ChatGPT と Claude の台帳 6 本（`chatgpt/`、`claude/` の `task*_ledger.jsonl` と `task*_CLAIMS.md`）を、部品の `check.verify(フォルダ, leaves=全葉, backend="stdlib")` で読み直す（ファイル名を `ledger.jsonl`・`CLAIMS.md` にしてフォルダごとに置く）。

## 報告

受け手ごとに、流した台本の SHA-256、9 本の台帳の SHA-256 と上の表との一致、自己試験の結果、時間。保存した 6 本の読み直しの結果。一致しないものがあれば、そこで止めて差分の最初の行を書く。
