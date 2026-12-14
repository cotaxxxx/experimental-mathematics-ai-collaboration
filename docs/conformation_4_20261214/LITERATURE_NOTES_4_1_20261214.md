# 先行研究のメモ：4-1（二つのねじれ角の谷の数）（2026-12-14）

調べた人：Claude（記録の中では chat）。Judge の依頼（22:00 JST）「先行研究しらべて」。読んだものだけを書く。

1. **Gruzman, Karton & Martin (2009), arXiv:0907.3110**「Performance of ab initio and density functional methods for conformational equilibria of CnH2n+2 alkane isomers (n = 2–8)」。n-ペンタンの g⁺g⁻ は極小ではなく、等価な g⁺x⁻ と x⁺g⁻ の間の浅い障壁の遷移状態。地形の極小は 11 個で、型は TT、TG、GG、GX⁻ の 4 つ。→ **結合（1,5 の込み合い）が「3 × 3 = 9」の掛け算を崩し、奇数（11）の極小になる例は、実在の分子で知られている。** 11 = TT（1）＋ TG（4）＋ GG（2）＋ GX（4）で、4-1 の「対称の中心の 1 個＋組」の形と同じ。
2. **Zheng, Yu, Papajak, Alecu, Mielke & Truhlar (2011), PCCP 13, 10885–10907**「Practical methods for including torsional anharmonicity …」。ねじれはしばしば強く結合している。ペンタンは 11 のねじれの配座。1-ペンチル基では、結合のない模型が予言する 27 に対し、実際は 15。→ 結合で配座の数が掛け算からずれることは、熱化学でよく知られた事実。
3. **Membrillo-Solis, Pirashvili, Steinberg, Brodzki & Frey (2019), arXiv:1907.07770**「Topology and geometry of molecular conformational spaces and energy landscapes」。二つのねじれ（アラニンジペプチド、ペンタン、フルオロペンタン）の地形をトーラスとして扱い、Morse 理論の交代和＝Euler 標数を述べる。数え上げは定性的で、谷・峠・山の検算や、結合で谷の数がどう変わるかの議論はない。数値計算（MMFF94、メタダイナミクス、Topology ToolKit）で、区間演算などの保証つきの方法は使っていない。

## 4-1 の短報への含意（chat の案）

- 5 個・7 個の谷は「結合が掛け算の規則を崩す」現象の、形だけの模型での現れで、**種類としては新しくない**（ペンタンの 11 個が実例）。新発見とは書かない。
- 見つけた範囲では、(V₁/V₃, V₂/V₃) の平面で谷・峠・山の数の地図を、区画全体で保証つき（区間演算）に、二つの独立な実装で描いた例はなかった。ただし「ない」ことは確かめていない（検索の範囲は狭い）。
- 見つけたが読めなかった：結合したねじれのポテンシャルによる多構造法の論文（J. Chem. Theory Comput. 9(3), 1356、検索結果の題のみ）、「What Can We Learn about Dispersion from the Conformer Surface of n-Pentane?」（doi:10.1021/jp401429u、検索結果の題のみ）。著者は確かめていない。サイトが開けなかったので、中身は書かない。
