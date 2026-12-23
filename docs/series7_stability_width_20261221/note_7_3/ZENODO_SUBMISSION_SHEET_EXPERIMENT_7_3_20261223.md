# Zenodo 投稿票：GeoEnclosure 実験数学 7-3（M 理論の de Sitter 模型の、正のエネルギーの谷の地図）

2026-12-23 · Claude（監査）が用意。査読（Gemini・Claude Code・Codex）と Judge の通読を反映した版。

**投稿するのは Judge。** 予約した DOI は、短報と zip に書き入れない。

## 入力する項目

| 欄 | 入れる内容 |
|---|---|
| Resource type | Publication / Working paper |
| Title | GeoEnclosure Experimental Mathematics 7-3: Counting the Pairs of Flux Values (n₁, g_eff) with a Positive-Energy Valley in an M-Theory de Sitter Model — 4,048 Pairs |
| Creators | Family name Furuta、Given names Katsushi（所属 DAYBREAK、ORCID 0009-0005-3129-8043） |
| Publication date | 2026-12-24（別の日に公開するなら、監査が作り直す） |
| Version | 1.0 |
| Languages | English |
| Licenses | CC BY 4.0、MIT |

### Keywords（1 語ずつ、16 語）

```
GeoEnclosure
M-theory
de Sitter vacua
flux compactification
flux vacua
string landscape
Casimir energy
moduli stabilization
cosmological constant
interval arithmetic
Krawczyk test
validated numerics
parameter map
independent verification
experimental mathematics
AI-assisted research
```

### Description（英語）

```
The third report of the seventh series of GeoEnclosure Experiments. It examines the reference potential of G. B. De Luca, E. Silverstein and G. Torroba, "A Frontier de Sitter model in M theory" (arXiv:2612.30255). The model, the mechanism, the positive-energy valley (local minimum) at the reference flux, and the existence of positive valleys at neighbouring values of the flux g are the work of those authors. They were not involved in this note.

Question: if two flux values (n₁, g_eff) are varied over a fixed range of 4,048 lattice points, at how many of them, and where, is there a valley that can be followed from theirs, and is its energy positive or negative?

Method: the authors' formula was used as it is, a problem in 11 variables (10 after one is eliminated by symmetry). Two separately built bundles: primary (Codex, with GeoEnclosure component 0.6.0) and checker (Muse, own interval arithmetic, without seeing the component). A valley is reported only with a Krawczyk test (exactly one stationary point in a box), a positive definite Hessian on the whole box, and an interval for the energy that does not contain 0.

Results: the primary bundle showed a positive-energy valley for 967 points, the checker bundle for 887 of them, leaving the other 80 undecided. Both showed a negative-energy valley for 1,925 points and found no valley for 1,156 (not a proof that there is none). There was no contradiction between the two. In every one of the 22 columns the positive valleys form one unbroken band of 43 to 45 points. The flux at which the energy crosses 0 was enclosed in all 22 columns, and the slope of that curve is explained by a one-line formula derived from the potential, dg₀/d(n₁²) ≈ −(Y F/(V_ℓ W))²/(2g₀). The values printed in arXiv:2612.30255 are reproduced to every digit given.

Limits: only the reference potential was examined. The corrections that the authors estimate for the reference flux were not examined at the other points. 967 is not a number of vacua of M theory. The evidence grade of the computational records is DIAGNOSTIC_ONLY. A map of the same kind was drawn for a simpler model by Brown, Dahlen and Masoumi (2014). The author is not a specialist in this field and the literature search was not exhaustive; no claim of priority is made.

Contents: the note (English, with a Japanese reference translation), Figure 1 with its scripts, component 0.6.0, the two bundles, production tables and logs, the full production ledger of the primary bundle, the sealed answers, the comparison script and its output, the audit's own reading of the ledger, a floating-point recomputation by a reviewer, the reviews with the audit's answers, and the design, specification, seal record, requests and audits.

Use of AI: GeoEnclosure software 1.0 by ChatGPT (OpenAI) under the author's direction; the parts added in components 0.4.0–0.6.0 by Claude (Anthropic); primary bundle by Codex (OpenAI); checker bundle by Muse (Meta); research-PC runs by a separate ChatGPT conversation; design, audit, sealed answers, comparisons, drafts and figures by Claude (Anthropic); recomputation and second draft by Claude Code (Anthropic, a separate conversation); literature search by Perplexity and Claude; reviews by Gemini (Google), Claude Code (Anthropic) and Codex (OpenAI). Decisions and responsibility rest with the author.
```

### Related works（1 行に識別子 1 個、10 行）

| 関係 | 識別子 | Scheme | Resource type |
|---|---|---|---|
| References | arXiv:2612.30255（文献 [1]。もとの論文） | arXiv | Publication / Preprint |
| References | https://github.com/gbdl/ds-frontier（[1] のコード） | URL | Software |
| References | 10.5281/zenodo.25378300（GeoEnclosure 1.0） | DOI | Software |
| References | 10.5281/zenodo.25523451（実験数学 7-1） | DOI | Publication / Working paper |
| References | 10.5281/zenodo.25559898（実験数学 7-2。前の回） | DOI | Publication / Working paper |
| References | 10.1088/1126-6708/2000/06/006（文献 [2]） | DOI | Publication / Journal article |
| References | 10.1088/1126-6708/2003/05/046（文献 [3]） | DOI | Publication / Journal article |
| References | 10.1088/1126-6708/2004/01/060（文献 [4]） | DOI | Publication / Journal article |
| References | 10.1103/PhysRevD.90.045016（文献 [5]） | DOI | Publication / Journal article |
| Is documented by | https://github.com/cotaxxxx/experimental-mathematics-ai-collaboration/tree/main/docs/series7_stability_width_20261221 | URL | Other |

## 上げるファイル（3 個）

台本 `build_package_7_3.py` で 2 回組み立て、同じバイトになった。展開した一式の中だけで、照合の出力・観察の出力・図（英語）がバイト単位で一致し、台帳の読み取りの誤りは 0。束のコードと部品は、監査の環境では流していない。

| ファイル | 大きさ | SHA-256 | MD5（プレビューで照合） |
|---|---:|---|---|
| `GeoEnclosure_Experiment_7-3_EN.md` | 27,731 B | `b5a5232600cdccf00be0da59b9066830b8e177a7b51986a241d9853bbffc5b35` | `0f8eba21db3d41c967cca456c6b6dbe9` |
| `GeoEnclosure_Experiment_7-3_package_v1.0.zip` | 79,401,069 B | `49f6acae13b12b592b8a3b066e95e3442668e6370733d0100101e47b1d87b512` | `235f4e83d136cdfd674230b000ce5fd8` |
| `GeoEnclosure_Experiment_7-3_figures.zip` | 277,208 B | `a7c4131890a7eeb9f839f27685aa905b1dc953338810bece5655caad6765de03` | `a160f9985cb7195dacd06a01e60dfd70` |

## 公開の手順（Judge）

1. 新しい登録に 3 ファイルを上げ、プレビューで MD5 を照らす。
2. 表どおりに欄を埋める。Description は枠の中をそのまま貼る。
3. Publish（取り消せない）。公開後、DOI を監査に知らせる。
