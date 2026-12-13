# 記録：GeoEnclosure 実験数学 2-1（トラスと重力レンズ）を Zenodo で公開した（2026-12-13）

記録：Claude（監査、記録の中では chat）。公開したのは Judge（古田勝士）。時刻はこの記録を加えた commit を正とする。

- DOI：`10.5281/zenodo.25141560`（予約した DOI。全版共通の DOI は `10.5281/zenodo.25141559`、プレビューの表示による）
- 表題：GeoEnclosure Experiment 2-1: Two Bars in a Shallow Arch and a Gravitational Lens Made of Two Galaxies Obey Equations of the Same Form — Equilibrium Counts per Load Cell by Interval Arithmetic; Revising the Shared Search and Certification Rules Cut the Undecided Cells to About One Fifth
- 著者：Furuta, Katsushi（DAYBREAK、ORCID 0009-0005-3129-8043）
- 種別：Working paper、Open。Published December 13, 2026、Version 1.0。ライセンス CC BY 4.0・MIT。言語 Japanese、English。Publisher Zenodo。
- Keywords 17 語：GeoEnclosure から pseudo-caustic まで（投稿票 `ZENODO_SUBMISSION_SHEET_EXPERIMENT_2_1_20261213.md`）。
- Related works（12 行）：
  - Is supplement to：研究ノート 10.5281/zenodo.24421364（Working paper）
  - References：1-5 10.5281/zenodo.25119593、実例 3 10.5281/zenodo.25046672（Working paper）
  - References：Pigoski & Duffy 10.1115/1.2826717、Hines, Marsh & Duffy 10.1177/027836499801700108、Kwasniewski 10.1016/j.ijnonlinmec.2008.08.011（DOI、Journal article）
  - References：Evans & Wilkinson https://arxiv.org/abs/astro-ph/9712087、Shin & Evans https://arxiv.org/abs/0804.3743（URL、Journal article。arXiv の識別子は DOI と判定されて弾かれたため URL で入れた）
  - Is supplemented by：https://github.com/cotaxxxx/GeoEnclosure（Software）、astra/truss-2-1-v2-20261213 の examples/truss-2-1/v2（Software）、dig/truss-2-1-v2-result-20261213 の examples/truss-2-1/v2/results（Dataset）
  - Is documented by：experimental-mathematics-ai-collaboration の docs/truss_20261213（Other）

## 公開したファイル

| ファイル | 大きさ | SHA-256 | MD5（Zenodo の画面と一致） |
|---|---|---|---|
| `GeoEnclosure_Experiment_2-1_EN.md` | 38,550 B | `9b5a4b29b859b0210edc3d1ccb051746660ec0ad67e57015b22bb591358fa555` | `67bc5c742546340872fcb8740b3fa7b3` |
| `GeoEnclosure_Experiment_2-1_JA.md` | 38,420 B | `ae4ceaccfe5b53a58a6764c77d0da2f42dadc841952623174f6dd312255cf1b7` | `cfa9c6f44ccf4b0bc657e059313ae692` |
| `GeoEnclosure_Experiment_2-1_package_v1.0.zip` | 6,451,367 B | `eaaa1529092e18fdb07746170513c84546e65bcd36308e6b9cac1aa4c5c4f896` | `ac8b5b008bf785c5c14ec12b3b5349d9` |
| `GeoEnclosure_Experiment_2-1_figure_1.zip` | 459,317 B | `98f30aa65e8aff671e745c4cc1f568674bdadb1a7bdb4d3df6e731028d0507c4` | `1287930e9dc5213e57b4727ff21deb07` |

パッケージ zip の中身の一覧は `PACKAGE_2-1_v1.0_SHA256SUMS.txt`（318 行）。

図の zip（無圧縮、日付 2026-12-13 00:00）の中身は次の 4 個。PNG 2 枚は commit b7750f8 の `figure_2_1/` のものと同じ。

| 中身 | 大きさ | SHA-256 | MD5 |
|---|---|---|---|
| `figure_2_1_ja.png` | 233,208 B | `87f98684ff1cab408cc3665ec2ae4c13d0ed66f940094eb56c7c046296792204` | `148825eb591a9afd6938d4bf9037de0d` |
| `figure_2_1_en.png` | 225,393 B | `673c096e0052b2b92870eb39633b39e091039edd7b8ef853d49b1dad93905ead` | `0197889f4a2925eca2a5a1ee6e3a071f` |
| `SHA256SUMS.txt` | 168 B | 上の 2 行 | — |
| `MD5SUMS.txt` | 104 B | 上の 2 行 | — |

## chat が確かめたこと・確かめていないこと

- 確かめた：
  - 公開前のプレビューの写真（最終は 13:08 JST ごろ）：表題、著者「Furuta, Katsushi」と ORCID の印、引用「Furuta, K. (2026).」、説明文、日付、版、種別、キーワード 17 語、関連資料 12 行（Journal article の 5 行を含む）、ライセンス、言語、全版共通の DOI。
  - 同じプレビューのファイル欄：4 個の MD5 がすべて一致し、合計 7.0 MB で余分なファイルがないこと。
  - 公開後の一覧の写真（13:09 JST）：公開済みの印、December 13, 2026 (1.0)、Working paper、Open、表題、著者。一覧の上から 2-1、1-5、1-4 の順。
- 公開後の照合（研究 PC、Dig の報告、13:15 JST ごろ。chat の環境からは Zenodo を開けないため依頼した）：
  - API `https://zenodo.org/api/records/25141560` は HTTP 200。doi 10.5281/zenodo.25141560、concept 10.5281/zenodo.25141559、date 2026-12-13、version 1.0、related 12、keywords 17、files 4。
  - 4 ファイルを取り直し、大きさ、MD5、SHA-256 がすべて上の表と一致。
  - DOI の解決：doi.org はまず `https://zenodo.org/doi/10.5281/zenodo.25141560` へ転送し、最後は `https://zenodo.org/records/25141560`（HTTP 200）に着く。
  - Dig の判定 PASS。push はしていない。
- 確かめていない：なし（Zenodo のページを chat の環境から直接は開いていない。照合は研究 PC で行った）。

## 経過

- 最初のプレビューで 4 点を直した：
  1. 図の PNG 2 枚が入っていなかった。
  2. Kwasniewski の行が Working paper になっていた。
  3. arXiv の 2 行がなかった。
  4. 著者の名が小文字で、引用に余分な点が出ていた（「Furuta, . katsushi .」）。
- arXiv の 2 行は、識別子の欄に括弧書きまで入り、種類が DOI のままで弾かれた（Invalid DOI identifier）。投稿票の代わりの手どおり URL で入れた。
- 図の PNG は、入れた 2 枚の MD5 が合わなかった：
  - en は `ccd4db18…`、231.2 kB
  - ja は `2245d692…`、239.0 kB で、名前も `figure_2_1_ja(3).png` に変わっていた

  1-5 と同じく、保存の途中で作り直されたものと見られる。投稿票の手どおり、図 2 枚を zip（`GeoEnclosure_Experiment_2-1_figure_1.zip`）に包んで入れ、作り直された PNG 2 枚は外した。1-5 と違い、包んだ zip をそのまま公開ファイルとして残した。
- 差し替えの途中で、一度パッケージ zip を誤って外した。chat が上げる 4 ファイルを渡し直し、最後のプレビューで 4 個とも MD5 の一致を確かめた。
- 予約した DOI は短報と zip の中に書き入れていない。予約の記録（`RECORD_EXPERIMENT_2_1_RESERVED_DOI_20261213.md`）も zip に入れていない。
- 書き戻し：GeoEnclosure main の `examples/README.md` に、第 2 系列（構造力学）の欄を作って 2-1 の行を加える（この記録の後の commit）。
- これで第 2 系列（トラス）の最初の報告を公開した。
