# Zenodo 投稿票：GeoEnclosure 実例 4（ロッシュ・ローブ）

2026-12-10 · Claude（監査）が用意。**投稿するのは Judge。** 公開日は **2026-12-10**（Judge。実例 3 と同じ日。今夜の投稿に合わせて 12-11 から直した、5608a55）。

## 投稿前に済ませること

| # | 項目 | 状態 |
|---|---|---|
| 1 | 結果の採用 | **済**（裁定 dd77f95） |
| 2 | Judge の通読 | **済**（直しの指示なし） |
| 3 | 監査以外の目で短報を読む | **済**（Muse：「このまま公開してよい」。観察一つを採用し、要旨の倍率を「約 130〜590 倍」に） |
| 4 | 英訳 | **済**（数字は日本語と機械的に照合） |
| 5 | 頭書きを Version 1.0、日付を公開日に | **済**（2026-12-10、5608a55） |
| 6 | 再現一式の zip と SHA-256 | **済**（下） |
| 7 | 公開後、DOI を GeoEnclosure の `examples/README.md` に書き戻す | 公開のあと |

実例 3 の DOI：予約された **10.5281/zenodo.25046672**（Judge の Zenodo 画面、19:34 JST）を、短報の「関連」と文献に入れて zip を作り直した（下のハッシュは作り直した後のもの）。

## 入力する項目

| 欄 | 入れる内容 |
|---|---|
| Resource type | Publication / Working paper |
| Title | GeoEnclosure Worked Example 4: Only One Side Reached the Ends — The Order in Which the Roche Lobes Open, with Interval Arithmetic |
| Creators | Furuta, Katsushi（所属 DAYBREAK、ORCID 0009-0005-3129-8043） |
| Publication date | **2026-12-10** |
| Version | 1.0 |
| Languages | Japanese、English |
| Licenses | 文書 CC BY 4.0、コード MIT |
| Keywords | GeoEnclosure; interval arithmetic; computer-assisted proof; Roche lobe; restricted three-body problem; Lagrange points; Jacobi constant; zero-velocity curves; reproducibility; experimental mathematics; rigorous numerics |

### Description（英語。そのまま貼れる）

```
In the circular restricted three-body problem with mass fraction mu of the lighter body (0 < mu <= 1/2), the Jacobi constants at the equilibrium points satisfy C1 > C2 > C3 > C4 = C5 for 0 < mu < 1/2 and C1 > C2 = C3 > C4 = C5 at mu = 1/2. Hence the zero-velocity curves of a binary open in the order L1 -> L2 -> L3 -> L4, L5: mass first flows to the companion through L1 when a star fills its Roche lobe, then leaves the system through L2, then L3. This classical order is proved on paper here by two independent derivations, both without any excluded band near mu = 0 or mu = 1/2 (one via a concave function and a chord; one via reflection through the centre of mass, giving the explicit bounds C1 - C2 > mu/8, C2 - C3 > 9 mu (1 - 2 mu)/64, C3 - C4 > mu/4), both reviewed by hand. No new theorem is claimed.

What this note records is a comparison of two ways of recounting the order by verified computation on boxes of mu, with the interval arithmetic, the bisection rule and the limit on tests held equal, each run once. On the whole range mu in [0, 1/2], the GeoEnclosure version, which measures the vanishing differences divided by mu or by (1 - 2 mu), covered in 572 tests with 8 leaves. The naive version, which encloses the formulas as written, reached its budget of 67,108,864 tests without reaching the two ends: it read mu in [3.2e-8, 1/2 - 5.5e-12], leaving 6.8e-8 of the volume undecided. That ratio is not a ratio of speed. On the middle range mu in [2^-14, 1/2 - 2^-8], both covered: the GeoEnclosure version in 1,382 tests (6,277 amended), the amended naive version in 816,084, a factor of about 130 to 590.

A defect in the common bracketing procedure, found on artificial inputs, handicapped only the naive version; it was amended after preregistration, the registered versions were kept, and all four versions were run (the registered naive version left 12 undecided leaves). An independent check bundle by a different maker is included (paper inequalities checked on rational boxes plus point enclosures at 16 masses).

Contents: the short report (Japanese original and English translation), the derivations, plans, amendment and reproduction code, the results including the naive versions' undecided ledgers, the check bundle and its results, operator logs, and the rulings, audit records and reviews. Evidence grade: DIAGNOSTIC_ONLY.

Use of AI: the primary bundle was made by Claude Code (Anthropic) under the author's direction; the check bundle by ChatGPT (OpenAI); the derivations and the note were reviewed by Muse (Meta); audits and the draft of the note by Claude (Anthropic). Decisions and responsibility rest with the author.
```

### Related works

| 関係 | 識別子 | Resource type |
|---|---|---|
| Is supplement to | 10.5281/zenodo.24421364（GeoEnclosure 本体） | Publication / Working paper |
| References | 10.5281/zenodo.25006930（実例 1。同じ模型） | Publication / Working paper |
| References | 10.5281/zenodo.25021789（実例 2） | Publication / Working paper |
| References | 10.5281/zenodo.25046672（実例 3） | Publication / Working paper |
| Is supplemented by（URL） | https://github.com/cotaxxxx/GeoEnclosure | Software |

## 上げるファイル

| ファイル | 中身 |
|---|---|
| `GeoEnclosure_Worked_Example_4_EN.md` | 短報（英訳）。最初に表示させる |
| `GeoEnclosure_Worked_Example_4_JA.md` | 短報（日本語、正本） |
| `GeoEnclosure_Worked_Example_4_package_v1.0.zip` | 再現一式 |

zip は 8,690,781 バイト、167 項目（149 ファイルと 18 フォルダ）。内訳は、短報 2、正の束 19、その結果 43、検算の束 24、その結果 29、裁定・監査・査読 28、README・ライセンス・一覧 4。除外したものはない。ファイルごとのハッシュは `PACKAGE_v1.0_SHA256SUMS.txt`。

確定版の SHA-256：

```
e47863660ca7b0756e5423637e48c084c6aa1890048ca8df09c20f0286812fd7  GeoEnclosure_Worked_Example_4_package_v1.0.zip
05e7e5f601764060864e72ef8e20c0931bb7b19a5638b43a89dafa884b0223f3  GeoEnclosure_Worked_Example_4_EN.md
99a2219b4f2a2ce9323d5a3f7c956fe5204fa4bd03e8b1d4aa38044e650d4f8f  GeoEnclosure_Worked_Example_4_JA.md
```

MD5（Zenodo の画面と照らす用）：

```
044f008825c655f518201b4c3f1fcf9e  GeoEnclosure_Worked_Example_4_package_v1.0.zip
6d7910329eba7c75a0042304ca875e95  GeoEnclosure_Worked_Example_4_EN.md
bea2b511bfb938dd68c20f36928962f6  GeoEnclosure_Worked_Example_4_JA.md
```

## 公開の前の確認

監査が一式の全ファイルを機械的に調べた（2026-12-10）。

- 研究 PC の中の場所：`/home/daybreak/…` が運用のログに 36 か所。
- 機器の名前：`daybreak-works` が二つの system log に 1 か所ずつ（実例 3 と同じ扱いで、そのまま入れる）。
- 見つからなかったもの：IP アドレス、メールアドレス、鍵・パスワード・トークンの類。
- README に、記録の中の内輪の呼び名と実際の担当の対応表を置いた。
