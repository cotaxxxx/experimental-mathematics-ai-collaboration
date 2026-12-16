# 下書き：README「自分の問題で試す」の節（chat、2026-12-16、裁定 2026-12-15 17:1x と 2026-12-16 10:5x）

角度の試験（Claude の分）の結果を待って仕上げ、Astra が 0.3.2 の README に組み込む（コードは変えない）。中心は「何を測るかの見つけ方」。

## Try it on your own problem（案）

1. **Find what to measure.** Put these questions to your problem in order:
   ① Can the conclusion be turned into the sign of some quantity (a number, existence, an order, a type)?
   ② Where does something always vanish or become singular, and can it be divided out first?
   ③ Does a change of variables make the range bounded and closed, or remove a period or a centre?
   ④ Can the number of equations be reduced?
   ⑤ Is something monotone, so that fewer points need testing?
   If nothing is found, look first with floating point at where the signs are not decided. You may hand these questions to an AI as they are.
2. **Enclose.** Write the quantity with the operations of `enclose` (list in API.md); start from `Box.from_box` / the precision context (角度の試験でつまずいた所。例を一つ置く).
3. **Read.** Sort boxes into claimed, excluded and undecided with `cover`; for endpoint signs of a one-dimensional leaf, use the fixed-anchor pattern (角度の試験で ChatGPT が使った型) until the probe grammar has leaf endpoints.
4. **Record and check.** Commit the header and classifier before computing; reread the ledger with `check`; check the classifier's argument separately.

Worked examples of each pattern: the five patterns in §4.1 of the GE 1.0 compendium.
