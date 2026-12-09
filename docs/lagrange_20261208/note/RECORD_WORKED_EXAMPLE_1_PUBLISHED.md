# 記録：GeoEnclosure 実例 1（ラグランジュ点）を Zenodo で公開した（2026-12-09）

記録：Claude（通常監査）。公開したのは Judge（古田勝士）。時刻はこの記録を加えた commit を正とする。

- DOI：`10.5281/zenodo.25006930`（全版共通の DOI は `10.5281/zenodo.25006929`、下書きのプレビューの表示による）
- 表題：GeoEnclosure Worked Example 1: 10 Slabs Undecided after 470 Seconds, All 13 Slabs Covered in 0.08 Seconds — The Lagrange Points as a Test Case
- 著者：Furuta, Katsushi（DAYBREAK、ORCID 0009-0005-3129-8043）
- 種別：Publication / Working paper、Open。Published December 9, 2026、Version 1.0。
- ライセンス：CC BY 4.0（文書）、MIT（コード）。言語：Japanese、English。
- Keywords（九語）：GeoEnclosure; interval arithmetic; computer-assisted proof; restricted three-body problem; Lagrange points; Krawczyk method; reproducibility; experimental mathematics; rigorous numerics
- Related works：Is supplement to 10.5281/zenodo.24421364、References 10.5281/zenodo.24581453、Is supplemented by https://github.com/cotaxxxx/GeoEnclosure

## 公開したファイル

| ファイル | SHA-256 | MD5（Zenodo の画面と一致） |
|---|---|---|
| `GeoEnclosure_Worked_Example_1_EN.md` | `86716b00962f96c9f2e166660c6cec12581e1ed47f555db219292eb4a20063ea` | `7a49017f11ed704f43a3d0d99f264ce5` |
| `GeoEnclosure_Worked_Example_1_JA.md` | `ef6f29657bc51f0566e998692bdb4b364f7e5eed8d77456f1b139a061e697643` | `bd74376ee031e898329112ddcbdff2de` |
| `GeoEnclosure_Worked_Example_1_package_v1.0.zip` | `fcdcc9613fb745a21119959c7707ee859bc0a2e562842eeac498ff2c2e461d81` | `14eb86864a6cca34f6c134229f86b228` |

zip は 2026-12-09 夜に同じ手順で組み直したもの（`4db089d`、ファイルごとの一覧は `PACKAGE_v1.0_REBUILD_SHA256SUMS.txt`）。朝の zip（`f9e570e0…faa96`）は公開していない。

## chat が確かめたこと・確かめていないこと

- 確かめた：公開前のプレビューの画面で、三つのファイルの MD5、著者、日付、版、種別、説明文、ライセンス、言語、キーワード、関連 DOI、最初に表示されるファイル（英訳）。公開後の一覧の画面で、公開済みの印と表題。
- 確かめていない：Zenodo のページを chat の環境から直接開くこと（開けない）。全版共通の DOI の解決。

## 経過

- 表題は、公開前に末尾「— The Lagrange Points as a Test Case」を足した（Judge、ボタン）。短報の見出しは変えていない。
- 予約した DOI は短報と zip の中に書き入れていない（裁定 `1e0ce71`）。
- 書き戻し：GeoEnclosure main の `examples/README.md`（`f68fb96a2ad4465bb60a07e882d7eb14ad51b3f3`）。

## 残り

- Dig：STATE の更新（下の依頼文）。

## Dig への依頼文（STATE の更新。Judge の許可のもとで）

GeoEnclosure 実例 1（ラグランジュ点）を 2026-12-09 に Zenodo で公開した。doi:10.5281/zenodo.25006930、Version 1.0、Working paper。結果の採用は Judge 2026-12-09（A1 相当、証拠の等級は DIAGNOSTIC_ONLY）。記録は experimental-mathematics-ai-collaboration の `docs/lagrange_20261208/note/RECORD_WORKED_EXAMPLE_1_PUBLISHED.md`。GeoEnclosure の `examples/README.md` は更新済み（`f68fb96a2ad4465bb60a07e882d7eb14ad51b3f3`）。STATE に、公開済みの成果としてこの一行を加えてください。ほかの項目は変えないでください。
