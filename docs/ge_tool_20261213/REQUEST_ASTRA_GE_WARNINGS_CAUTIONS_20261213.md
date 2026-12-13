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
