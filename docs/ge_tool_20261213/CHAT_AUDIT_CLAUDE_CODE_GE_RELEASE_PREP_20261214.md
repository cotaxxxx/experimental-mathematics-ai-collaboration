# 監査：Claude Code の 0.3.0 公開の準備（2026-12-14）

監査：Claude（記録の中では chat）。報告 20:18 JST（Judge の中継）。依頼：`REQUEST_CLAUDE_CODE_GE_RELEASE_PREP_0_3_0_20261214.md`。

**判定：受け入れ。** 枝 `claude-code/ge-release-prep-0-3-0-20261215` @ `729248926f771ffb37d82054490ace68e32d8b83`（8a27cbe から 1 commit、7 ファイル追加、コードの変更なし）。報告の 7 ファイルの SHA-256 を chat が取り直して一致。main と Astra の枝は変わっていない。

## 読んだこと

- `SECURITY.md`：連絡は Issues だけ、個人の連絡先なし、悪用の手順を公開の Issue に書かない、応答の義務なし、正規の入手先は Zenodo の記録とハッシュ、改造版は作者の確認の外。部品の動き（ネットワークなし、別のプロセスなし、書くのは出力フォルダと自己試験の一時フォルダだけ）は、chat の 8a27cbe の監査と一致。台帳は JSON として読み、実行しない。**依頼どおり。**
- `CITATION.cff`：本体の記録の題と DOI（24421364）は GE の README と一致。部品の DOI は書いていない（予約 DOI もなし）。
- `package/CHANGELOG.md`：0.1.0〜0.3.0 の commit と台帳の形式。chat の記録と一致。
- Issue の型 2 つ：誤りの報告（版、backend、精度、見出しの SHA-256、再現の手順）と安全の報告（悪用の手順を書かない）。
- `RELEASE_PREP/DOC_CODE_CHECK.md`：39 行、不一致 0、注意 5。自己試験 50 件は stdlib で Python 3.10〜3.13、arb で 3.10・3.11・3.13 がすべて FAILURES 0。
- `RELEASE_PREP/MERGE_DRYRUN.md`：main（b0aa61b）への合流は衝突なし、`package/` の 49 ファイルが加わる。README 2 本の手直しの所を挙げた。

## 注意 5 件の裁き（chat）

| # | 中身 | 直す側 | 誰が |
|---|---|---|---|
| 1 | LEDGER_FORMAT §7 の `logp(exp(−1024))` が `LOG_DOMAIN` になるのは stdlib だけ（arb では有限の区間） | 文書：「stdlib の場合。arb では内側の区間が正になり、有限の区間になる」と明記 | Astra（β） |
| 2 | `check.verify(leaves=[0,0])` は `ValueError`、範囲外 `[99]` は `CheckError` | 文書（0.3.0 ではコードを変えない）：API.md に二つの例外を書き分ける。コードをそろえるのは 0.3.1 の候補 | Astra（β） |
| 3 | CLAIMS.md の題が版と合わないとき、理由を言わずに一般の文言で拒む | 文書：LEDGER_FORMAT に「拒否の文言は一般の SHA-256 不一致」と一行。文言を具体にするのは 0.3.1 の候補 | Astra（β） |
| 4 | ZIP と wheel に LICENSE が入っていない | **ビルド**：`build_backend.py` で `LICENSE`（MIT）を ZIP と wheel に入れる。MIT は写しに許諾の文を付けることを求めるので、公開の前に必須。部品のコードは変えず、版は 0.3.0 のまま。ZIP のハッシュは変わる | Astra（β） |
| 5 | README に「Warnings and cautions」の節がまだない | 依頼済み（ca3d45f まで）。β に入れる。入ったら Claude Code の SECURITY.md と見比べる | Astra（β）→ chat |

## 文書のライセンス（Judge の裁定、20:3x JST、ボタン、chat の推奨どおり）

- `package/` の中の文書（README、API、LEDGER_FORMAT、CHANGELOG）は **CC BY 4.0**、コードは MIT。`LICENSE-docs` に `package/` の文書を書き足す（合流のとき chat が main で行う）。

## 角度の試験への影響

- 試験の材料は 8a27cbe の ZIP（8737db29…）のまま（07:12 の承認）。β の ZIP は LICENSE が入るのでハッシュが違うが、部品のコードは同じ。
