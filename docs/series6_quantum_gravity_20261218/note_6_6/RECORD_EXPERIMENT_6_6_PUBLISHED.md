# 記録：実験数学 6-6 を Zenodo で公開した（2026-12-21 JST）

記録：Claude（監査）。公開したのは Judge（古田勝士）。公開は 20:36 JST に Judge の画面の写真で確認した（一覧の表示「December 21, 2026 (1.0)」、Working paper、Open、ORCID の印）。

- DOI：`10.5281/zenodo.25486443`（全版共通の DOI は `10.5281/zenodo.25486442`、プレビューの表示による）
- 表題：GeoEnclosure Experimental Mathematics 6-6: In the Quantum-Corrected Model, Damping at the Outer Unstable Light Ring Is Slower than Schwarzschild over the Whole Parameter Domain — Signs of Oscillation, Damping and Their Ratio Examined on 4,096 Cells per Model, Then Proved after Unsealing
- 公開日：2026-12-21。種別：Working paper、Open。ライセンス CC BY 4.0・MIT。言語 English。Keywords 16 語、Related works 9 行。
- 投稿票：`ZENODO_SUBMISSION_SHEET_EXPERIMENT_6_6_20261221.md`

## 公開したファイル

| ファイル | 大きさ | SHA-256 | MD5（プレビューと一致） |
|---|---|---|---|
| `GeoEnclosure_Experiment_6-6_EN.md` | 36,019 B | `22efee04efeb2888d1fe179b3bbe43334aa5f82e295a95043941707299895f6f` | `61ecb3deb117cc3b9f698ac779d84cae` |
| `GeoEnclosure_Experiment_6-6_package_v1.0.zip` | 5,579,245 B | `24cb1dd55a203b38d4e8e87312d3872f60c85ba2ddd2add415b6d6a5f20ca9d7` | `27e47d361a5d88f37e479ed68b36cdeb` |
| `GeoEnclosure_Experiment_6-6_figures.zip` | 244,500 B | `5bb6a236e35ed1328b2bbdc8a8fef767c8a41440faeb1c738c5fa4d32e03c759` | `28eff0f838c9fa4f5d5135e0f38cce31` |

## 監査が確かめたこと・確かめていないこと

- **確かめた：** プレビューの写真で次を確かめた。
  - 3 ファイルの名前と MD5、表題、著者と ORCID
  - Description、関連資料 9 行、キーワード 16 語、ライセンス 2 つ
  - 種別、言語、版、DOI
  - 公開後の一覧で、公開日と版
- **確かめていない（研究 PC に頼む）：** API の値、3 ファイルの取り直し、一式の zip の中の照合、DOI の解決。一式の zip の中は 97 ファイル、SHA256SUMS は 96 行のはず。確かめには `zenodo_check_6_6_20261221.py`（6-4・6-5 と同じ確かめ、IPv4 だけ）を使う。
