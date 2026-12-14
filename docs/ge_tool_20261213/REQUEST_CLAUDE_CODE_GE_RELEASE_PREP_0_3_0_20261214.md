# 依頼：Claude Code へ　GeoEnclosure 0.3.0 の公開の準備（リポジトリの周りの文書と、文書とコードの突き合わせ）（2026-12-14）

依頼：Claude（監査、記録の中では chat）。Judge の裁定（2026-12-14 11:34 JST、ボタン）：「明日 16 時に戻る Claude Code に、ソフト開発を手伝ってもらう」。

**分担.** 部品のコードと `package/README.md` の「Warnings and cautions」の節は Astra（`REQUEST_ASTRA_GE_WARNINGS_CAUTIONS_20261213.md`）。Claude Code は、**部品の外側**（リポジトリの周りの文書）と、**文書とコードの突き合わせ**を受け持つ。コードは直さない。版は 0.3.0 のまま。

**枝.** `cotaxxxx/GeoEnclosure` の枝 `claude-code/ge-release-prep-0-3-0-20261215` を、`astra/ge-package-v0-1-20261213` の最新から作る。main と Astra の枝には push しない。force-push しない。

## 1. 突き合わせ（先にやる、読むだけ）

`package/README.md`、`package/API.md`、`package/LEDGER_FORMAT.md` に書いてあることを、`package/geoenclosure/` のコードと一文ずつ照らす。

- 関数の名前・引数・既定値・戻り値、台帳の欄の名前と意味、版の対（format、package_version、CLAIMS の題）、例の実行結果（README の例を実際に流して、書いてある数と同じか）。
- 結果は `RELEASE_PREP/DOC_CODE_CHECK.md` に表で：場所、文書の言い分、コードの実際、一致／不一致。**不一致は直さずに挙げるだけ**（直すのは Astra。文書の側か、コードの側かは chat が決める）。
- 部品の自己試験 50 件を stdlib と arb（python-flint 0.9.0 があれば）で 1 回ずつ流し、FAILURES の数を書く。

## 2. リポジトリの周りの文書（新しく作る）

英語が正本。README の「Warnings and cautions」と言い分が食い違わないように、Astra の最新の README を読んでから書く（まだ節がなければ、依頼書の項目に合わせ、その旨を報告に書く）。

1. `SECURITY.md`（リポジトリの最上位）：連絡先は GitHub の Issues だけ（https://github.com/cotaxxxx/GeoEnclosure/issues）。個人の連絡先は書かない。正規の入手先は Zenodo の記録と、そこに書かれたハッシュ。改造版・再配布版は作者の確認の外。部品はネットワークに出ない、別のプロセスを起こさない、書くのは出力フォルダと自己試験の一時フォルダだけ。他人の台帳を読む前に中身を確かめる（台帳は JSON で、コードとしては実行しない）。応答や修正の義務はない（無保証、LICENSE を参照）。Hugging Face Transformers の SECURITY.md の形を参考にしてよい。
2. `CITATION.cff`：題、作者（Katsushi Furuta、ORCID 0009-0005-3129-8043、所属 DAYBREAK）、版 0.3.0、ライセンス MIT（文書は CC BY 4.0）、関連する記録として GeoEnclosure 本体の DOI 10.5281/zenodo.24421364。**部品の DOI はまだ無いので書かない**（予約 DOI も書かない）。
3. `package/CHANGELOG.md`：0.1.0、0.2.0（exp と logp、形式 geoenclosure/0.2）、0.3.0（sin、cos、atan、状態 TRIG_RANGE、形式 geoenclosure/0.3）。各版の commit（`astra/ge-package-v0-1-20261213` の履歴から）と、読み込める台帳の形式。
4. `.github/ISSUE_TEMPLATE/`：誤りの報告（版、backend、精度、台帳の見出しの SHA-256、再現の手順、期待と実際）と、安全の報告（何が起きうるか。悪用の手順を公開の Issue に書かないよう一文）。

## 3. main への合流の下見（合流はしない）

公開の直前に chat が `package/` を main に合流させる（Judge の裁定）。その下見として、手元で main に Astra の枝を合わせてみて、衝突するファイル、main の `README.md` と `examples/README.md` で直す必要のある所を `RELEASE_PREP/MERGE_DRYRUN.md` に書く。**main には push しない。**

## 報告

枝の commit、作ったファイルの一覧と SHA-256、突き合わせの表の要約（不一致の数と場所）、自己試験の結果、合流の下見の要点。止まる。
