# Zenodo 投稿票：GeoEnclosure software 1.1（部品 0.4.0）

**使わない（2026-12-19 19:2x JST）：** Judge の裁定で、software 1.1 は GeoEnclosure 1.0 の登録の New version として出す。投稿票は `ZENODO_SUBMISSION_SHEET_GE_1_1_NEW_VERSION_20261219.md`。

2026-12-19 · Claude（監査）が用意した下書き。**投稿するのは Judge。** 取り消せないので、プレビューで全部の欄を確かめてから公開する。

- **裁定（Judge、2026-12-19）：** 「出す準備をする」、「ソフトだけの新しい登録」。
- **DOI：** 新しく予約してよい。zip には書き入れない（zip は試験したものとバイトが同じでなければならない）。

## 入力する項目

| 欄 | 入れる内容 |
|---|---|
| Resource type | Software |
| Title | GeoEnclosure software 1.1 (package 0.4.0): Interval Enclosures, Sign Reading and Verifiable Ledgers, with One-Variable Root Windows |
| Creators | Family name Furuta、Given names Katsushi（所属 DAYBREAK、ORCID 0009-0005-3129-8043） |
| Publication date | 公開する日 |
| Version | 1.1 (package 0.4.0) |
| Languages | English |
| Licenses | MIT（コード）、CC BY 4.0（文書） |
| Keywords（1 語ずつ、12 語） | GeoEnclosure; interval arithmetic; validated numerics; root isolation; sign determination; Krawczyk method; research ledger; reproducibility; research software; Python; Arb; AI-assisted research |

### Description（英語）

```
GeoEnclosure software 1.1 is version 0.4.0 of the GeoEnclosure package: a Python package that encloses values with interval arithmetic, reads strict signs, sorts every box of a parameter domain into claimed, excluded or undecided, and writes a ledger that anyone can check without running the original code. Every result carries the evidence grade DIAGNOSTIC_ONLY; passing the self-test or the ledger check is not a mathematical proof.

What is new since GeoEnclosure software 1.0 (package 0.3.2, doi:10.5281/zenodo.25378300). Three tools were added where AI builders who had not written the package got stuck in experiment 6-1 and in trials with a local model:
- roots1d.isolate: root windows of a one-variable function whose coefficients depend on interval parameters. Neighbouring undecided pieces are joined, so a root that moves across a split point as the parameters vary can still be counted. Only a complete result claims anything: then each window holds exactly one simple root for every parameter value and no other root lies in the range. Double roots, tangencies and roots at the ends are never counted.
- Interval.midpoint: the exact rational midpoint, matching Box.midpoint.
- enclose.powi and enclose.horner: integer powers (0 to 1024) and polynomials with interval or rational coefficients.
Every existing call, the ledger format (geoenclosure/0.3) and the bytes of records apart from package_version are unchanged. The checker reads ledgers of packages 0.1.0 to 0.4.0. A 0.3.2 checker rejects ledgers written by 0.4.0, so check those with 0.4.0.

Testing and review. The self-test has 68 tests. It passed with FAILURES 0 on Python 3.11.18 and 3.13.18, with the standard-library backend and the Arb backend (python-flint 0.9.0, FLINT 3.6.0), on a research PC in isolation. Its byte-level fixtures are the published 0.3.2 digests, compared after mapping package_version back. Two outside reviews found no soundness problem; all of their findings were fixed before release. One reviewer ran 16,000 random cases on both backends; no enclosure failed and no complete root count disagreed with the exact answer.

Contents: the package (box, enclose, read, krawczyk, cover, ledger, check, roots1d), README with warnings and cautions, API.md, LEDGER_FORMAT.md, the registered self-test headers under prereg/, and LICENSE. Python 3.10 or later; no mandatory dependency; Arb is optional. Place the ZIP on PYTHONPATH and run python -m geoenclosure.selftest --backend stdlib.

Checking a copy: the SHA-256 of GeoEnclosure_software_1.1_geoenclosure-0.4.0.zip is bf9363c23b51ff9ede65b0a669b44400984ef1f04107e8ba1dd50f322d9b29c8 (311,802 bytes). It is the same file as geoenclosure-0.4.0.zip built from commit 9be6b4d of github.com/cotaxxxx/GeoEnclosure.

Use of AI: decisions and responsibility rest with the author. Package 0.3.2 by ChatGPT (OpenAI) under the author's direction; the 0.4.0 additions, tests and documents by Claude (Anthropic) under the author's direction; two outside reviews, both by Claude Code (Anthropic); self-tests on the research PC by a separate ChatGPT conversation.
```

### Related works

| 関係 | 識別子 | Scheme | Resource type |
|---|---|---|---|
| Is new version of | 10.5281/zenodo.25378300 | DOI | Publication / Working paper |
| Is supplemented by | https://github.com/cotaxxxx/GeoEnclosure/tree/9be6b4de609d0f656771d98759fa9ca5a4420e31 | URL | Software |
| Is documented by | https://github.com/cotaxxxx/experimental-mathematics-ai-collaboration/tree/main/docs/ge_software_1_1_20261219 | URL | Other |

- **GitHub の行：** Judge がタグ `software-1.1` を 9be6b4d に付けた場合は、`…/tree/software-1.1` に替えてよい。chat からはタグを push できない（403）。
- **1.0 の登録との関係：** 1.0 の登録は「総覧＋ソフト」の Working paper なので、Zenodo の「New version」の操作ではなく、新しい登録として作り、関連資料でつなぐ。

## 上げるファイル（1 個）

| ファイル | 大きさ | SHA-256 | MD5（プレビューで照合） |
|---|---:|---|---|
| `GeoEnclosure_software_1.1_geoenclosure-0.4.0.zip` | 311,802 B | `bf9363c23b51ff9ede65b0a669b44400984ef1f04107e8ba1dd50f322d9b29c8` | `cc7b37c517435b32d1f244cc283281c4` |

- **中身：** 研究 PC が 4 通りの自己試験に合格させた zip と、同じバイトである。名前だけを変えた（1.0 と同じ付け方）。
- **作り方：** zip は、chat の組み立ての台本 `build_ge_zip.py` で作った。この台本は、公開版 0.3.2 の zip を 1 バイトも違わずに作り直せることを確かめてある。

## 公開の前に確かめること（プレビュー）

1. 表題、版、種別（Software）、著者、日付
2. 説明文の SHA-256 の段落と「Use of AI」まで
3. ファイル名と MD5
4. 関連資料 3 行
5. キーワード 12 語
6. ライセンス 2 つ
7. DOI

## 公開のあと（chat がする）

- **GeoEnclosure の main：** README・CITATION.cff・SECURITY.md・CHANGELOG に DOI を書き戻す。README の「0.4.0 has no release DOI yet」を直す。
- **記録：** 公開の記録 `RECORD_GE_SOFTWARE_1_1_PUBLISHED.md` を作る。
- **研究 PC での確認：** Zenodo の API の値、ファイルの取り直し、DOI の解決を、研究 PC に頼む。
