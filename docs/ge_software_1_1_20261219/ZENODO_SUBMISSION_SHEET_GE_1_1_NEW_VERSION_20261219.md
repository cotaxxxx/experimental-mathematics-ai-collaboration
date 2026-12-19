# Zenodo 投稿票：GeoEnclosure 1.1（GeoEnclosure 1.0 の登録の New version。software 1.1 = 部品 0.4.0 を足す）

2026-12-19 · Claude（監査）が用意。**投稿するのは Judge。** 取り消せないので、プレビューで全部の欄を確かめてから公開する。

- **裁定（Judge、2026-12-19 19:2x JST）：** 「DOIは別にとらない」の後、ボタンで「1.0 の New version」（chat の推奨どおり）。これで、同じ日の「ソフトだけの新しい登録」と、その投稿票 `ZENODO_SUBMISSION_SHEET_GE_SOFTWARE_1_1_20261219.md` は使わない。
- **DOI：** 予約しない（「Reserve DOI」は押さない）。Zenodo は公開するときに、この版の DOI を自動で付ける。全版共通の DOI（10.5281/zenodo.25378299）は 1.0 と同じ。
- **1.0 の版は変えない：** 6-1・6-2 は版ごとの DOI 10.5281/zenodo.25378300（部品 0.3.2）を挙げている。公開済みの 1.0 の「Edit published files」と、1.0 の編集画面での保存は使わない。

## 手順

1. 1.0 の登録の画面で、緑の **New version** を押す（1.0 の編集画面の欄は変えない、保存しない）。
2. 新しい版の下書きで、前の版のファイルを取り込む（画面の「Import files」）。総覧 EN・JA と 0.3.2 の zip の 3 個がそろうことを確かめる。
3. `GeoEnclosure_software_1.1_geoenclosure-0.4.0.zip` を上げて、4 個にする。
4. 下の表のとおりに欄を直す（New version では 1.0 の欄が写されているので、変える所だけ直す）。
5. プレビューで確かめてから Publish。

## 入力する項目（1.0 から変える所に ◆）

| 欄 | 入れる内容 |
|---|---|
| Resource type | Publication / Working paper（1.0 と同じ） |
| Title | GeoEnclosure 1.0 Compendium: Decide What to Measure, Enclose the Values, Read the Signs — A Research Note, Five Worked Examples, Five Series of Experiments, Two Research Papers and a Software Package（1.0 と同じ。総覧の本文が 1.0 のままなので題も変えない） |
| Creators | 1.0 と同じ |
| ◆ Publication date | 公開する日 |
| ◆ Version | 1.1 |
| Languages | English、Japanese（1.0 と同じ） |
| Licenses | CC BY 4.0、MIT（1.0 と同じ） |
| ◆ Keywords（17 語） | 1.0 の 16 語の最後に **root isolation** を足す |
| ◆ Description | 下の枠の中に全部入れ替える |
| ◆ Related works | 1.0 の 23 行をそのまま残し、下の 2 行を足して 25 行にする |

### ◆ Description（英語。全部入れ替える）

```
Version 1.1 of the GeoEnclosure record adds GeoEnclosure software 1.1 (package 0.4.0). The compendium (English and Japanese) and GeoEnclosure software 1.0 (package 0.3.2) are unchanged and byte-identical to version 1.0 (doi:10.5281/zenodo.25378300), which remains as published; records that cite version 1.0 refer to package 0.3.2.

What is new in GeoEnclosure software 1.1. Three tools were added where AI builders who had not written the package got stuck in experiment 6-1 and in trials with a local model:
- roots1d.isolate: root windows of a one-variable function whose coefficients depend on interval parameters. Neighbouring undecided pieces are joined, so a root that moves across a split point as the parameters vary can still be counted. Only a complete result claims anything: then each window holds exactly one simple root for every parameter value and no other root lies in the range. Double roots, tangencies and roots at the ends are never counted.
- Interval.midpoint: the exact rational midpoint, matching Box.midpoint.
- enclose.powi and enclose.horner: integer powers (0 to 1024) and polynomials with interval or rational coefficients.
Every existing call, the ledger format (geoenclosure/0.3) and the bytes of records apart from package_version are unchanged. The checker reads ledgers of packages 0.1.0 to 0.4.0. A 0.3.2 checker rejects ledgers written by 0.4.0, so check those with 0.4.0. The self-test has 68 tests. It passed with FAILURES 0 on Python 3.11.18 and 3.13.18, with the standard-library backend and the Arb backend (python-flint 0.9.0, FLINT 3.6.0), on a research PC in isolation; its byte-level fixtures are the published 0.3.2 digests, compared after mapping package_version back. Two outside reviews found no soundness problem; all of their findings were fixed before release. One reviewer ran 16,000 random cases on both backends; no enclosure failed and no complete root count disagreed with the exact answer. Every result carries the evidence grade DIAGNOSTIC_ONLY; passing the self-test or the ledger check is not a mathematical proof.

GeoEnclosure 1.0: a compendium of the records published between November and December 2026, together with GeoEnclosure software 1.0.

GeoEnclosure is a way of working built from existing theory: decide what to measure, enclose the values with interval arithmetic, read the signs, sort every region into claimed, excluded or undecided, and record each decision in a ledger. It is not a new theory of interval analysis; what it insists on is a design, including the checking procedure, that is shown and fixed before any computation. It was found in dialogue with AI, in the course of a global study of a volume-preserving family of spheroids.

The compendium gathers, with abstracts and DOIs, one research note, five worked examples, thirteen experiments in five series (celestial mechanics, structural mechanics, chemical engineering, molecular shape and quantum problems, the classical skeleton of quantum chaos) and two research papers. It closes with a summary of what was measured, enclosed and read, the losses and failures kept as records, where the tools did not reach, who decided what to measure, and a section of corrections and additions to the published records. No result of the worked examples or experiments is claimed as a mathematical proof (evidence grade DIAGNOSTIC_ONLY); the two research papers are computer-assisted proofs within the scope and assumptions stated in each. The English text is authoritative; a Japanese reading copy accompanies it. Full texts are read from each record's DOI.

GeoEnclosure software 1.0 is version number 0.3.2 of the software package, unchanged: seven components (box, enclose, read, krawczyk, cover, ledger, check), an Arb backend and a standard-library backend, ledger format 0.3, and a 60-test self-test. GeoEnclosure software 1.1 is version number 0.4.0, with the eighth component roots1d. Neither has a DOI of its own; each is identified by the DOI of the version of this record that first carried it (1.0: doi:10.5281/zenodo.25378300; 1.1: this version). Both are on GitHub (cotaxxxx/GeoEnclosure): 1.0 at the commit tagged software-1.0, 1.1 at commit 9be6b4d.

Checking a copy: the SHA-256 of GeoEnclosure_software_1.1_geoenclosure-0.4.0.zip is bf9363c23b51ff9ede65b0a669b44400984ef1f04107e8ba1dd50f322d9b29c8 (311,802 bytes); the SHA-256 of GeoEnclosure_software_1.0_geoenclosure-0.3.2.zip is 055a53360e608d067c0d60872e25d4397ca800e18df5061497fd794571a83596 (275,411 bytes). Comparing a downloaded copy with these values shows whether it has been altered.

Use of AI: decisions and responsibility rest with the author. Software package 0.3.2 and primary bundles of the experiments by ChatGPT (OpenAI) under the author's direction; the 0.4.0 additions, tests and documents by Claude (Anthropic) under the author's direction, with two outside reviews of 0.4.0, both by Claude Code (Anthropic); primary bundles of Worked Examples 1–5 by Claude Code (Anthropic); check bundles by a separate maker who did not see the primary bundle (ChatGPT for the worked examples, Muse (Meta) for the experiments); full runs and self-tests on a research PC by a separate ChatGPT conversation; external software review by Codex (OpenAI); design, audit, comparison and drafts of the notes and of this compendium by Claude (Anthropic); reviews by Muse, Claude Code, Codex, ChatGPT and Gemini (Google) as stated in each record. The "Use of AI" section of each record is authoritative.
```

### ◆ Related works（足す 2 行。1.0 の 23 行はそのまま）

| 関係 | 識別子 | Scheme | Resource type |
|---|---|---|---|
| Is supplemented by | https://github.com/cotaxxxx/GeoEnclosure/tree/9be6b4de609d0f656771d98759fa9ca5a4420e31 | URL | Software |
| Is documented by | https://github.com/cotaxxxx/experimental-mathematics-ai-collaboration/tree/main/docs/ge_software_1_1_20261219 | URL | Other |

- 1.0 の「Is supplemented by …/tree/software-1.0」は残す（0.3.2 もこの版に入っているため）。
- 1.0 との「Is new version of」の行は足さない。Zenodo の版の仕組みが、同じ全版共通の DOI の下で自動でつなぐ。
- Judge がタグ `software-1.1` を 9be6b4d に付けた場合は、1 行目を `…/tree/software-1.1` に替えてよい。chat からはタグを push できない（403）。

## 上げるファイル（4 個。3 個は 1.0 から取り込み、1 個を足す）

| ファイル | 大きさ | SHA-256 | MD5（プレビューで照合） |
|---|---:|---|---|
| `GeoEnclosure_1.0_Compendium_EN.md`（取り込み） | 68,447 B | `391f7b5bc11ce2968c3aca28ec29adceb4b9ce5eb317e5eff7eb7f9690823bfc` | `74200b348f1b199abf0de59c50d258c1` |
| `GeoEnclosure_1.0_Compendium_JA.md`（取り込み） | 73,944 B | `a29e086592ee5536267b37d76d64c81fed2a5fe58ebfdd514166b86aacd9c4e4` | `2cde9e3280d3f5fab1caa4fc5c459f80` |
| `GeoEnclosure_software_1.0_geoenclosure-0.3.2.zip`（取り込み） | 275,411 B | `055a53360e608d067c0d60872e25d4397ca800e18df5061497fd794571a83596` | `3d9a3d1b03233e9355ce6a89ccf5b3df` |
| ◆ `GeoEnclosure_software_1.1_geoenclosure-0.4.0.zip`（足す） | 311,802 B | `bf9363c23b51ff9ede65b0a669b44400984ef1f04107e8ba1dd50f322d9b29c8` | `cc7b37c517435b32d1f244cc283281c4` |

- 1.1 の zip は、研究 PC が 4 通りの自己試験に合格させた zip と同じバイト。名前だけを変えた。
- Default preview は、1.0 と同じく 0.3.2 の zip のままでよい（どれでもかまわない）。

## 公開の前に確かめること（プレビュー）

1. 版が **1.1**、日付、種別（Working paper）、表題が 1.0 と同じ
2. 説明文が「Version 1.1 of the GeoEnclosure record adds …」で始まり、SHA-256 の段落と「Use of AI」まで入っている
3. ファイル 4 個の名前と MD5
4. 関連資料 25 行（Compiles 21、Is supplemented by 2、Is documented by 2）
5. キーワード 17 語
6. ライセンス 2 つ
7. 版の一覧に 1.0 と 1.1 が並ぶこと

## 公開のあと（chat がする）

- **GeoEnclosure の main：** README・CITATION.cff・SECURITY.md・CHANGELOG に、1.1 の版の DOI を書き戻す。README の「0.4.0 has no release DOI yet」を直す。
- **記録：** `RECORD_GE_1_1_PUBLISHED.md` を作る。
- **研究 PC での確認：** Zenodo の API の値、4 ファイルの取り直し、DOI の解決（版の DOI と全版共通の DOI の両方）。
- **6-3：** Claude Code への依頼に、公開版と同じバイトの 0.4.0 の zip を添える。
