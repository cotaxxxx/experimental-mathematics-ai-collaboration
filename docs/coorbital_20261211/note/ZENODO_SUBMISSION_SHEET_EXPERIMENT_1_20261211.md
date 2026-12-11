# Zenodo 投稿票：GeoEnclosure 実験数学 1（共軌道衛星 N = 6）


2026-12-11 · Claude（監査）が用意。**投稿するのは Judge。** 公開日は **2026-12-11**（裁定 9022f86、名前の改め 83fb3a1）。予約 DOI は短報と zip に書き入れない。

## 入力する項目

| 欄 | 入れる内容 |
|---|---|
| Resource type | Publication / Working paper |
| Title | GeoEnclosure Experiment 1: The Equilibria of Six Satellites Ran Out at Three (Conditionally) — Equal-Mass Coorbital Satellites, an Answer Check at N = 4 and an Interval-Arithmetic Diagnosis at N = 6 |
| Creators | Family name Furuta、Given names Katsushi（所属 DAYBREAK、ORCID 0009-0005-3129-8043） |
| Publication date | 2026-12-11 |
| Version | 1.0 |
| Languages | Japanese、English |
| Licenses | CC BY 4.0、MIT |
| Keywords | GeoEnclosure; interval arithmetic; computer-assisted proof; central configurations; coorbital satellites; 1+N body problem; relative equilibria; Krawczyk method; reflection symmetry; reproducibility; experimental mathematics; rigorous numerics; open problem |

### Description（英語）

```
N equal satellites share one circular orbit around a heavy primary. In the limit of vanishing satellite mass, the rigidly rotating arrangements (central configurations) are the collision-free solutions of sum_{j != i} f(alpha_j - alpha_i) = 0 with f(theta) = sin(theta) (1 - 1/(8 |sin(theta/2)|^3)). Counting solutions up to rotation, reflection and relabelling, N = 4 has exactly 3 classes (Albouy & Fu 2009) and N = 5 has 3 (Huangfu & Meng, arXiv:2610.31036, preprint, which also proves reflection symmetry for N = 5-8 but does not classify N = 6-8). For N = 6 the numerical results of Cors, Llibre & Olle (2004) list 3 classes; within the literature we checked, no complete proof was found.

This is the first of the GeoEnclosure Experiments, the series that follows Worked Examples 1-5 and takes problems whose answer we could not find proved. With one model and one way of counting, this note first recounts N = 4 as an answer check, then encloses the whole angle space for N = 6. Two bundles by different makers were used. Every implementation detected the same 3 classes for N = 6 (the regular hexagon, a class with largest gap about 92 degrees, and one with about 199 degrees) with 0 undecided boxes. Whether the classes run out at these 3 is posed as an open problem, not claimed as a theorem. The evidence grade is DIAGNOSTIC_ONLY.

In the primary bundle, the naive and GeoEnclosure versions share grid, interval arithmetic, decision rules and caps; the GeoEnclosure version lowers the search dimension using reflection symmetry. Decisions: N = 4, 2,396 vs 253 (about 9.5 times); N = 6, 139,715 vs 1,890 (about 74 times); both versions finished. The check bundle reaches 3 classes for N = 6 without the external symmetry theorem or gap bound, using its maker's own paper lemma that every gap is at least 2 pi/(3N) (20 degrees for N = 6, well above the 1/40 rad of Huangfu & Meng's Prop. 4.4); within the literature we checked we did not find this general bound, and no priority is claimed.

Failures are included: the first production run of the check bundle's solver discarded the box containing the regular hexagon and reported 2 classes; the disagreement with its reader (3 classes) exposed a program error, which was fixed and re-run. The first entrance check of the check bundle failed on a wrong interval for the zero of f'. A launcher stop on the research PC is also recorded.

Contents: the short report (Japanese original and English translation), both primary bundles (N = 6, N = 4) and their research-PC results, the check bundle with all versions and runs (including the failed ones), and the rulings, audit records, literature surveys, review and the audit's checking scripts.

Use of AI: the primary bundles were made by ChatGPT (OpenAI) under the author's direction; the check bundle by Muse (Meta) without seeing the primary bundles; research-PC runs by a separate ChatGPT conversation; audits and the draft of the note by Claude (Anthropic); the external review by a new ChatGPT conversation given only the draft. Decisions and responsibility rest with the author.
```

### Related works

| 関係 | 識別子 | Resource type |
|---|---|---|
| Is supplement to | 10.5281/zenodo.24421364（GeoEnclosure 本体） | Publication / Working paper |
| References | 10.5281/zenodo.25006930（実例 1） | Publication / Working paper |
| References | 10.5281/zenodo.25021789（実例 2） | Publication / Working paper |
| References | 10.5281/zenodo.25046672（実例 3） | Publication / Working paper |
| References | 10.5281/zenodo.25047991（実例 4） | Publication / Working paper |
| References | 10.5281/zenodo.25049180（実例 5） | Publication / Working paper |
| References | 10.1098/rspa.2009.0115（Albouy & Fu） | Publication / Journal article |
| Is supplemented by（URL） | https://github.com/cotaxxxx/GeoEnclosure | Software |

- 実例 5 では arXiv の行が受け付けられなかったので、Huangfu & Meng（arXiv:2610.31036）は入れない。本文と Description に書いてある。

## 上げるファイル

- zip は 11,587,844 バイト、317 項目（279 ファイルと 38 フォルダ）。
  - ファイルの数は、一番上の SHA256SUMS.txt を除いて 278（各束の中の SHA256SUMS.txt を含む）。
  - 内訳：短報 2、N = 6 の正の束 37、その結果 39、N = 4 の正の束 34、その結果 37、検算の束 71（直す前の版と研究 PC のすべての実行を含む）、裁定・監査・査読・文献調べ 55、README・ライセンス 3。
- 大きさのために除いたものはない。
- ファイルごとのハッシュは `PACKAGE_v1.0_SHA256SUMS.txt`。
- 一つ前の版の一覧は、各束の中の SHA256SUMS.txt を数えていなかった。この版で直した。

```
e5699b0dfc0392e21d106016d9ee73a4fa1faaba1b9751290350e8ab9d5a58d6  GeoEnclosure_Experiment_1_package_v1.0.zip
f4010d10ea319187a6c2031b9d95569fecd9d748c93522a591c2ab3d636e1a16  GeoEnclosure_Experiment_1_EN.md
d30142fb6dd23fae333790a710fa882c8a3ec35e94742d1271e8c2c8e8c17a37  GeoEnclosure_Experiment_1_JA.md
```

MD5：

```
29ce3d2205f0428844ed13b6fd67d222  GeoEnclosure_Experiment_1_package_v1.0.zip
fdf64a41940b74937fe290304ab2e8d4  GeoEnclosure_Experiment_1_EN.md
14b30a31fee9d3d3b361178b82e4b1b2  GeoEnclosure_Experiment_1_JA.md
```

## 公開の前の確認

- 研究 PC の中の場所 `/home/daybreak/…` が 42 ファイルに 93 か所。機器の名前（daybreak-works）が RUN.json と runtime.txt に。実例 3〜5 と同じくそのまま入れる。
- IP アドレス、メールアドレス、鍵・パスワード・トークンの類は見つからなかった。
- README に内輪の呼び名と実際の担当の対応表を置いた。
