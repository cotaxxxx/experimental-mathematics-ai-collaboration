# 記録：6-1 検算の束（Muse 版 1）の zip の中身のハッシュ（研究 PC、2026-12-19 20:05 JST 受領）

依頼 `REQUEST_DIG_6_1_CHECK_ZIP_MEMBERS_20261219.md`。研究 PC は zip を展開せず、中のコードも流さずに、ハッシュだけを出した（PID 491009）。

```text
b2c14755f8642ff2655a61c7ad179ac1507d886c520fb93c5a4fc7269f3d0ed8 16966 /home/daybreak/ダウンロード/quantum-bh-6-1-check-20261218.zip
08c2b2faacbfb64e532b36d35d17496577b78407ca5ea766515c62da7c902244 9783 quantum-bh-6-1-check/DESIGN.md
d27cea6c9a962806723d9229cb3f00ed1528991d6ad5737b321fc035a282a779 16791 quantum-bh-6-1-check/solver.py
3a2b7f2c749e67dcc67b29f35eaab1ce86e013473417ec2aadff759f945b9335 7244 quantum-bh-6-1-check/tests.py
45607042ee8454c3b622dcd62de1a2a830a2a95eefd093e9b2c7e0de37b3015c 711 quantum-bh-6-1-check/trial_main.csv
4eed332b8f689b21be2317bdf1374e414640510eb28a2567804491080b5570f3 711 quantum-bh-6-1-check/trial_check.csv
a26bf6f27f77182948229400a2993c77d59c1483b0e35238331680888b977f1f 3152 quantum-bh-6-1-check/README.md
d3e145c39d22409923f4bd120a7ed64bf19436570a6bbb5089d73fade940fcc7 1339 quantum-bh-6-1-check/TRIAL.md
a1b1237ef8792fb6b1fa560040fd6652ded2c1b7605667f786afbee651292944 541 quantum-bh-6-1-check/SHA256SUMS.txt
```

- **zip：** 1 行目は、監査の記録（`CHAT_AUDIT_MUSE_EXPERIMENT_6_1_CHECK_V1_20261218.md`）と本番の依頼の b2c14755…・16,966 B と一致した。本番で使った zip そのものである。
- **中身：** Judge が会話に添付した 8 本（zip は添付できないため、中身を個別に渡した）は、監査が計算したハッシュがすべて上の 2〜9 行目と一致した。
- **一式への入れ方：** zip そのものは監査の手元にないので、一式には中身の 8 本を zip の中と同じ並び（`check/muse_6_1_check_v1/quantum-bh-6-1-check/`）で入れ、この記録を添える。
