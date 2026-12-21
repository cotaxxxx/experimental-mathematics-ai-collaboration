# Zenodo 投稿票：GeoEnclosure 実験数学 6-6（光の輪の振動・減衰・その比の符号）

2026-12-21 · Claude（監査）が用意。次を反映した版である。
- 査読 1（ChatGPT）、査読 2（Claude Code）、その照合（Claude Code・Muse・Gemini）
- 先行研究の調査
- 日英の照合 2 回（Codex・Claude Code）

**投稿するのは Judge。** 予約した DOI は、短報と zip に書き入れない。組み立ての台本が、予約した番号が入っていないことを、番号そのものを書かずにハッシュで確かめる（一致 0 件）。

## 入力する項目

| 欄 | 入れる内容 |
|---|---|
| Resource type | Publication / Working paper |
| Title | GeoEnclosure Experimental Mathematics 6-6: In the Quantum-Corrected Model, Damping at the Outer Unstable Light Ring Is Slower than Schwarzschild over the Whole Parameter Domain — Signs of Oscillation, Damping and Their Ratio Examined on 4,096 Cells per Model, Then Proved after Unsealing |
| Creators | Family name Furuta、Given names Katsushi（所属 DAYBREAK、ORCID 0009-0005-3129-8043） |
| Publication date | 2026-12-21（別の日に公開するなら、監査が短報と zip を作り直す） |
| Version | 1.0 |
| Languages | English |
| Licenses | CC BY 4.0、MIT |
| Keywords（1 語ずつ、16 語） | GeoEnclosure; interval arithmetic; validated numerics; quasinormal modes; eikonal limit; light rings; Lyapunov exponent; regular black holes; Bonanno–Reuter metric; asymptotic safety; quantum gravity; Reissner–Nordström; parameter map; independent verification; experimental mathematics; AI-assisted research |

### Description（英語）

```
The sixth report of the sixth series of GeoEnclosure Experiments (candidate theories of quantum gravity). GeoEnclosure is a way of working built from existing theory: decide what to measure, enclose the values with interval arithmetic, read the signs, sort every region into claimed, excluded or undecided, and record each decision in a ledger. The evidence grade of the computational records is DIAGNOSTIC_ONLY; a proposition proved after unsealing is reported separately.

Question: in the eikonal limit, quasinormal ringing is governed by the light ring: ω ≃ (ℓ + 1/2)Ω_c − i(n + 1/2)λ. In the quantum-corrected model of 6-1, f = 1 − 2x²/(x³ + w(x + γ)), do the angular velocity Ω_c, the Lyapunov exponent λ and their ratio Q = Ω_c/(2λ) become larger or smaller than for Schwarzschild?

Method: the plane (w, γ) ∈ [0, 8/5] × [0, 8] was divided into 64 × 64 closed cells, and in each cell the tuple (number of horizons, presence of an outer unstable light ring, number of stable light rings, signs of Ω_c − Ω_S, λ − λ_S, Q − 1/2) was counted, only when it holds throughout the closed cell with simple roots and nonzero signs. Reissner–Nordström was the check model; its cell-by-cell answer was sealed by SHA-256 before any result. Three separately built bundles: primary (Codex, with GeoEnclosure component 0.6.0 and ledger format 0.5 with root-count covers), checker (Muse, own interval arithmetic), and a third bundle (Gemini, component 0.6.0) received after unsealing and built without seeing the results.

Results: each pair of bundles agreed on every cell both counted (main model: primary 3,345, checker 3,649, third 3,620 cells; 0 disagreements). Against the 3,712 cells decided by the sealed RN answer, all three made 0 errors. In the main model, all 672 counted cells with an outer unstable light ring had faster oscillation, slower damping and Q > 1/2; in RN the damping rate crosses the Schwarzschild value at w* ≈ 0.8144.

After unsealing, review produced a proof: for w > 0, γ ≥ 0, if the outer unstable light ring in the static region is a simple root, then Ω_c > Ω_S, λ < λ_S and Q > 1/2 (the damping part by the arithmetic–geometric mean inequality on five positive numbers). With a two-corner test for root counts, this fixes the correct answer for each main-model cell (3,828 decided); every tuple reported by any bundle agrees with it. Expanding for small w reproduces the first-order coefficients of the eikonal expansion of Konoplya et al. (2022). These are statements about light-ring quantities, not about the error of the eikonal approximation. The author is not a specialist in this field and the literature search was not exhaustive; no claim of priority is made.

Contents: the note (English, with a Japanese reference translation), Figure 1 with its script, component 0.6.0, the three bundles, all production tables, ledgers, CLAIMS and logs, the sealed answer and its script, comparison scripts and outputs, review 1 and the survey of earlier work with the audit's own checks, and the design, rulings, seal, requests, audits, research-PC records, reviews, Japanese/English checks, memo, component fix log and records of component 0.6.0.

Use of AI: GeoEnclosure software 1.0 by ChatGPT (OpenAI) under the author's direction; the parts added in components 0.4.0–0.6.0 by Claude (Anthropic); primary bundle by Codex (OpenAI, ChatGPT 6.2); checker bundle by Muse (Meta); third bundle by Gemini (Google); research-PC runs by a separate ChatGPT conversation; design, audit, sealed answer, comparisons, drafts and figures by Claude (Anthropic); review 1, the proposition and the survey of earlier work by ChatGPT (OpenAI); review 2 and checks by Claude Code (Anthropic); checks of the proof by Muse and Gemini; Japanese/English checks by Codex and Claude Code. Decisions and responsibility rest with the author.
```

### Related works（1 行に識別子 1 個、9 行）

| 関係 | 識別子 | Scheme | Resource type |
|---|---|---|---|
| References | 10.5281/zenodo.25378300（GeoEnclosure 1.0。部品 0.6.0 の元の版） | DOI | Software |
| References | 10.5281/zenodo.25415507（実験数学 6-1。同じ模型） | DOI | Publication / Working paper |
| References | 10.5281/zenodo.25446954（実験数学 6-5。前の回） | DOI | Publication / Working paper |
| References | 10.1103/PhysRevD.79.064016（Cardoso ら 2009、文献 [1]） | DOI | Publication / Journal article |
| References | 10.1103/PhysRevD.62.043008（Bonanno–Reuter 2000、文献 [4]） | DOI | Publication / Journal article |
| References | 10.1088/1475-7516/2022/10/091（Konoplya ら 2022、文献 [5]） | DOI | Publication / Journal article |
| References | 10.1103/PhysRevLett.104.251103（Stefanov ら 2010、文献 [12]） | DOI | Publication / Journal article |
| References | 10.1103/sgt6-kwfl（Batic ら 2026、文献 [8]） | DOI | Publication / Journal article |
| Is documented by | https://github.com/cotaxxxx/experimental-mathematics-ai-collaboration/tree/main/docs/series6_quantum_gravity_20261218 | URL | Other |

部品 0.6.0 は Zenodo に版がないので、「Is supplement to」は付けない。0.6.0 の zip は一式に入っている。

## 上げるファイル（3 個）

組み立ては監査の台本 `build_package_6_6.py`（一式の中にも `audit/` にある）で 2 回行い、同じバイトになった。確かめたことは次のとおり。
- 新しいフォルダに展開し、全ファイルのハッシュ（96 件）が合った。
- 一式の中身だけで次を作り直し、どれもバイト単位で一致した。
  - 比べる台本の出力 2 本（相対パス版と第三の束の照合）
  - 図 1（日英 2 枚）
- 監査の §10 の数え直しも、一式の中だけで同じ数（3,828／268、誤り 0）を出した。
- 束のコードと部品は、監査の環境では流していない。

| ファイル | 大きさ | SHA-256 | MD5（プレビューで照合） |
|---|---:|---|---|
| `GeoEnclosure_Experiment_6-6_EN.md` | 36,019 B | `22efee04efeb2888d1fe179b3bbe43334aa5f82e295a95043941707299895f6f` | `61ecb3deb117cc3b9f698ac779d84cae` |
| `GeoEnclosure_Experiment_6-6_package_v1.0.zip` | 5,579,245 B | `24cb1dd55a203b38d4e8e87312d3872f60c85ba2ddd2add415b6d6a5f20ca9d7` | `27e47d361a5d88f37e479ed68b36cdeb` |
| `GeoEnclosure_Experiment_6-6_figures.zip` | 244,500 B | `5bb6a236e35ed1328b2bbdc8a8fef767c8a41440faeb1c738c5fa4d32e03c759` | `28eff0f838c9fa4f5d5135e0f38cce31` |

- **短報：** 一式の zip の `note/` のものと同じバイト。下書きとの違いは、頭書きの「Version 1.0」と、図へのリンク（`../figure/`）だけ。
- **中身の一覧：** `PACKAGE_6-6_v1.0_SHA256SUMS.txt`（96 行）。
- **束と部品：** 束の zip 3 個と部品 0.6.0 の zip は、受け取ったバイトのまま入れた。
  - 正の束 `0a2147ef…`
  - 検算の束 `d0e3d73c…`
  - 第三の束 `b9daba1c…`
  - 部品 `b6ec8fe1…`
- **本番の出力：** 封の記録・研究 PC の報告のハッシュと一致した。
- **入れなかったもの：** 査読 1 が添えた確かめの台本は、監査が流していないので一式に入れていない（README に書いた）。

## 公開の手順（Judge）

1. 開いている新しい登録に上の 3 ファイルを上げ、プレビューで MD5 を照らす。
2. 上の表どおりに欄を埋める。Description は枠の中をそのまま貼る。
3. Publish（取り消せない）。
4. 公開後、DOI を監査に知らせる。監査が `RECORD_EXPERIMENT_6_6_PUBLISHED.md` を書き、研究 PC に API・再ダウンロード・DOI の解決の確かめを頼む。
