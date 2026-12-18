# 封：実験数学 6-1 の答えの控え（2026-12-18）

記録：Claude（監査、記録の中では chat）。設計 §6。

- 答え合わせの模型（γ = 0）の区画ごとの答えを、判別式と終結式の根（w の代数的な数）から正確な計算で作り、封をした。**中身と内訳の数は、両方の本番が終わるまで書かない。** 控えと作った台本はリポジトリに入れず、Judge にだけ預ける（作り手には渡さない）。
- `ANSWER_KEY_6_1_CHECK_MODEL.csv` SHA-256 `c4b394bcc3c60fd942c5a78bd677e3b4bf31809f2fdd2433b045449e8209c4d1`
- `make_answer_key_6_1.py` SHA-256 `1a8f6f6a7a2e522ff8e14caf354b48abeee1d516940019ee202acc3a3b7f44fb`
- 二つをまとめた `SEALED_6_1_answer_key.zip` SHA-256 `47b5ed32057a0c00071cadcd2b63f35d21774c38a312ab6215786bc838a2ff8b`
- 突き合わせの台本 `chat_checks/compare_6_1.py` SHA-256 `2f3a1aaf958c57630749f32c6d10541c6fe0bb5d94076df119f4c306d98589ae`（この commit で入れる。どちらの本番の結果も受け取る前）。
- 監査は、両方の本番が終わるまで控えを開けない。小さい試しの結果と控えを照らす予定もない。
