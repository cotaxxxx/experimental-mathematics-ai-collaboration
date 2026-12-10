# Judge 裁定：実例 4（ロッシュ・ローブ）結果の採用

- 日付：2026-12-10。裁定者：Judge（古田勝士）。記録：chat（Claude）。ボタン「両方採用、短報へ」。
- 監査：`CHAT_AUDIT_ROCHE_LOBE_RESULTS_f706bb2_7503d41.md`（96f6871）。

## 裁定

1. 正の束の結果（GeoEnclosure `dig/roche-lobe-primary-result-20261210` @ f706bb26cf373ed861a864e2024396b8bac2de1c）を記録のとおり採用する。
   - 場合 W：`ge` COVERED（572 回）、`ge-r1` COVERED（2,816 回）、`naive` BUDGET（67,108,864 回、帯の外の 6.8 × 10⁻⁸ が未決）、`naive-r1` BUDGET（同、1.5 × 10⁻⁷）。
   - 場合 M：`ge` COVERED（1,382 回）、`ge-r1` COVERED（6,277 回）、`naive` UNRESOLVED（365,170 回、深さの上限の葉 12）、`naive-r1` COVERED（816,084 回）。
2. 検算の束の結果（`dig/roche-lobe-check-result-20261210` @ 7503d419e4c7f0d11b01e5a69e94559de8725d74）を記録のとおり採用する。solver COVERED（18 回）、reader VERIFIED（26 回）。
3. 研究 PC で二つの束が重なって動いた逸脱は、結果には影響しないものとして採用し、短報の逸脱の節に書く。
4. 証拠の格は DIAGNOSTIC_ONLY のまま。短報の下書きを始める。Muse の導出の査読は返り次第反映する。
5. 両方の束が採用されたので、作り手の独立性の制約はここで解く。
6. 短報に必ず書くこと：監査 96f6871 の「読み方」1〜5（表は紙で証明済み、W の差は端まで届くか、M の差は回数の比、修正 1 の理由が実際の問題でも現れたこと、検算の回数の意味）。
