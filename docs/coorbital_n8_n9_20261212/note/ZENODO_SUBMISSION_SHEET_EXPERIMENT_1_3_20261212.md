# Zenodo 投稿票：GeoEnclosure 実験数学 1-3（共軌道衛星 N = 8）

2026-12-12 · Claude（監査）が用意。**投稿するのは Judge。** 予約 DOI は短報と zip に書き入れない。

## 入力する項目

| 欄 | 入れる内容 |
|---|---|
| Resource type | Publication / Working paper |
| Title | GeoEnclosure Experiment 1-3: How Many Equilibria of Eight Satellites Are Found Without Being Given Candidates? — Three Interval-Arithmetic Searches Reach 3 Classes Without Candidates, and the Naive Count Could Not Certify the Regular Octagon |
| Creators | Family name Furuta、Given names Katsushi（所属 DAYBREAK、ORCID 0009-0005-3129-8043） |
| Publication date | 公開する日 |
| Version | 1.0 |
| Languages | Japanese、English |
| Licenses | CC BY 4.0、MIT |
| Keywords（1 語ずつ） | GeoEnclosure; global enclosure; interval arithmetic; Krawczyk method; validated numerics; all-solutions search; candidate-free search; computer-assisted proof; reproducibility; experimental mathematics; central configurations; coorbital satellites; 1+N body problem; reflection symmetry; open problem |

### Description（英語）

```
An experiment with GeoEnclosure, a tool built from existing theory: decide what to measure (here, only configurations on a mirror axis), enclose the whole domain with interval arithmetic, and read the signs, recording every decision in a ledger. The aim is not to prove a count but to measure how far GeoEnclosure can verify. The test bed is the count of central configurations of N = 8 equal coorbital satellites (limit of vanishing satellite mass), counted up to rotation, reflection and relabelling. Within the literature we checked, no complete proof of the N = 8 classification was found.

From this note on, no bundle is given candidate roots or the expected number of classes; roots are found inside each bundle by Newton's method from boxes that cannot yet be decided, and only Krawczyk certificates count. The GeoEnclosure version of the primary bundle (charts V and E on the mirror axis, relying on the reflection-symmetry theorem and gap bound of Huangfu & Meng, arXiv:2610.31036, preprint) covered the domain in 12,750 decisions (39 s CPU) and certified 3 classes: the regular octagon and two classes with largest gaps of about 92.30 and 157.01 degrees. The naive version (7 dimensions) stopped at the cap of 524,288 decisions (3,352 s CPU) having certified only the two non-regular classes, not the regular octagon. The decision ratio, above 41, mixes the effects of the setup (lower dimension and a different fraction of the starting box satisfying the ordering); they were not separated, and no comparison with existing interval all-solutions tools was made.

A check bundle by a different maker, assuming no reflection symmetry and using its own lemma that every gap is at least 2 pi/(3N), reached the same 3 classes with 0 undecided boxes in both its gap implementation (11,141,435 decisions) and its angle implementation (2,756,061). An independent audit re-read all ledgers, re-excluded every excluded leaf, checked every slab cut away by contraction (2,423,028 slabs, 0 unconfirmed) and re-certified all certified boxes; one leaf next to the regular octagon was closed by an additional uniqueness check. Whether the classes run out at 3 is posed as an open problem. Evidence grade DIAGNOSTIC_ONLY.

Failures and deviations are included: a failed first artificial trial, an environment installed before approval, a preregistered depth cap (320) differing from the code (256), and the check-bundle maker seeing the N = 8 count after production (with a time table and the maker's disclosure).

Contents: the short report (Japanese original and English translation), the primary bundle and its research-PC results, the check bundle with all runs and audit outputs (its two ledgers of about 394 MB are kept on the research PC and listed by SHA-256, size and line count), and the rulings, audit records, reviews and the audit's checking scripts.

Use of AI: the primary bundle was made by ChatGPT (OpenAI, version 6.3) under the author's direction; the check bundle by Muse (Meta) without seeing the primary bundle; research-PC runs by a separate ChatGPT conversation; audits and the draft of the note by Claude (Anthropic); pre-publication reviews by ChatGPT and Gemini (Google). Decisions and responsibility rest with the author.
```

### Related works

| 関係 | 識別子 | Resource type |
|---|---|---|
| Is supplement to | 10.5281/zenodo.24421364（GeoEnclosure 本体） | Publication / Working paper |
| Continues | 10.5281/zenodo.25110440（実験数学 1-2） | Publication / Working paper |
| References | 10.5281/zenodo.25084628（実験数学 1-1） | Publication / Working paper |
| References | 10.5281/zenodo.25006930（実例 1） | Publication / Working paper |
| References | 10.5281/zenodo.25021789（実例 2） | Publication / Working paper |
| References | 10.5281/zenodo.25046672（実例 3） | Publication / Working paper |
| References | 10.5281/zenodo.25047991（実例 4） | Publication / Working paper |
| References | 10.5281/zenodo.25049180（実例 5） | Publication / Working paper |
| Is supplemented by（URL） | https://github.com/cotaxxxx/GeoEnclosure | Software |

- Journal article の行はない（1-1・1-2 で種別が Working paper になった所）。プレビューでは、すべて Working paper と Software であることを確かめる。

## 上げるファイル

- zip は 5,060,662 バイト、220 項目（195 ファイルと 25 フォルダ）。内訳：短報 2、正の束 53、その結果 40、検算の束 52、裁定・監査・査読・監査の検査コード 44、README・ライセンス 3、一番上の SHA256SUMS.txt 1。
- 大きさのために除いたもの：検算の束の台帳 2 本（約 394 MB）。SHA-256・バイト数・行数は README と `check-bundle/runs/LEDGERS.json`。
- ファイルごとのハッシュは `PACKAGE_1-3_v1.0_SHA256SUMS.txt`（194 行）。

```
4990dadec37b0932cdb937b019c7b69270cf2a1c2cfc35624ebffd6363aa3cfd  GeoEnclosure_Experiment_1-3_package_v1.0.zip
fedc03f1d899d64e453827b66a348a1637824a91431720acbf3c6eca4a134f74  GeoEnclosure_Experiment_1-3_EN.md
383a269374e0914fb1766bf3df0e1ffb402b58634fe5d0809eb40732fde7e7b7  GeoEnclosure_Experiment_1-3_JA.md
```

MD5：

```
7430d5bfa9ba161f65c2cce176a03f3e  GeoEnclosure_Experiment_1-3_package_v1.0.zip
ebb6ce9b07a6c0e4b65822b3a18882b7  GeoEnclosure_Experiment_1-3_EN.md
cfecb36b9366a30233f34e277fda46d1  GeoEnclosure_Experiment_1-3_JA.md
```

## 公開の前の確認

- 研究 PC の中の場所と機器の名前が 4 ファイルにある。これまでと同じくそのまま入れる。
- メールアドレス、鍵・パスワード・トークンの類は見つからなかった。
- zip を空のフォルダに展開し、SHA256SUMS.txt の全行が一致することを確かめた。
- 短報の日付は 2026-12-12。公開が翌日以降になるなら、日付を直して作り直す。
