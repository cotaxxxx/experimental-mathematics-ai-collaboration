# Zenodo 投稿票：GeoEnclosure software 1.1（ソフトだけの新規登録）

2026-12-25 · Claude（監査）が用意。公開日は 2026-12-25 の予定。**投稿するのは Judge。**

- **裁定（Judge、2026-12-25 昼）：** ボタンで「ソフトだけの新規登録にする」。12-19 の「DOI は別にとらず、1.0 の New version」を置き換える。
- 1.0 の登録（10.5281/zenodo.25378300）には触れない。関連資料でつなぐ。
- 予約した DOI は、文書や zip に書かない。

## 入力する項目

| 欄 | 入れる内容 |
|---|---|
| Resource type | Software |
| Title | 下の枠 |
| Publication date | 2026-12-25（別の日に公開するなら、監査が文書を作り直す） |
| Creators | Family name Furuta、Given names Katsushi、所属 DAYBREAK、ORCID 0009-0005-3129-8043 |
| Description | 下の枠 |
| Licenses | MIT（コード）と CC BY 4.0（文書）の 2 つ |
| Languages | English、Japanese |
| Version | 1.1 |
| Keywords | 下の 13 語 |
| Related works | 下の 3 行 |

### Title

```
GeoEnclosure software 1.1: A Python Package for Interval Enclosure, Sign Reading and Verifiable Ledgers
```

### Description

```
GeoEnclosure software 1.1 (package version 1.1.0) is published here with a guide, a prompt collection for AIs and a specification. It continues GeoEnclosure software 1.0 (package 0.3.2), which was published with the GeoEnclosure 1.0 compendium (doi:10.5281/zenodo.25378300). That record stays as it is.

GeoEnclosure software 1.1 is a Python package with no required dependencies. Over boxes with rational ends it encloses the quantities the user has chosen in intervals, reads their signs, sorts the results into claimed, excluded and undecided, and writes a ledger that others can check without the maker's program. From this version the published number and the package version are the same (1.1 = 1.1.0).

Added since 1.0, each from a record of where makers had stumbled in the experiments:
- roots1d and poly: root windows in one variable, and polynomials with interval coefficients
- ledger formats 0.4 and 0.5: witnesses, rules, scans and covers. A format 0.5 ledger can show, after a full replay and within its declarations, that a declared range holds exactly n simple roots
- matrix: whether every real symmetric matrix within given intervals is positive definite
- expr: observation expressions in ordinary notation
- outward decimal printing and rounding to significant digits
- checking of every leaf in one line: python -m geoenclosure.check OUT
Every call of 1.0 works unchanged, and ledgers written by 1.0 can be read. The checker of 1.0 refuses ledgers written by 1.1.

Tests: the 117 self-tests passed on Python 3.11 and 3.13 with both backends (standard library, and Arb through python-flint 0.9.0) on a research PC, and on Python 3.11, 3.12 and 3.13 in the outside review. Randomised searches for errors found none. The self-test found all 12 deliberate errors chosen by the reviewer. The outside code review judged the published zip fit to publish. Python 3.10 and systems other than Linux were not tested. Every result carries the evidence grade DIAGNOSTIC_ONLY; passing the self-test or the ledger check is not a mathematical proof.

Where to start: read GeoEnclosure_software_1.1_Guide_EN.md. The documents zip holds all three documents in English and Japanese, with the figure.

GeoEnclosure is a way of working built from existing theory: decide what to measure, enclose the values with interval arithmetic, read the signs, sort every region into claimed, excluded or undecided, and record each decision in a ledger. It is not a new theory of interval analysis; what it insists on is a design, including the checking procedure, that is shown and fixed before any computation. It was found in dialogue with AI, in the course of a global study of a volume-preserving family of spheroids.

Checking a copy: the SHA-256 of geoenclosure-1.1.0.zip is 4b1ec6ec4b6f0e17c2cb8d2c98cd269db95dffab13b6ebd73be536fb7db6d82b (553,525 bytes).

Use of AI: decisions and responsibility rest with the author. Software 1.0 by ChatGPT (OpenAI) under the author's direction; the parts added in 1.1, the documents and their English versions by Claude (Anthropic); reviews of the code by Codex (OpenAI), and of the intermediate versions also by Claude Code (Anthropic); reviews of the documents by Gemini (Google) and Codex; tests on the research PC by a separate ChatGPT conversation.
```

### Keywords（13 語、1 語ずつ）

```
GeoEnclosure
interval arithmetic
validated numerics
sign determination
root isolation
positive definiteness
Krawczyk method
research ledger
reproducibility
research software
Python
Arb
AI-assisted research
```

### Related works（3 行）

| 関係 | 識別子 | Scheme | Resource type |
|---|---|---|---|
| Continues（なければ References） | 10.5281/zenodo.25378300 | DOI | Publication / Working paper |
| Is supplemented by | https://github.com/cotaxxxx/GeoEnclosure/tree/7a3a38cf49793baf8c9adacaa6337ada935cc108 | URL | Software |
| Is documented by | https://github.com/cotaxxxx/experimental-mathematics-ai-collaboration/tree/main/docs/ge_software_0_7_0_20261224 | URL | Other |

## ファイル（5 個。1.0 の 3 個は上げない）

| ファイル | 大きさ | SHA-256 | MD5 |
|---|---:|---|---|
| `GeoEnclosure_software_1.1_AI_Prompts_EN.md` | 17,098 B | `1ad8bf9b50fdb9e1d3caeeb50eac693e16ee70bd6d24c6bc8f02d304dae7b536` | `9f84ae40ea3bba449782d47261ae6116` |
| `GeoEnclosure_software_1.1_Guide_EN.md` | 15,763 B | `9b9310c9d6e0fc3c0428239e9dcff7a5bf5d8fdcb67ebf62549e3921066dee09` | `6f1e9e7beb20eb7b2a162b76e16be81d` |
| `GeoEnclosure_software_1.1_Specification_EN.md` | 20,788 B | `cc554610df91835ad8e9384bfab87f5071ee8599c35972b54071258bbe8c12e9` | `586f35c11430e5f88af2af708b1e5b55` |
| `GeoEnclosure_software_1.1_documents.zip` | 129,664 B | `e13ca80f8f19f01edf15e9dfdae16377e755871505e36a38b77e49b0b5dca930` | `bd074657478265445839755cb14e9546` |
| `geoenclosure-1.1.0.zip` | 553,525 B | `4b1ec6ec4b6f0e17c2cb8d2c98cd269db95dffab13b6ebd73be536fb7db6d82b` | `6b666ad6afdd0ff773e9f9e62f641f3e` |

`geoenclosure-1.1.0.zip` は、研究 PC の試験と Codex の査読を受けた候補 2 と同じバイト。文書の zip は `build_documents_1_1.py` で 2 回組み立てて同じバイト。
Default preview は `GeoEnclosure_software_1.1_Guide_EN.md` がよい。

## 通読の記録

- 手引き・プロンプト集（日本語版）：Judge「通読済」2026-12-24 17:37
- 仕様書（日本語版）：Judge「通読済」2026-12-25 07:49。修正なし
