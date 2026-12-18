# Zenodo 投稿票：GeoEnclosure 1.0 総覧（総覧の英語正本・日本語版と GeoEnclosure software 1.0）

2026-12-18 · Claude（監査）が用意した下書き。**投稿するのは Judge（2026-12-19 00:00 JST）。** 総覧の頭書きは 2026-12-19 に確定し、上げる 2 本を `GeoEnclosure_1.0_Compendium_EN.md`・`_JA.md` として同じフォルダに置いた（下書きの CHAT_DRAFT と同じ中身）。 DOI は新しく予約してよいが、総覧と ZIP には書き入れない。総覧の頭書きの「2026-12-25 (planned)」「（予定）」は、公開する日に chat が外して、ファイルのハッシュをこの票に書き入れる。

## 入力する項目

| 欄 | 入れる内容 |
|---|---|
| Resource type | Publication / Working paper |
| Title | GeoEnclosure 1.0 Compendium: Decide What to Measure, Enclose the Values, Read the Signs — A Research Note, Five Worked Examples, Five Series of Experiments, Two Research Papers and a Software Package |
| Creators | Family name Furuta、Given names Katsushi（所属 DAYBREAK、ORCID 0009-0005-3129-8043） |
| Publication date | 公開する日（総覧の頭書きと同じ日） |
| Version | 1.0 |
| Languages | English、Japanese |
| Licenses | CC BY 4.0、MIT |
| Keywords（1 語ずつ、16 語） | GeoEnclosure; interval arithmetic; validated numerics; sign determination; computer-assisted proof; parameter map; independent verification; sealed answer check; reproducibility; research ledger; experimental mathematics; research software; Python; Arb; human–AI collaboration; AI-assisted research |

### Description（英語）

```
GeoEnclosure 1.0: a compendium of the records published between November and December 2026, together with GeoEnclosure software 1.0.

GeoEnclosure is a way of working built from existing theory: decide what to measure, enclose the values with interval arithmetic, read the signs, sort every region into claimed, excluded or undecided, and record each decision in a ledger. It is not a new theory of interval analysis; what it insists on is a design, including the checking procedure, that is shown and fixed before any computation. It was found in dialogue with AI, in the course of a global study of a volume-preserving family of spheroids.

The compendium gathers, with abstracts and DOIs, one research note, five worked examples, thirteen experiments in five series (celestial mechanics, structural mechanics, chemical engineering, molecular shape and quantum problems, the classical skeleton of quantum chaos) and two research papers. It closes with a summary of what was measured, enclosed and read, the losses and failures kept as records, where the tools did not reach, who decided what to measure, and a section of corrections and additions to the published records. No result of the worked examples or experiments is claimed as a mathematical proof (evidence grade DIAGNOSTIC_ONLY); the two research papers are computer-assisted proofs within the scope and assumptions stated in each. The English text is authoritative; a Japanese reading copy accompanies it. Full texts are read from each record's DOI.

GeoEnclosure software 1.0 is version number 0.3.2 of the software package, unchanged: seven components (box, enclose, read, krawczyk, cover, ledger, check), an Arb backend and a standard-library backend, ledger format 0.3, and a 60-test self-test. It has no DOI of its own and is identified by the DOI of this record. It is also on GitHub (cotaxxxx/GeoEnclosure) at the commit tagged software-1.0.

Checking a copy: the SHA-256 of GeoEnclosure_software_1.0_geoenclosure-0.3.2.zip is 055a53360e608d067c0d60872e25d4397ca800e18df5061497fd794571a83596 (275,411 bytes). Comparing a downloaded copy with this value shows whether it has been altered.

Use of AI: decisions and responsibility rest with the author. Software package and primary bundles of the experiments by ChatGPT (OpenAI) under the author's direction; primary bundles of Worked Examples 1–5 by Claude Code (Anthropic); check bundles by a separate maker who did not see the primary bundle (ChatGPT for the worked examples, Muse (Meta) for the experiments); full runs on a research PC by a separate ChatGPT conversation; external software review by Codex (OpenAI); design, audit, comparison and drafts of the notes and of this compendium by Claude (Anthropic); reviews by Muse, Claude Code, Codex, ChatGPT and Gemini (Google) as stated in each record. The "Use of AI" section of each record is authoritative.
```

### Related works（1 行に識別子 1 個、23 行）

関係は、Zenodo の選択肢に **Compiles** があればそれを、なければ **References** を使う（21 本とも同じ関係にそろえる）。種類は研究ノート・実例・実験の 19 本が Publication / Working paper、研究 1-1・1-2 の 2 本が Publication / Preprint（Zenodo の一覧の表示どおり）。

| 関係 | 識別子 | Scheme | Resource type |
|---|---|---|---|
| Compiles | 10.5281/zenodo.24421364（研究ノート） | DOI | Publication / Working paper |
| Compiles | 10.5281/zenodo.25006930（実例 1） | DOI | Publication / Working paper |
| Compiles | 10.5281/zenodo.25021789（実例 2） | DOI | Publication / Working paper |
| Compiles | 10.5281/zenodo.25046672（実例 3） | DOI | Publication / Working paper |
| Compiles | 10.5281/zenodo.25047991（実例 4） | DOI | Publication / Working paper |
| Compiles | 10.5281/zenodo.25049180（実例 5） | DOI | Publication / Working paper |
| Compiles | 10.5281/zenodo.25084628（1-1） | DOI | Publication / Working paper |
| Compiles | 10.5281/zenodo.25110440（1-2） | DOI | Publication / Working paper |
| Compiles | 10.5281/zenodo.25113435（1-3） | DOI | Publication / Working paper |
| Compiles | 10.5281/zenodo.25114965（1-4） | DOI | Publication / Working paper |
| Compiles | 10.5281/zenodo.25119593（1-5） | DOI | Publication / Working paper |
| Compiles | 10.5281/zenodo.25141560（2-1） | DOI | Publication / Working paper |
| Compiles | 10.5281/zenodo.25152915（2-2） | DOI | Publication / Working paper |
| Compiles | 10.5281/zenodo.25185387（3-1） | DOI | Publication / Working paper |
| Compiles | 10.5281/zenodo.25210756（4-1） | DOI | Publication / Working paper |
| Compiles | 10.5281/zenodo.25231482（4-2） | DOI | Publication / Working paper |
| Compiles | 10.5281/zenodo.25281607（4-3） | DOI | Publication / Working paper |
| Compiles | 10.5281/zenodo.25285312（5-1） | DOI | Publication / Working paper |
| Compiles | 10.5281/zenodo.25306626（5-2） | DOI | Publication / Working paper |
| Compiles | 10.5281/zenodo.24495446（研究 1-1） | DOI | Publication / Preprint |
| Compiles | 10.5281/zenodo.24581453（研究 1-2） | DOI | Publication / Preprint |
| Is supplemented by | https://github.com/cotaxxxx/GeoEnclosure/tree/software-1.0 | URL | Software |
| Is documented by | https://github.com/cotaxxxx/experimental-mathematics-ai-collaboration/tree/main/docs/ge_1_0_compendium_20261214 | URL | Other |

- GitHub の行は、タグ `software-1.0` が GitHub にできてから入れる（できる前はリンクが切れる）。タグは commit de07ccd に付ける。

## 上げるファイル（3 個）

| ファイル | 大きさ | SHA-256 | MD5（プレビューで照合） |
|---|---:|---|---|
| `GeoEnclosure_1.0_Compendium_EN.md` | 68,447 B | `a4079f2ee5503a9539c8b4561685a9b172ab5c980f56fb5a82cbb159e6e90bcf` | `ae05cafc2ade2515b3a520b07271a233` |
| `GeoEnclosure_1.0_Compendium_JA.md` | 73,943 B | `4c4b227b3e4261bc6ca577b80c672e3725e6a487da0f2ddc3db2d6f6aa6d682b` | `e423b27ed07ae12a16862a515ac6388f` |
| `GeoEnclosure_software_1.0_geoenclosure-0.3.2.zip` | 275,411 B | `055a53360e608d067c0d60872e25d4397ca800e18df5061497fd794571a83596` | `3d9a3d1b03233e9355ce6a89ccf5b3df` |

- ZIP は 12/15 に chat が作ったもので、研究 PC の作り直しとバイトが一致した。ChatGPT（6.3 Astra pro）の読み直しでハッシュ・CRC・自己試験 60/60（stdlib）を確認済み。
