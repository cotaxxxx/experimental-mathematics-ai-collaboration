# Zenodo 投稿票：GeoEnclosure 実験数学 1-2（共軌道衛星 N = 7）

2026-12-12 · Claude（監査）が用意。**投稿するのは Judge。** 公開日は **2026-12-12**（裁定 39a6777）。予約 DOI は短報と zip に書き入れない。

## 入力する項目

| 欄 | 入れる内容 |
|---|---|
| Resource type | Publication / Working paper |
| Title | GeoEnclosure Experiment 1-2: Do the Equilibria of Seven Satellites Run Out at Five? — Two Interval-Arithmetic Diagnoses Agree on 5 Classes, and the Naive Count Did Not Finish |
| Creators | Family name Furuta、Given names Katsushi（所属 DAYBREAK、ORCID 0009-0005-3129-8043） |
| Publication date | 2026-12-12 |
| Version | 1.0 |
| Languages | Japanese、English |
| Licenses | CC BY 4.0、MIT |
| Keywords | GeoEnclosure; global enclosure; interval arithmetic; Krawczyk method; validated numerics; all-solutions search; computer-assisted proof; reproducibility; experimental mathematics; central configurations; coorbital satellites; 1+N body problem; reflection symmetry; open problem |

キーワードは方法論の言葉を先に置いた（裁定 69afb64 の追記 6）。

### Description（英語）

```
An experiment with GeoEnclosure, a method that first narrows the search domain by structure and then encloses the whole domain with interval arithmetic. The aim is not to prove a count but to measure how far GeoEnclosure can verify. The test bed is the count of central configurations of N = 7 equal coorbital satellites (limit of vanishing satellite mass): the collision-free solutions of sum_{j != i} f(alpha_j - alpha_i) = 0 with f(theta) = sin(theta) (1 - 1/(8 |sin(theta/2)|^3)), counted up to rotation, reflection and relabelling. Numerical results (Cors, Llibre & Olle 2004; Salo & Yoder 1988) list 5 classes; within the literature we checked, no complete proof was found.

The naive count did not finish; the GeoEnclosure version did. The two versions of the primary bundle share grid, interval arithmetic, decision rules and the cap. The naive version searches 6 dimensions and stopped at the cap of 524,288 decisions (389 s CPU); the GeoEnclosure version uses reflection symmetry (Huangfu & Meng, arXiv:2610.31036, preprint) to search 3 dimensions and covered the domain in 6,765 decisions (4.15 s), finding 5 classes with 0 undecided boxes in the ledger. The ratio 77 is a lower bound; the ratio at completion was not measured. Over the series (N = 4, 6, 7) the decision ratio grew from about 9.5 to about 74 to more than 77. The only comparison is with a naive version built under the same rules; no comparison with existing interval all-solutions tools was made.

A check bundle by a different maker, relying on neither the symmetry theorem nor the literature gap bound (it uses its maker's own lemma that every gap is at least 2 pi/(3N)), reached the same 5 classes in its angle implementation; its gap implementation stopped at its cap. An independent audit re-read all ledgers, and after an external review pointed out that parts cut away when the check bundle shrinks boxes had not been checked, an added audit confirmed all 2,642,509 such slabs. Whether the classes run out at 5 is posed as an open problem, not a theorem. Evidence grade DIAGNOSTIC_ONLY.

Failures are included: the primary bundle's first entrance stop (the naive chart's contraction bound at the regular heptagon, condition number about 2,360), the check bundle's capped implementation and an identification input error, the audit's 224 leaves unconfirmed at its first depth, and the audit gap found by review. A by-product: the ill-conditioning sits next to the linear-stability threshold of the regular N-gon (N >= 7), kept as an open question.

Contents: the short report (Japanese original and English translation), the primary bundle with its stopped version and research-PC results, the check bundle with all runs (its two ledgers of about 10 GB are kept on the research PC and listed by SHA-256, size and line count), and the rulings, audit records, reviews and the audit's checking scripts.

Use of AI: the primary bundle was made by ChatGPT (OpenAI) under the author's direction; the check bundle by Muse (Meta) without seeing the primary bundle; research-PC runs by a separate ChatGPT conversation; audits and the draft of the note by Claude (Anthropic); an external review by a new ChatGPT conversation given only the draft, and a pre-publication review by ChatGPT that checked the draft against the audit outputs and the check bundle's code. Decisions and responsibility rest with the author.
```

### Related works

| 関係 | 識別子 | Resource type |
|---|---|---|
| Is supplement to | 10.5281/zenodo.24421364（GeoEnclosure 本体） | Publication / Working paper |
| Continues | 10.5281/zenodo.25084628（実験数学 1-1、公開時の題は Experiment 1） | Publication / Working paper |
| References | 10.5281/zenodo.25006930（実例 1） | Publication / Working paper |
| References | 10.5281/zenodo.25021789（実例 2） | Publication / Working paper |
| References | 10.5281/zenodo.25046672（実例 3） | Publication / Working paper |
| References | 10.5281/zenodo.25047991（実例 4） | Publication / Working paper |
| References | 10.5281/zenodo.25049180（実例 5） | Publication / Working paper |
| References | 10.1098/rspa.2009.0115（Albouy & Fu 2009） | Publication / Journal article |
| References | 10.1007/s12346-012-0089-6（Xu 2013） | Publication / Journal article |
| Is supplemented by（URL） | https://github.com/cotaxxxx/GeoEnclosure | Software |

- 実例 5 では arXiv の行が受け付けられなかったので、Huangfu & Meng（arXiv:2610.31036）は入れない。本文と Description に書いてある。
- 「Continues」が選べない場合は「References」にする。

## 上げるファイル

- zip は 64,135,062 バイト、308 項目（282 ファイルと 26 フォルダ）。
  - 内訳：短報 2、正の束 150（止まった v1 を含む）、その結果 31、検算の束 47（研究 PC のすべての実行と監査の原票を含む）、裁定・監査・査読・監査の検査コード 48、README・ライセンス 3、一番上の SHA256SUMS.txt 1。
- 大きさのために除いたもの：検算の束の台帳 2 本（約 10 GB、研究 PC に保持。裁定 39a6777）。SHA-256・バイト数・行数は README と `check-bundle/runs/LEDGERS.json`。
- ファイルごとのハッシュは `PACKAGE_1-2_v1.0_SHA256SUMS.txt`（281 行。各束の中の SHA256SUMS.txt も数えた）。

```
e8295856baa864ee268cc53934a32069c5baa27f35de94ac8dd90f72f9eaf7cd  GeoEnclosure_Experiment_1-2_package_v1.0.zip
84025642e45cc1a163284f7bb09c50cd29d4537a3eda33eb3cf8124440b2dac0  GeoEnclosure_Experiment_1-2_EN.md
258cb266e4d337a08c4a8924a49d76cf6fb86ffa658fd3252f0f6ca3114b2409  GeoEnclosure_Experiment_1-2_JA.md
```

MD5：

```
71d58e4cac7f7966d7f3c560dbcaa700  GeoEnclosure_Experiment_1-2_package_v1.0.zip
f5a249d71cff6a139a2721732eaf9de4  GeoEnclosure_Experiment_1-2_EN.md
f3e5e67d2953660b29d3ba19ec9f26a4  GeoEnclosure_Experiment_1-2_JA.md
```

## 公開の前の確認

- 研究 PC の中の場所 `/home/daybreak/…` と機器の名前（daybreak-works）が 8 ファイルにある。実験数学 1-1 と同じくそのまま入れる。
- IP アドレス、メールアドレス、鍵・パスワード・トークンの類は見つからなかった。
- README に内輪の呼び名と実際の担当の対応表を置いた。
- zip を空のフォルダに展開し、SHA256SUMS.txt の全行が一致することを確かめた。
