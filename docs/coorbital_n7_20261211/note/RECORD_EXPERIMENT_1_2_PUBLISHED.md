# 記録：GeoEnclosure 実験数学 1-2（共軌道衛星 N = 7）を Zenodo で公開した（2026-12-12）

記録：Claude（監査、記録の中では chat）。公開したのは Judge（古田勝士）。時刻はこの記録を加えた commit を正とする。

- DOI：`10.5281/zenodo.25110440`（全版共通の DOI は `10.5281/zenodo.25110439`、プレビューの表示による）
- 表題：GeoEnclosure Experiment 1-2: Do the Equilibria of Seven Satellites Run Out at Five? — Two Interval-Arithmetic Diagnoses Agree on 5 Classes, and the Naive Count Did Not Finish
- 著者：Furuta, Katsushi（DAYBREAK、ORCID 0009-0005-3129-8043）
- 種別：Working paper、Open。Published December 12, 2026、Version 1.0。ライセンス CC BY 4.0・MIT。言語 Japanese、English。Publisher Zenodo。
- Keywords 14 語：GeoEnclosure、global enclosure、interval arithmetic、Krawczyk method、validated numerics、all-solutions search、computer-assisted proof、reproducibility、experimental mathematics、central configurations、coorbital satellites、1+N body problem、reflection symmetry、open problem。
- Related works：
  - Continues：実験数学 1-1 10.5281/zenodo.25084628（Working paper）
  - Is supplement to：研究ノート 10.5281/zenodo.24421364（Working paper）
  - Is supplemented by：https://github.com/cotaxxxx/GeoEnclosure（Software、URL）
  - References：実例 1〜5（Working paper）、Albouy & Fu 2009（10.1098/rspa.2009.0115、Journal article）、Xu 2013（10.1007/s12346-012-0089-6、Journal article）
- Citation（APA の表示）：Furuta, K. (2026). GeoEnclosure Experiment 1-2: … (Version 1.0). Zenodo. https://doi.org/10.5281/zenodo.25110440

## 公開したファイル

| ファイル | 大きさ | SHA-256 | MD5（Zenodo の画面と一致） |
|---|---|---|---|
| `GeoEnclosure_Experiment_1-2_EN.md` | 41,142 B | `84025642e45cc1a163284f7bb09c50cd29d4537a3eda33eb3cf8124440b2dac0` | `f5a249d71cff6a139a2721732eaf9de4` |
| `GeoEnclosure_Experiment_1-2_JA.md` | 41,418 B | `258cb266e4d337a08c4a8924a49d76cf6fb86ffa658fd3252f0f6ca3114b2409` | `f3e5e67d2953660b29d3ba19ec9f26a4` |
| `GeoEnclosure_Experiment_1-2_package_v1.0.zip` | 64,135,062 B | `e8295856baa864ee268cc53934a32069c5baa27f35de94ac8dd90f72f9eaf7cd` | `71d58e4cac7f7966d7f3c560dbcaa700` |

zip の中身の一覧は `PACKAGE_1-2_v1.0_SHA256SUMS.txt`（281 ファイル）。

## chat が確かめたこと・確かめていないこと

- 確かめた：
  - 公開前のプレビューの写真（11:51〜11:52 JST）：三つのファイルの MD5 と大きさ、表題、著者と ORCID の印、説明文、日付、版、種別、キーワード、ライセンス、言語、関連資料、予約 DOI と全版共通の DOI、Citation。
  - 直した後のプレビューの写真（11:56 JST）：Albouy & Fu の行が Journal article になったこと。
  - 公開後の一覧の写真（11:57 JST）：公開済みの印、December 12, 2026 (1.0)、Working paper、Open、表題、著者。
- 確かめていない：Zenodo のページを chat の環境から直接開くこと。DOI の解決。

## 経過

- プレビューで、Albouy & Fu (2009) の参照の種別が Working paper になっていた（1-1 と同じ）。Judge が Journal article に直してから公開した。次からは、投稿票の作り方の注意に入れる。
- 予約した DOI は短報と zip の中に書き入れていない（予約の記録 073d837）。
- 書き戻し：GeoEnclosure main の `examples/README.md`（`c1009c155d4c8d9019810d70f5df44df3915c822`、実験数学の表に 1-2 の行を加え、1 行目を 1-1 とした）。
