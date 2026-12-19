# 封：実験数学 6-2 の答えの控え（2026-12-19）

記録：Claude（監査、記録の中では chat）。設計 `CHAT_DRAFT_DESIGN_EXPERIMENT_6_2_20261219.md`（下書き 1、Judge 承認 10:0x JST）§1.2。

- **作り方：** 答え合わせの模型（DEP の摂動近似、N_V = 12）の区画ごとの答えを、正確な有理数の計算で作った。π は有理数の上下界で挟んでいる。
- **封：** 中身と内訳の数は、両方の本番が終わるまで書かない。控えと作った台本はリポジトリに入れず、Judge にだけ預ける（作り手には渡さない）。
- **控えと台本のハッシュ：**
  - `ANSWER_KEY_6_2_CHECK_MODEL.csv` SHA-256 `4509fa0132000492e3eb497fc95d73ecdef2308620771db98a867fd3be3b130f`
  - `make_answer_key_6_2.py` SHA-256 `7dc19ed1fb19678b703dc68419e2a74badb90dcade5958fc929ba631f47eb660`
  - 二つをまとめた `SEALED_6_2_answer_key.zip` SHA-256 `a4b0d9d5f45d82e9291aeb0c652c3be7731f35c20a0481fb1e701e821415396c`
- **突き合わせの台本：** `chat_checks/compare_6_2.py` SHA-256 `5bf6fc830c6c5c5c7d56dd0dd1f2d1098c18dc29033694e8080ed411aa6e8b89`。この commit で入れる（どちらの本番の結果も受け取る前）。
- **開ける時期：** 監査は、両方の本番が終わるまで控えを開けない。小さい試しの結果と控えを照らす予定もない。
- **監査の写し：** 本題の式は `chat_checks/dep_transcription_6_2.py` に写し、論文の表の 6 点と照らした。作り手には「見ずに自分で写す」と依頼する。
