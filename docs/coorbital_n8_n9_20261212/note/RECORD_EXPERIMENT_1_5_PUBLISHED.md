# 記録：GeoEnclosure 実験数学 1-5（共軌道衛星問題の総評）を Zenodo で公開した（2026-12-12）

記録：Claude（監査、記録の中では chat）。公開したのは Judge（古田勝士）。時刻はこの記録を加えた commit を正とする。

- DOI：`10.5281/zenodo.25119593`（全版共通の DOI は `10.5281/zenodo.25119592`、プレビューの表示による）
- 表題：GeoEnclosure Experiment 1-5: A Review of the Coorbital Satellite Problem with GeoEnclosure — Two Versions Differing Only in the Setup, a Check Bundle by a Different Maker, and an Audit, for N = 4, 6, 7, 8, 9
- 著者：Furuta, Katsushi（DAYBREAK、ORCID 0009-0005-3129-8043）
- 種別：Working paper、Open。Published December 12, 2026、Version 1.0。ライセンス CC BY 4.0・MIT。言語 Japanese、English。Publisher Zenodo。
- Keywords 16 語：AI-assisted research、design supervision、verification process を含む（投稿票 `ZENODO_SUBMISSION_SHEET_EXPERIMENT_1_5_20261212.md`）。
- Related works（17 行）：
  - Is supplement to：研究ノート 10.5281/zenodo.24421364（Working paper）
  - Continues：実験数学 1-4 10.5281/zenodo.25114965（Working paper）
  - References：1-3 25113435、1-2 25110440、1-1 25084628、実例 1〜5（25006930、25021789、25046672、25047991、25049180）（いずれも Working paper）
  - References：Albouy & Fu 10.1098/rspa.2009.0115、Albouy, Cabral & Santos 10.1007/s10569-012-9431-1、Casasayas, Llibre & Nunes 10.1007/BF00693325、Xu 10.1007/s12346-012-0089-6（4 行とも Journal article）
  - References（URL）：kv https://verifiedby.me/kv/、IBEX https://github.com/ibex-team/ibex-lib（Software）
  - Is supplemented by：https://github.com/cotaxxxx/GeoEnclosure（Software、URL）

## 公開したファイル

| ファイル | 大きさ | SHA-256 | MD5（Zenodo の画面と一致） |
|---|---|---|---|
| `GeoEnclosure_Experiment_1-5_EN.md` | 38,866 B | `57dafe5d571bebfb4ee9ea808f5b9087244759e1da4b078a792383c1d634b199` | `09a0545f6ba29b1982c514d4181e7253` |
| `GeoEnclosure_Experiment_1-5_JA.md` | 40,163 B | `e0f279bb5548e897890ecf4f88ffec59b369f5010f08631d2a987d9fda107fe5` | `a3ec9e8535111a0eff8e03a0581d82e0` |
| `GeoEnclosure_Experiment_1-5_package_v1.0.zip` | 536,084 B | `88f2fe0074b8bb3007ae52dd474e5cb5907a2069ed1c7b32a5ce70f781c04f98` | `4f45f2499576685ed620962dbfd06492` |
| `figure_1_5_en.png` | 208,929 B | `a053f23f956811ed4a315c22a18863d4bc915e797963ed82f15e48dd8a449391` | `41a9909e259d0eca981881100bc058e2` |
| `figure_1_5_ja.png` | 205,140 B | `bef28f73f84f34b6420eb6c51de0043ba6f52abc17c95e5b71b9539ab996050d` | `e51d2d26585f42342cb4e6cef4a28235` |

zip の中身の一覧は `PACKAGE_1-5_v1.0_SHA256SUMS.txt`（24 行）。新しい計算はないので、束と台帳は入れていない（1-1〜1-4 の再現一式にある）。図の PNG は commit 28c1438 のものと同じ。

## chat が確かめたこと・確かめていないこと

- 確かめた：
  - 公開前のプレビューの写真：表題、著者と ORCID の印、説明文、日付、版、種別、キーワード 16 語、関連資料 17 行（Journal article の 4 行を含む）、ライセンス、言語、DOI と全版共通の DOI。
  - 入れ直した後のプレビューの写真：五つのファイルの MD5 がすべて一致し、余分なファイルがないこと。
  - 公開後の一覧の写真（19:44 JST）：公開済みの印、December 12, 2026 (1.0)、Working paper、Open、表題、著者。一覧の上から 1-5、1-4 の順。
- 確かめていない：Zenodo のページを chat の環境から直接開くこと。DOI の解決。

## 経過

- 関連資料の Journal article 4 行は、最初のプレビューから正しかった（1-1・1-2・1-4 では Working paper に化けていた）。
- 図の PNG は、最初に入れた 2 枚の MD5 が合わなかった（ja `a7dbfd20…` 210.9 kB、en `2bbfa37d…` 214.7 kB。commit したどの版とも合わず、保存のときに作り直されたものと見られる）。Judge の裁定「入れ直す」により、PNG を zip に包んで渡し、展開して入れ直した。包んだ zip は Zenodo から外した。最後のプレビューで 2 枚とも一致した。
- 予約した DOI は短報と zip の中に書き入れていない。予約の記録（`RECORD_EXPERIMENT_1_5_RESERVED_DOI_20261212.md`）も zip に入れていない。
- 1-1・1-2 の Version 1.1 は作らない（Judge 裁定、c3efcb0）。両者は Version 1.0 のままとし、直すべき点は 1-5 の §11「1-1・1-2（Version 1.0）の修正項目」（8 項目）に置いた。作業した 1.1 の稿は作業記録として残す。
- 書き戻し：GeoEnclosure main の `examples/README.md` に 1-5 の行を加える（この記録の後の commit）。
- これで第 1 系列（共軌道衛星、1-1〜1-5）はすべて公開した。
