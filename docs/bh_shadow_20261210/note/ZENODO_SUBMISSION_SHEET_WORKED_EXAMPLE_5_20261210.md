# Zenodo 投稿票：GeoEnclosure 実例 5（ブラックホールの影）

2026-12-10 · Claude（監査）が用意。**投稿するのは Judge。** 公開日は **2026-12-10**（裁定 2832fd7）。予約 DOI **10.5281/zenodo.25049180**（Judge の画面、20:17 JST。短報と zip には書き入れない）。

## 入力する項目

| 欄 | 入れる内容 |
|---|---|
| Resource type | Publication / Working paper |
| Title | GeoEnclosure Worked Example 5: Two Outside, but One on a Single Line — Turning Points of Light around the Shadow of a Kerr Black Hole, with Interval Arithmetic |
| Creators | Family name Furuta、Given names Katsushi（所属 DAYBREAK、ORCID 0009-0005-3129-8043） |
| Publication date | 2026-12-10 |
| Version | 1.0 |
| Languages | Japanese、English |
| Licenses | CC BY 4.0、MIT |
| Keywords | GeoEnclosure; interval arithmetic; computer-assisted proof; Kerr black hole; black hole shadow; null geodesics; radial potential; root counting; event horizon; superradiant bound; reproducibility; experimental mathematics; rigorous numerics |

### Description（英語）

```
A Kerr black hole (M = 1, spin 0 <= a < 1) is viewed edge-on from far away. Tracing light back from a screen point (alpha, beta), the radial function R(r) = (r^2 + a^2 + a alpha)^2 - (r^2 - 2r + a^2)(beta^2 + (alpha + a)^2) decides whether the light falls in or turns and escapes. At the horizon r+ = 1 + sqrt(1 - a^2) the value is a square, R(r+) = (2 r+ + a alpha)^2 >= 0, and the usual account that the number of roots outside the horizon is even (2 outside the shadow, 0 inside) relies on this value being positive. The equality happens on a single line, alpha = -2 r+/a (a > 0): there one root sits exactly on the horizon and, counting on the open interval (r+, infinity), one root lies outside. The statement of this note is a three-row table: inside the edge of the shadow 0 roots; outside 2; on that line (which lies outside the shadow) 1, the other root being on the horizon.

The condition itself, lambda = L/E = 2 r+/a (equivalently E - Omega_H L = 0), is stated by Compere, Liu & Long (arXiv:2106.03141, eq. (3.67)) in their classification of radial Kerr geodesics; the account of the shadow's root count (Gralla & Lupsasca 2020, footnote 7) does not state this equality case. This note claims no new result and raises, as an open question, how the root on the horizon should be counted when classifying the shadow. The line was met by chance: the first statement of the problem had two rows, and the two makers each found the third row in their own derivations without seeing each other's work; a numerical check with random points before the runs did not see it.

The table is proved on paper by two independent derivations, reviewed by hand. On top of that, two versions with the same interval arithmetic, bisection rule and test budget recounted a in [0, 1023/1024], alpha in [-8, 8], beta in [0, 8] outside a thin edge band, each run once: the GeoEnclosure version, which uses that R is linear in beta^2 and that the edge is the bottom of a valley, covered in 3,089,598 tests; the naive version, which encloses the formulas as written, reached its budget of 67,108,864 tests with 45% of the volume unread (a ratio of at least 21.7; the CPU-time ratio is about 2.7). An independent check bundle by a different maker (paper proof plus exact root counts at 48 points) is included.

Contents: the short report (Japanese original and English translation), the derivations, plans and reproduction code, the results including the naive version's undecided ledger, the check bundle and its results, operator logs, and the rulings, audit records (including the audit's own lapse) and reviews. Evidence grade: DIAGNOSTIC_ONLY.

Use of AI: the primary bundle was made by Claude Code (Anthropic) under the author's direction; the check bundle by ChatGPT (OpenAI); the derivations and the note were reviewed by Muse (Meta); audits and the draft of the note by Claude (Anthropic). Decisions and responsibility rest with the author.
```

### Related works

| 関係 | 識別子 | Resource type |
|---|---|---|
| Is supplement to | 10.5281/zenodo.24421364（GeoEnclosure 本体） | Publication / Working paper |
| References | 10.5281/zenodo.25006930（実例 1） | Publication / Working paper |
| References | 10.5281/zenodo.25021789（実例 2） | Publication / Working paper |
| References | 10.5281/zenodo.25046672（実例 3） | Publication / Working paper |
| References | 10.5281/zenodo.25047991（実例 4） | Publication / Working paper |
| References | arXiv:2106.03141（Compère, Liu & Long） | Publication / Preprint |
| Is supplemented by（URL） | https://github.com/cotaxxxx/GeoEnclosure | Software |

## 上げるファイル

zip は 17,635,240 バイト、205 項目（182 ファイルと 23 フォルダ）。内訳は、短報 2、正の束 17、その結果 63、検算の束 27、その結果 34、裁定・監査・査読 35、README・ライセンス・一覧 4。除外したものはない。ファイルごとのハッシュは `PACKAGE_v1.0_SHA256SUMS.txt`。

```
d870ceb7e81d2f684884ccbd8cd599664780c787e79afcc2da5162b4b579f051  GeoEnclosure_Worked_Example_5_package_v1.0.zip
576244f418e2f38879adcfe3588d254c057261b32619c0cbe7259984b17d26e7  GeoEnclosure_Worked_Example_5_EN.md
f3c4b399307f94d97bc87e5205d60816a1fbc0ca44bad86aba565a8e5d0885bf  GeoEnclosure_Worked_Example_5_JA.md
```

MD5：

```
0cec5e262e26da5473c48c3cd25c3dc9  GeoEnclosure_Worked_Example_5_package_v1.0.zip
9fdb876f7beaea3460a12b2987d75096  GeoEnclosure_Worked_Example_5_EN.md
d72b07629d604e5b221ccab3443c25c4  GeoEnclosure_Worked_Example_5_JA.md
```

## 公開の前の確認

- 研究 PC の中の場所 `/home/daybreak/…` が 38 ファイルに 48 か所。機器の名前が二つの SYSTEM.log に。実例 3・4 と同じくそのまま入れる。
- IP アドレス、メールアドレス、鍵・パスワード・トークンの類は見つからなかった。
- README に内輪の呼び名と実際の担当の対応表を置いた。
