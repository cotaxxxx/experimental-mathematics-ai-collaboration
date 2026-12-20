# 記録：実験数学 6-4 を Zenodo で公開した（2026-12-20 JST）

記録：Claude（監査）。公開したのは Judge（古田勝士）。公開は 11:19 JST に Judge の画面の写真で確認（一覧の表示「December 20, 2026 (1.0)」、Working paper、Open、ORCID の印）。

- DOI：`10.5281/zenodo.25435590`（全版共通の DOI は `10.5281/zenodo.25435589`、プレビューの表示による）
- 表題：GeoEnclosure Experimental Mathematics 6-4: Where Does a Black Hole Shadow Become Flat? — In the Counted Cells, No Flat Line Is Visible at 45°
- 公開日：2026-12-20。種別：Working paper、Open。ライセンス CC BY 4.0・MIT。言語 English。Keywords 16 語、Related works 10 行。投稿票 `ZENODO_SUBMISSION_SHEET_EXPERIMENT_6_4_20261220.md`。

## 公開したファイル

| ファイル | 大きさ | SHA-256 | MD5（プレビューと一致） |
|---|---|---|---|
| `GeoEnclosure_Experiment_6-4_EN.md` | 41,345 B | `3055d35127ac3c968e1582b47963b1f43150d1ff900abff928c898b8e7aab678` | `a7ee744efac6f3ff4c58325c34740cf9` |
| `GeoEnclosure_Experiment_6-4_package_v1.0.zip` | 3,093,494 B | `70f11bec2a7149f03f1e98d25a4b386effc725e7a01c8853863912159980b429` | `2bf2e473213ceebb055dcdfc055beb93` |
| `GeoEnclosure_Experiment_6-4_figures.zip` | 335,690 B | `2e31a5f5b6cc864a70cc9e4c51684a5e8d33e93d03b500f84bd9f41655d3aaf7` | `62d73735829a1a313c72a888d19772b5` |

## 公開の前の直し

- プレビューの段階で、短報のファイル名が `GeoEnclosure_Experiment_6-4_EN(2).md` になっていた（同じファイルを二度ダウンロードしたときにブラウザが付けた名前。MD5 は正しかった）。監査が気づき、Judge が消して正しい名前で上げ直してから公開した。

## 監査が確かめたこと・確かめていないこと

- **確かめた：** プレビューの写真で、3 ファイルの名前と MD5、表題、著者と ORCID、Description、関連資料 10 行、キーワード 16 語、ライセンス 2 つ、種別、言語、版、DOI。公開後の一覧で公開日と版。
- **確かめていない（研究 PC に頼む）：** API の値、3 ファイルの取り直し、一式の zip の中の照合（74 ファイル、SHA256SUMS 73 行のはず）、DOI の解決。`zenodo_check_6_4_20261220.py`（6-3 と同じ確かめ、IPv4 だけ）で確かめる。
