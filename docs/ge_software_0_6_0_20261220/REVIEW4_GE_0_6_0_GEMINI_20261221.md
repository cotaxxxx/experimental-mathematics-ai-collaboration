残りの項目（ルールと証人、観測式演算、後方互換性、文書）の精読を完了しました。前回分と合わせた GeoEnclosure 0.6.0（commit 415b7d0）の最終査読報告 を以下にまとめます。
1. 各領域の点検結果
 * 覆い（Covers：ledger.py L766–1025）
   * cover_structure・_exact_end・check_cover において、誤った根の個数を通す健全性の穴（High）は見つかりませんでした。
   * ROOT 窓の範囲包含（w_lo >= s_hi かつ w_hi <= e_lo）、覆い全体の被覆（first_lo <= s_lo かつ last_hi >= e_hi）、start = "0+" での NEAR_ZERO 限定、end = "oo" での TAIL 限定、cuts の狭義単調性、状態文字列（DIV_ZERO 等）の確実な拒否はいずれも健全です。
   * leaf.cover が [null, ...]（全走査が None）の主張葉でも check.py L205 の covered が 1 増える挙動はありますが、counts を持つ規則は check_rules L606 で pieces is not None を要求するため、主張の健全性には影響しません。
 * ルールと証人（ledger.py L247–260, L525–611、check.py L197–217、cover.py L131–139）
   * Problem.__post_init__ の証人ピン留め検査（counts を持つ規則について、走査の式が参照する証人が規則の素の要求に名指しされていること）は ANY を除外して正しく実装されています。名指しされた要求が実際にその証人を意味どおりに縛っているかは台帳外の確認事項であり、LEDGER_FORMAT.md §10 に明記されています。
   * rule_uses_witness は counts != "なし"、素の要求、または「全メンバーが証人を参照する ANY」のみを True としており、CheckReport の ruled_with_witness / ruled_without_witness および cover.run の警告条件と一致しています。
 * 観測式演算（_probes.py、poly.py、enclose.py）
   * poly_mv（poly.enclose の点高速経路 lo == hi を含む）、clip_ok（片方が状態のとき他方を残し、両方状態なら左を返す）、split（2 <= n <= 8、n**dim <= 512、入れ子禁止、軸 0 が最外周、最初の状態で即返却、証人と var は分割しない）はいずれも LEDGER_FORMAT.md §10 の端点単位の定義と厳密に一致しています。
   * poly.near_zero・poly.tail・poly.enclose_split、および enclose.fraction・enclose.exact に問題はありません。
 * 互換性（check.py、ledger.py、_probes.py）
   * check.py の _FORMATS と _read_header、および ledger.validate により、Format 0.1–0.4 で Format 0.5 の機能（scans、undecided_codes、ANY、counts、poly_mv、clip_ok、split、var、cover）はすべて構造検証段階で拒否されます。Format 0.3 / 0.4 の読み書きも既存の規約どおり維持されています。
 * 文書（LEDGER_FORMAT.md、API.md、README.md）
   * コードの検証範囲を超える主張（overclaim）はありませんでした。一方で、旧版の記述が残っている軽微な箇所（Low）が 2 点見つかりました。
2. 所見表
| # | ファイル・箇所 | 重大度 | 内容（根拠） | 修正案 |
|---|---|---|---|---|
| 1 | LEDGER_FORMAT.md §3（Header の冒頭文とバージョン対応表） | Low | 「Package 0.5.0 writes format 0.3, or format 0.4 … A reader must accept all eight pairs below」と 0.5.0 時点の 8 組のまま残っており、0.6.0 の 3 組（geoenclosure/0.5 + 0.6.0、0.4 + 0.6.0、0.3 + 0.6.0）が表にない（API.md §7 と check.py L13–19 は 11 組に更新済み）。 | §3 の冒頭文を 0.6.0 / Format 0.5 に更新し、表に 0.6.0 の 3 行を追加して 11 組に揃える。 |
| 2 | README.md（「Start with a self-test」節） | Low | 「The 68 self-tests exercise the package…」と 0.4.0 時点の件数のままになっている（0.6.0 の実装と CHANGELOG.md では 93 件）。 | 68 を 93 に更新する。 |
3. 実行した範囲と精読のみの範囲
 * 実行したこと：
   * 配布された 4 ファイルの SHA-256 照合（すべて一致）。
   * Python 3.10.16、python3 -I（隔離モード・ネットワークなし）にて geoenclosure.selftest --backend stdlib を実行し、93 件すべて合格（FAILURES 0）を確認。
 * 精読のみ（未実行）：
   * arb バックエンドでの selftest および fuzz_ge_0_6_0_cover.py（本環境に python-flint 未導入のため未実行）。
   * 精読対象：REQUEST_REVIEW_GE_0_6_0_GEMINI_20261221.md、DESIGN_GE_0_6_0_20261220.md、RECORD_GE_0_6_0_REVIEW_FIXES_20261220.md、geoenclosure-0.6.0-vs-0.5.0.diff、LEDGER_FORMAT.md（特に §3・§10）、API.md、README.md、CHANGELOG.md、geoenclosure/ledger.py、check.py、cover.py、_probes.py、poly.py、enclose.py、roots1d.py。
最終判定
ACCEPT
健全性の穴（High）および仕様・検査の欠落（Medium）は 0 件です。上記 2 件は文書内の旧バージョン表記の残り（Low）のみであり、GeoEnclosure software 1.1 公開に向けた 0.6.0 のコードおよび Format 0.5 仕様は受け入れ可能です。
