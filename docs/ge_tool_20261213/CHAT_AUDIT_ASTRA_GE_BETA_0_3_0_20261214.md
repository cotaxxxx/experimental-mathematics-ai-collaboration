# 監査：Astra の GeoEnclosure 0.3.0 β 版（2026-12-14）

監査：Claude（記録の中では chat）。報告 20:37 JST（Judge の中継）。依頼：`REQUEST_ASTRA_GE_WARNINGS_CAUTIONS_20261213.md`（本体と追記 1〜7）。

**判定：受け入れ。β 版は `astra/ge-package-v0-1-20261213` @ `b7445206e534aeaeeff3de729df30db742ed0607` で固まる。4-1 の正の束はこの commit を使う。**

## 変わったもの（8a27cbe → b744520、1 commit）

- `package/README.md`、`package/API.md`、`package/LEDGER_FORMAT.md`、`package/build_backend.py` の 4 本だけ。`geoenclosure/*.py`（部品のコード）は変わっていない（chat が差分で確認）。版 0.3.0、台帳の形式 geoenclosure/0.3 のまま。
- ZIP `geoenclosure-0.3.0.zip` SHA-256 `e3815b2b58f729a8afb521c90bfee69e47622a77b72f54b29908f75dcb47a573`、wheel `geoenclosure-0.3.0-py3-none-any.whl` SHA-256 `c232f421abb85c5fd7f3409330c38fbcfae6e2e487fb1cf3fd72463bf0cc7738`（Astra の報告。再ビルドで一致と報告。研究 PC での取り直しは Dig に依頼する）。
- 自己試験：Python 3.11〜3.13 × stdlib・arb × ソース・ZIP・wheel・導入後の 24 通りがすべて FAILURES 0、終了 0（Astra の報告）。

## 読んだこと

- **警告 14 項目・注意 7 項目**：依頼の項目（DIAGNOSTIC_ONLY、縮約の両方向、三区分をそろえて報告、未決を閉じない、区画をまたいで根の数を足さない、計算の前に見出しと分類器を commit、記録どおりの環境でだけ読み直す、「GeoEnclosure 認定」は存在しない、見出しから読む、他人のコードは隔離して読む、正規の入手先と Zenodo のハッシュ、部品はネットワークに出ない・別のプログラムを起こさない・文字列をコードとして評価しない・書くのは出力フォルダと自己試験の一時フォルダだけ、版と DOI の固定、無保証）がそろっている。
- **用途と用途外**：証明・認定として示さない、AI の答えに権威を与えるのに使わない、安全・人命・お金の判断のただ一つの根拠にしない。
- **入手と確かめ、連絡、ライセンス**：連絡は GitHub の Issues だけ、応答の義務なし。コードは MIT、`package/` の文書は CC BY 4.0（Judge 裁定 20:3x）。改造版は名前か版の印を変えるようお願い（任意）。
- **Claude Code の SECURITY.md と食い違いがないか**：連絡先、正規の入手先、部品の動き、台帳を実行しないこと、無保証 — 食い違いなし。README の警告 12 は「文字列をコードとして評価しない」を足していて、SECURITY.md より詳しいだけ。
- **Zenodo の記述**：README は「公開後の修正は限られた範囲で認められる」と書き、Zenodo の公開時のハッシュを手元に控えるよう勧める。chat が Zenodo のヘルプ（Manage files）で確かめた：公開から 30 日以内はファイルを直せる（直しの下書きは公開から 45 日以内に公開）、30 日を過ぎると著作権侵害や個人情報の露出のような正当な理由がある場合だけ。README の書き方は正しい。
- **追記 7 の 1〜3**：LEDGER_FORMAT §7 の stdlib と arb の違い（arb は FLINT 3.6.0 で [−1280, −832]）、API.md の `ValueError` と `CheckError` の書き分け、LEDGER_FORMAT §8 の一般の拒否文言、いずれも入った。
- **追記 7 の 4（LICENSE）**：ZIP の根元と wheel の `dist-info/licenses/LICENSE` に MIT の全文。METADATA は 2.4 で `License-Expression: MIT`、`License-File: LICENSE`。
- chat は Astra のコード（build_backend.py を含む）を流していない。

## 残り

1. Dig：研究 PC で b744520 から ZIP と wheel を作り直してハッシュを照らし、自己試験を流す（依頼を出す）。
2. `package/CHANGELOG.md` は Claude Code の枝にある。合流のときに一緒に入れる。合流の下見は 8a27cbe に対して行ったので、合流の前に b744520 でもう一度確かめる。
3. 角度の試験の材料は 8a27cbe の ZIP（8737db29…）のまま（07:12 の承認）。コードは β と同じ。
