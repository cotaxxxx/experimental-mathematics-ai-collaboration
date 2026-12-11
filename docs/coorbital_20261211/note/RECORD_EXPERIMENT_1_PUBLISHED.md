# 記録：GeoEnclosure 実験数学 1（共軌道衛星 N = 6、答え合わせ N = 4）を Zenodo で公開した（2026-12-11）

記録：Claude（監査、記録の中では chat）。公開したのは Judge（古田勝士）。時刻はこの記録を加えた commit を正とする。

- DOI：`10.5281/zenodo.25084628`（全版共通の DOI は `10.5281/zenodo.25084627`、プレビューの表示による）
- 表題：GeoEnclosure Experiment 1: The Equilibria of Six Satellites Ran Out at Three (Conditionally) — Equal-Mass Coorbital Satellites, an Answer Check at N = 4 and an Interval-Arithmetic Diagnosis at N = 6
- 著者：Furuta, Katsushi（DAYBREAK、ORCID 0009-0005-3129-8043）
- 種別：Working paper、Open。Published December 11, 2026、Version 1.0。ライセンス CC BY 4.0・MIT。言語 Japanese、English。Publisher Zenodo。
- Keywords 13 語：GeoEnclosure、interval arithmetic、computer-assisted proof、central configurations、coorbital satellites、1+N body problem、relative equilibria、Krawczyk method、reflection symmetry、reproducibility、experimental mathematics、rigorous numerics、open problem。
- Related works：
  - Is supplement to：研究ノート 10.5281/zenodo.24421364（Working paper）
  - Is supplemented by：https://github.com/cotaxxxx/GeoEnclosure（Software、URL）
  - References：実例 1〜5（25006930・25021789・25046672・25047991・25049180、Working paper）、Albouy & Fu 2009（10.1098/rspa.2009.0115、Journal article）
- Citation（APA の表示）：Furuta, K. (2026). GeoEnclosure Experiment 1: … (Version 1.0). Zenodo. https://doi.org/10.5281/zenodo.25084628

## 公開したファイル

| ファイル | 大きさ | SHA-256 | MD5（Zenodo の画面と一致） |
|---|---|---|---|
| `GeoEnclosure_Experiment_1_EN.md` | 28,689 B | `f4010d10ea319187a6c2031b9d95569fecd9d748c93522a591c2ab3d636e1a16` | `fdf64a41940b74937fe290304ab2e8d4` |
| `GeoEnclosure_Experiment_1_JA.md` | 29,511 B | `d30142fb6dd23fae333790a710fa882c8a3ec35e94742d1271e8c2c8e8c17a37` | `14b30a31fee9d3d3b361178b82e4b1b2` |
| `GeoEnclosure_Experiment_1_package_v1.0.zip` | 11,587,844 B | `e5699b0dfc0392e21d106016d9ee73a4fa1faaba1b9751290350e8ab9d5a58d6` | `29ce3d2205f0428844ed13b6fd67d222` |

zip の中身の一覧は `PACKAGE_v1.0_SHA256SUMS.txt`（278 ファイル）。

## chat が確かめたこと・確かめていないこと

- 確かめた：
  - 公開前のプレビューの写真（19:03 JST）：三つのファイルの MD5 と大きさ、表題、著者と ORCID の印、Citation、日付、版、種別、説明文、ライセンス、言語、キーワード、関連資料、予約 DOI と全版共通の DOI。
  - 直した後のプレビューの写真（19:09 JST）：Albouy–Fu の行が Journal article になったこと。
  - 公開後の一覧の写真（19:10 JST）：公開済みの印、December 11, 2026 (1.0)、Working paper、Open、表題、著者。
- 確かめていない：Zenodo のページを chat の環境から直接開くこと。DOI の解決。

## 経過

- プレビューで、Albouy & Fu (2009) の参照の種別が Working paper になっていた。Judge がボタンで「種別を直して Publish（推奨）」を選び、Journal article に直してから公開した。
- 予約した DOI は短報と zip の中に書き入れていない（実例 1〜5 と同じ。予約の記録 23fd6cf）。
- 名前：短報は「実験数学 1／Experiment 1」（裁定 9022f86 の追記 83fb3a1）。裁定や記録のファイル名は、追跡のため「WORKED_EXAMPLE_6」のまま残した。
- 書き戻し：GeoEnclosure main の `examples/README.md`（`2d314580f05c8bfa1f5773012914a78bf9538b42`、実験数学の一覧を新しく設けて 1 行目に加えた）。
