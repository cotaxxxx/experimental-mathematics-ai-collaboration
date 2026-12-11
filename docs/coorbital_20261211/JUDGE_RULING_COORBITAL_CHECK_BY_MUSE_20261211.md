# Judge 裁定：第 1 題（共軌道 N = 6、答え合わせ N = 4）の検算の束を、Claude Code の代わりに Muse に頼む

- 日時：2026-12-11 09:55〜10:0x（JST）、Judge（古田勝士）。Judge の言葉：「codeが13日16時まで使えないので、Museに代役依頼します」。範囲と登録の仕方は、ボタンで「N=6とN=4を一束（推奨）」「Dig が段ごとに登録（推奨）」。記録：Claude（監査、記録の中では chat）。時刻はこの記録を加えた commit を正とする。

## 決定

1. **検算の束の作り手を Claude Code から Muse（Meta の Muse Spark）に替える。** Claude Code の利用制限が 12-13 16:00 JST まで続くため。
   - Claude Code 宛ての依頼書 `REQUEST_CLAUDE_CODE_COORBITAL_N6_CHECK_20261211.md` は使わない（記録として残す）。
   - 会社の違う AI なので、正の束（Astra＝ChatGPT）からの独立は強くなる。
2. **範囲：N = 6 と N = 4 を一つの束で。** 同じ模型・同じコードで、N = 4（答えが既知：Albouy & Fu 2009、3 類）は Muse のコードの答え合わせ、N = 6 が本題。
3. **登録：Muse は GitHub を直接扱わない。** 手順は次のとおり。
   - 依頼書は全文を貼れる形にする（`REQUEST_MUSE_COORBITAL_CHECK_20261211.md`）。
   - Muse が返した文面とファイルを、Dig が段ごとに別々の commit で登録する。枝は GeoEnclosure `muse/coorbital-check-20261211`、置き場所は `examples/coorbital-check/`。段の順は、文献 → 計画・導出・固定入力 → コード・手順 → 人工の試しの原票 → 入口の原票。
   - Muse の文面は書き換えない。Dig が足すのは登録の記録（受け取った日時、どの返答か）だけ。
4. **作業機の代わり。** Muse が自分でコードを動かせない場合、人工の試しと入口の確認は、Dig が研究 PC でそれぞれ一度だけ流す。結果をそのまま登録し、監査の後に本番の承認を出す。
   - 人工の試しで誤りが出た場合は、直す前の版を残し、何を見て直したかを Muse が書く（決まりどおり）。
   - 入口は一度だけ。
5. **独立。** Muse には次を見せない。正の束（`astra/coorbital-n6-*`、`astra/coorbital-n4-*`）、その結果（`dig/coorbital-*`）、監査の `chat_checks/` と監査記録、実行の裁定。Judge は Muse にこれらの数字を伝えない。
6. **パッケージ。** Python 3.10 以降の標準ライブラリと mpmath・NumPy だけを使う（研究 PC に入っているもの）。新しい導入はしない。
7. **査読の重なり。** Muse はこの題の束の作り手になるので、第 1 題の短報の外部査読は Muse 以外に頼む。誰に頼むかは短報のときに Judge が決める。
