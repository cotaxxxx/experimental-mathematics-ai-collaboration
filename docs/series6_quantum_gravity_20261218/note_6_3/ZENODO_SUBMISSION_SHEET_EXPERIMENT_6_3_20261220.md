# Zenodo 投稿票：GeoEnclosure 実験数学 6-3（正則ブラックホールの地平線・光の輪・円軌道を区画ごとに数える）

2026-12-20 · Claude（監査）が用意（ChatGPT 6.2 の日英一致の確かめを反映した版）。**投稿するのは Judge。** DOI は新しく予約してよいが、短報と zip には書き入れない。

## 入力する項目

| 欄 | 入れる内容 |
|---|---|
| Resource type | Publication / Working paper |
| Title | GeoEnclosure Experimental Mathematics 6-3: Counting Horizons, Light Rings and Circular Orbits of Regular Black Holes (Charged Hayward and Bardeen) Cell by Cell with the Same Six Numbers as 6-1 — Two Independent Bundles Agree in Every Cell Both Counted, and Neither Counted a Value Different from the Sealed Answer |
| Creators | Family name Furuta、Given names Katsushi（所属 DAYBREAK、ORCID 0009-0005-3129-8043） |
| Publication date | 公開する日（短報の頭書きは 2026-12-20。別の日に公開するなら、chat が短報と zip を作り直す） |
| Version | 1.0 |
| Languages | English |
| Licenses | CC BY 4.0、MIT |
| Keywords（1 語ずつ、16 語） | GeoEnclosure; interval arithmetic; validated numerics; regular black holes; Hayward metric; Bardeen black hole; Reissner–Nordström; quantum gravity; light rings; circular orbits; innermost stable circular orbit; parameter map; independent verification; reproducibility; experimental mathematics; AI-assisted research |

### Description（英語）

```
The third report of the sixth series of GeoEnclosure Experiments (candidate theories of quantum gravity), continuing 6-1. GeoEnclosure is a way of working built from existing theory: decide what to measure, enclose the values with interval arithmetic, read the signs, sort every region into claimed, excluded or undecided, and record each decision in a ledger. This note keeps the measure of 6-1 — six numbers: horizons h, unstable and stable light rings p_u and p_s, static points a, and points where stable circular orbits begin (m₊) or end (m₋) outward — and changes the model. The series is an experiment in a method for drawing maps of conditions; findings are by-products. No count is claimed as proved. Evidence grade DIAGNOSTIC_ONLY.

Models: the charged Hayward metric f = 1 − (2x − q²)x²/(x⁴ + (2x + q²)ℓ²) (Frolov 2016) over (ℓ, q) ∈ [0, 5/4]² in 64 × 64 closed cells; Reissner–Nordström on the same plane as a check model; and the Hayward line (q = 0) and the Bardeen line f = 1 − 2x²/(x² + g²)^{3/2}, each in 64 intervals. The answers for the check model and the two lines were built from exact discriminants and resultants (with 80-digit decisions with explicit margins) and sealed by SHA-256 before any result. Null geodesics of the background metric are counted, not those of an effective metric.

Two bundles: a primary bundle built with GeoEnclosure component 0.4.0 (not published on Zenodo; included in the package) through its public API only, by Claude Code; and a checking bundle written by Muse without seeing the component or the primary bundle, with its own outward-rounded binary64 intervals. Both checked the light-ring identity p_u − p_s = h/2 in every counted cell; it never failed. Each production run was done once on a research PC.

Results: the two bundles agree in all six numbers in every cell both counted (main 3,532, check 3,712, Hayward line 60, Bardeen line 56; conflicts 0). Neither bundle counted a value different from the sealed answer, nor counted where the answer is undecided. The critical values agree with the literature (RN q = 1, √(9/8), √5/2; Hayward ℓ ≈ 0.7698, 0.9509, 1.2279; Bardeen g ≈ 0.7698, 0.8587, 0.9563). There is no sealed answer for the main model; its only evidence is the agreement of the two bundles, and the design, audit, the parts added in 0.4.0 and the primary bundle all involve the same AI model family. In the counted cells every model shows the same four bands in the same order as in 6-1; in the charged Hayward model the three horizonless bands each have one more a and one more m₋, which a floating-point reference reading places just outside the centre (x ≈ 0.309q² and 0.2415q² as q → 0). Each bundle counted 88.4 % of the main plane; the primary bundle counted the light-ring band (295 cells), which the primary bundle of 6-1 could not. Deviations, including a primary bundle that looked at cells before registering and an audit slip, are recorded in the note.

Contents: the note (English, with a Japanese reference translation), Figures 1 and 2 with their scripts, the primary bundle and component 0.4.0, the checking bundle, the production cell tables, ledgers, CLAIMS and run records, the sealed answers as sealed and opened with the script that made them and a floating-point cross-check, the comparison script and its outputs, and the design, rulings, requests, audits, research-PC records, reviews, review log, component fix log and the review records of component 0.4.0.

Use of AI: GeoEnclosure software 1.0 by ChatGPT (OpenAI) under the author's direction; the parts added in component 0.4.0 by Claude (Anthropic), reviewed twice by Claude Code (Anthropic); primary bundle by Claude Code (Anthropic), given only the component and its documents, the design and the request; checking bundle by Muse (Meta); research-PC runs by a separate ChatGPT conversation; design of the experiment, audit, sealed answers, comparison and drafts by Claude (Anthropic); reviews of the note by ChatGPT (OpenAI, 6.2; review 1 and the English–Japanese check) and Gemini (Google; review 2, written after seeing review 1's points). Decisions and responsibility rest with the author.
```

### Related works（1 行に識別子 1 個、9 行）

| 関係 | 識別子 | Scheme | Resource type |
|---|---|---|---|
| References | 10.5281/zenodo.25378300（GeoEnclosure 1.0。正の束が使った 0.4.0 の元の版） | DOI | Software |
| References | 10.5281/zenodo.25415507（実験数学 6-1） | DOI | Publication / Working paper |
| References | 10.5281/zenodo.25416800（実験数学 6-2） | DOI | Publication / Working paper |
| References | 10.1103/PhysRevD.94.104056（Frolov 2016、文献 [1]） | DOI | Publication / Journal article |
| References | 10.1103/PhysRevD.83.024021（Pugliese ら 2011、文献 [7]） | DOI | Publication / Journal article |
| References | 10.1093/ptep/ptx037（Chiba–Kimura 2017、文献 [8]） | DOI | Publication / Journal article |
| References | 10.1142/S0218271815500200（Stuchlík–Schee 2015、文献 [9]） | DOI | Publication / Journal article |
| References | 10.1103/PhysRevD.110.044064（Murk–Soranidis 2024、文献 [10]） | DOI | Publication / Journal article |
| Is documented by | https://github.com/cotaxxxx/experimental-mathematics-ai-collaboration/tree/main/docs/series6_quantum_gravity_20261218 | URL | Other |

- 正の束が使った部品 0.4.0 は Zenodo に版がないので、「Is supplement to」は付けない。0.4.0 の zip は一式に入っている。
- ほかの文献（Hayward、Bardeen、Ayón-Beato–García、Cunha ら）は短報の文献だけに置く。
- GeoEnclosure 1.0 の Resource type は、1.0 の登録の種別に合わせる（Software でなければ直す）。

## 上げるファイル（3 個）

組み立ては監査の台本 `build_package_6_3.py`（一式の中にも `audit/` にある）で 2 回して、同じバイト。新しいフォルダに展開して全ファイルのハッシュ（75 件）が合った。一式の中身だけで、比べる台本の出力 6 本、数の集計、図 1 と図 2 を作り直し、どれもバイト単位で一致した。束のコードは監査の環境では流していない。

| ファイル | 大きさ | SHA-256 | MD5（プレビューで照合） |
|---|---:|---|---|
| `GeoEnclosure_Experiment_6-3_EN.md` | 38,360 B | `bfbcd7de910dcab8821306afd2cf4703bc4a92d62321774a863f8ced9b3a6f20` | `2a63e7fd7631cd9c82e5bc75f3350b1f` |
| `GeoEnclosure_Experiment_6-3_package_v1.0.zip` | 4,544,344 B | `e0ba8ee9a05f8c17d8d6e4e5639a3fa3967207cbfbe1b5cf3957c9dd65c39839` | `4aa73d964f47ba68da86b5abe6c67316` |
| `GeoEnclosure_Experiment_6-3_figures.zip` | 344,966 B | `19446721acd46307cc7e8ca515c0deee06213296a1163a5e0b42c873dbc87fba` | `7a1000a4681333f5fc465f2ac65225d0` |

- 短報は一式の zip の `note/` のものと同じバイト（図へのリンクは `../figure/`）。下書きとの違いは、頭書きの「Version 1.0」と図へのリンクだけ。
- 一式の zip の中身の一覧（76 ファイル）は `PACKAGE_6-3_v1.0_SHA256SUMS.txt`（75 行。zip の中はこの一覧自身 `SHA256SUMS.txt` を足して 76 ファイル）。
- 束の zip 2 個と部品 0.4.0 の zip は、受け取ったバイトのまま入れた（ハッシュは監査の記録と一致）。正の束の本番の CLAIMS 4 本は、受け取ったときに監査がハッシュを取った（main 5e815a82…、check 72a6b200…、hayward 0720a11d…、bardeen e1b26e68…）。

## 公開の手順（Judge）

1. New upload で上の 3 ファイルを上げ、プレビューで MD5 を照らす。
2. 上の表どおりに欄を埋める。Description は枠の中をそのまま貼る。
3. Publish（取り消せない）。
4. 公開後、DOI を chat に知らせる。chat が `RECORD_EXPERIMENT_6_3_PUBLISHED.md` を書き、研究 PC に API・再ダウンロード・DOI の解決の確かめを頼む。
