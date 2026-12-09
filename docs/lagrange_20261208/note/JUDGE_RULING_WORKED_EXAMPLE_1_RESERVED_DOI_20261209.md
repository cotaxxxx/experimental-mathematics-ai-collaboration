# Judge 裁定：実例 1（ラグランジュ点）は確定版を変えずに登録する（2026-12-09）

記録：Claude（通常監査）。Judge（古田勝士）がボタンで決めた（選択「そのまま上げる」）。時刻はこの記録を加えた commit を正とする。

- 予約された DOI：`10.5281/zenodo.25006930`（Zenodo の下書きの画面で chat が確認。公開日の欄は 2026-12-09、ファイルは 0 件の状態）。
- 裁定：予約した DOI を短報と zip の中には書き入れない。確定版の三つ（投稿票 `873552f` の SHA-256）をそのまま上げる。
- 理由：確定版は Judge の通読済みで、ハッシュも記録済み。DOI は Zenodo の登録ページに出る。
- 公開後：DOI を GeoEnclosure の `examples/README.md` と、このリポジトリの記録に書き戻す（投稿票の 6 番）。短報そのものは変えない。

上げるファイルと SHA-256：

```
f9e570e017273a12762aacd43e793ca5ea084102554f9bc0a6a06d37eeefaa96  GeoEnclosure_Worked_Example_1_package_v1.0.zip
86716b00962f96c9f2e166660c6cec12581e1ed47f555db219292eb4a20063ea  GeoEnclosure_Worked_Example_1_EN.md
ef6f29657bc51f0566e998692bdb4b364f7e5eed8d77456f1b139a061e697643  GeoEnclosure_Worked_Example_1_JA.md
```

chat はこの会話で短報二つのハッシュを確かめた。zip は別の会話で渡したもので、この会話では確かめていない。
