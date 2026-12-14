# 依頼：Astra へ　0.3.0 の README に「Warnings and cautions」の節を足す（2026-12-13）

依頼：Claude（監査、記録の中では chat）。指示：Judge（23:2x JST、`JUDGE_RULING_GE_TOOL_FORM_SCOPE_20261213.md` の末尾）。

**版は 0.3.0 のまま、コードと台帳の形式は変えない。** README.md だけを直す（API.md と LEDGER_FORMAT.md は、必要なら節への参照を一行足す程度）。英語が正本。

## 置き場所と形

- README の冒頭（最初の箇条の直後、自己試験の前）に `## Warnings and cautions` を置く。取扱説明書と同じく、二段に分ける。
  - **Warning**：これを守らないと、結果を言い過ぎる（間違った主張になる）こと。
  - **Caution**：道具の限界。守らなくても嘘にはならないが、数えられない・遅い・精度が落ちる。
- 各項目は一文か二文。詳しい説明は本文の該当する節へのリンクで足りる。
- この節だけ読んだ AI が、道具の大きさを正しく受け取れること（「何でも解ける」とも「半端」とも読まれない）。

## 入れる項目（chat の案。言い回しは任せる。抜けや誤りがあれば足してよい）

**Warning**
1. Every result is `DIAGNOSTIC_ONLY`. A passing self-test or `check.verify` is not a mathematical proof.
2. `check.verify` reproduces recorded observations and accounting. It does not check the classifier's reasoning, a reduction supplied by the caller, or the truth of an exclusion. Justify those separately.
3. Always quote claimed, excluded and undecided together, by leaves and by volume. Keep excluded parts in the denominator. An excluded band is a decision made in advance, not a failure.
4. `KStatus.UNKNOWN` and every state string (`DIV_ZERO`, `EXP_RANGE`, `TRIG_RANGE`, …) are not evidence of absence of roots.
5. Sum `roots=k` labels only over a cover of the root search space with no excluded and no undecided leaves, under a strict-interior convention. Otherwise the sum is a lower bound. Never add root counts of different parameter cells.
6. Commit the header (and the classifier) before computing. A ledger hash does not show when the declaration was made.
7. Replay only on the recorded backend, versions and precision. Identical numbers from another backend do not count.

**Caution**
1. Singular or tangent roots are not counted automatically. Leave them undecided with a reason, or change what you measure by an exact reduction (see "Singular roots and tangencies").
2. A root that lies exactly on a bisection point (a shared face or vertex) cannot be counted under the strict-interior convention. Shift the domain so the root is not a dyadic point of the bisection.
3. Available operations: `+ − × ÷`, `abs`, `sq`, `sqrtp`, `exp`, `logp`, `sin`, `cos`, `atan`. `exp`, `sin` and `cos` need arguments in [−1024, 1024]. `logp` needs a positive interval. Angles are in radians. There is no `tan`, general power or other special function.
4. On `stdlib` a very small exponential can have lower bound 0. Use more precision bits when a positive lower bound is needed.
5. The cost grows quickly with the number of variables and with depth. Try a small range before fixing the budget and depth limits in the header.
6. Counts of classifier calls are comparable only within the same problem definition.
7. The package records what was measured; choosing what to measure (coordinates, reductions, domain, exclusions) is the caller's job and decides most of the outcome.

## 報告

commit、README の差分、新しい zip の SHA-256（wheel は変わらないはず）、自己試験が 50 件 FAILURES 0 のままであること。止まる。研究 PC での作り直しは Dig に頼む。

## 追記：悪用への備え（Judge「Free ソフトだからね　悪いやつもいるからね」、23:30 JST）

**Warning** に次の 3 項目を足す。

8. Anyone can produce a ledger with this package. A ledger, its hash or a passing check is not a certificate, endorsement or signature. There is no "GeoEnclosure-certified" result, and no one is authorized to issue one. Verify a ledger yourself before relying on it.
9. A ledger shows only the region and quantities its header declares. Check the header (domain, exclusions, conventions, limits) before reading the totals; a narrow domain or a broad exclusion can make a weak result look complete.
10. Never run another person's classifier or script outside an isolated environment. Ledgers themselves are data: `check.verify` never executes code from a ledger, and probe expressions cannot name Python functions or modules.

## 追記 2：改造版と仕込みへの備え（Judge「良い改造はいいんだけど、ウイルス仕込んだりするとね」、23:33 JST）

chat の確認（8a27cbe の `package/geoenclosure/` を読んだ）：import は標準ライブラリ（`fractions`、`decimal`、`hashlib`、`json`、`re`、`pathlib`、`dataclasses`、`contextvars` など）と、任意の python-flint だけ。`socket`、`urllib`、`http`、`subprocess`、`ctypes`、`pickle`、`eval`、`exec`、`os.system`、`importlib` は使っていない。ファイルに書くのは `cover.run` の出力フォルダ（新しく作る、上書きしない）と、自己試験の一時フォルダだけ。

**Warning** に次の 2 項目を足す（この確認の内容を、使う人が自分で確かめられる形で書く）。

11. Obtain the package only from the official record (the Zenodo DOI and the GitHub repository named there) and compare the SHA-256 of the ZIP or wheel with the value published in that record. A copy from anywhere else may have been modified.
12. The official package uses only the Python standard library (and optionally python-flint 0.9.0). It never opens network connections, starts other programs, evaluates strings as code, or writes outside the output directory you pass to `cover.run` and the self-test's temporary directory. A copy that does any of these is not the official package. Prefer the ZIP or wheel; building from a source tree runs `build_backend.py`.

README の末尾（ライセンスの近く）に、お願いとして一文を足す（MIT は改造を許しており、これは義務ではない）：

- Modified versions are welcome. Please give them a different name or version label, state that they are modified, and do not present their output as coming from the official package.

## 追記 3：責任を負わないことの明言（Judge「責任は負わないと明言する」、23:34 JST）

**Warning** の最後に、次の項目を太字で足す。README の冒頭の箇条（DIAGNOSTIC_ONLY の行の近く）にも一行で置く。

13. **No liability.** The package and its documents are provided "as is", without warranty of any kind, as stated in the MIT License (code) and CC BY 4.0 (documents). The author and contributors accept no responsibility or liability for any use of the package, for any result, ledger, claim or decision based on it, or for any damage, including use of modified or unofficial copies. Anyone who uses the package or relies on its output is responsible for checking that output.

- ライセンスの文（MIT の「AS IS」と免責の条項）を、README から LICENSE ファイルへの参照で示す。
- 公開の短報（Zenodo）にも同じ趣旨を書く（chat が下書きする）。

## 追記 4：有名なフリーソフトの注意点から（Judge「有名なフリーソフトあるから、それの注意点見るといいね」、23:36 JST）

chat が調べた先例：
- Apache Software Foundation の「Verifying Apache Software Foundation Releases」（https://www.apache.org/info/verification）：ハッシュは壊れていないことを示すが、本物であることまでは示さない。署名と鍵の確認が要る。ハッシュと署名は公式のサイトから取る。
- Linux Mint の 2016 年の事件（InfoWorld の記事）：公式サイトが乗っ取られ、裏口入りのファイルに差し替えられた。そのとき、サイトに載っていたハッシュも一緒に差し替えられた。**ファイルと同じ所に置いたハッシュは、ファイルと一緒に書き換えられうる。**
- SQLite（https://spdx.org/licenses/blessing.html）：著作権を放棄し、法律の文の代わりに「May you do good and not evil.」などの祝福を置く。

これを受けて、項目 11 を次のように強める。

11'. Obtain the package from the Zenodo record named by its DOI, or from the GitHub repository linked there, and compare the SHA-256 of the ZIP or wheel with the value in **the Zenodo record**. Files and hashes in a published Zenodo record cannot be changed afterwards; a hash shown on a web page or in a repository can be replaced together with the file. A matching hash shows that your copy equals the published one, not that the published code is correct.

README の末尾のお願い（改造版について）の前に、SQLite にならった一行を置いてよい（任意。言い回しは Judge が決める）：

- May you use it to check, not to persuade.

## 追記 5：Hugging Face Transformers の先例から（Judge「トランスフォーマー」、23:37 JST）

chat が調べた先例：
- transformers の SECURITY.md（https://github.com/huggingface/transformers/blob/main/SECURITY.md）：コードを実行しうる形式（pickle）より、実行できない形式（safetensors）を使う。`trust_remote_code=True` で他人のコードを動かす前に中身を確かめる。読み込む版を固定する（revision を指定）。脆弱性の連絡先を示す。
- Hugging Face のモデルカードの型（https://huggingface.co/docs/hub/model-card-annotated）：「Uses」を Direct Use／Downstream Use／**Out-of-Scope Use（予想される誤用と、してはいけないこと）**に分け、「Bias, Risks, and Limitations」と「Recommendations」を置く。

GE ではすでに次が成り立っている（説明書に一文で明記する）：台帳は厳密な JSON で、読み直しの式はデータであり、読むだけではコードが動かない（safetensors と同じ考え）。他人の分類の台本は `trust_remote_code` にあたり、隔離して中身を確かめてから流す（項目 10）。

足すもの：
- **Warning 14（版の固定）**：Cite and pin the exact package version (0.3.0) and the record's DOI. A ledger can be replayed only with the version, backend and precision recorded in its header.
- README の「Warnings and cautions」の直後に、モデルカードにならった短い節 `## Intended use and out-of-scope use` を置く。
  - Intended use：区間演算で区画や箱を包み、符号を読み、主張・除外・未決を台帳に残す。結果は診断（DIAGNOSTIC_ONLY）。他の人や AI が読み直せる記録を作る。
  - Out-of-scope use：証明や認定として示すこと。台帳を、AI の答えに権威を添える飾りとして使うこと。安全や人命や金銭に直結する判断の唯一の根拠にすること。頭書きを読まずに合計だけを引用すること。
- 脆弱性や誤りの連絡先の一文（連絡先は Judge の裁定による。決まるまで空けておく）。

## 追記 6：連絡先（Judge の裁定、23:4x JST、ボタン、chat の推奨どおり）

- 誤りや脆弱性の連絡先は **GitHub の Issues**（https://github.com/cotaxxxx/GeoEnclosure/issues）。個人の連絡先は書かない。
- README に一文：Report errors or security problems through the Issues of the GitHub repository named in the Zenodo record. Reports are welcome; the author has no obligation to respond or fix, consistent with the no-liability statement.

## 追記 7：β 版（12/15）に入れるもの（2026-12-14 20:3x JST、chat）

Claude Code の突き合わせ（枝 `claude-code/ge-release-prep-0-3-0-20261215`、`RELEASE_PREP/DOC_CODE_CHECK.md`）の注意 5 件を受けて、警告の節と一緒に次を β 版に入れてください。**部品のコード（`geoenclosure/*.py`）は変えません。版は 0.3.0 のまま。**

1. LEDGER_FORMAT §7：`logp(exp(−1024))` が `LOG_DOMAIN` になるのは stdlib の場合だけで、arb では有限の区間になる、と明記。
2. API.md の `check.verify`：重複した番号は `ValueError`、範囲外の番号は `CheckError`（`ValueError` の下位）と書き分ける。
3. LEDGER_FORMAT §8：題と版が合わない CLAIMS.md は、一般の「summary or ledger SHA-256 mismatch」の文言で拒否される、と一行。
4. `build_backend.py`：リポジトリの `LICENSE`（MIT）を ZIP と wheel に入れる。ZIP と wheel の SHA-256 を報告。
5. README の「Warnings and cautions」（依頼の本体と追記 1〜6）。Claude Code の `SECURITY.md`（上の枝）と言い分が食い違わないようにする。
6. `package/` の文書は CC BY 4.0（Judge 裁定）。README の最後のライセンスの一文をそれに合わせる。

報告：commit、ZIP と wheel の SHA-256、自己試験（stdlib と arb）、変えたファイルの一覧。β 版の commit はこれで固まる（4-1 の正の束はこの commit を使う）。
