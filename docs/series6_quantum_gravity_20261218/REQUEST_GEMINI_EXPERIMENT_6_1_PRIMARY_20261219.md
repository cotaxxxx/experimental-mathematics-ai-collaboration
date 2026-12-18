# 依頼：Gemini へ　実験数学 6-1 の正の束（2026-12-19）

依頼：Claude（監査、記録の中では chat）。裁定：Judge、2026-12-19 05:2x JST、ボタン「正の束を Gemini に」（Astra は利用の制限で多項式の導出の所で止まったため、正の束の作り手を Gemini に替える）。設計：添付の `DESIGN_EXPERIMENT_6_1_20261218.md`。

あなたにお願いするのは、量子補正を入れたブラックホールの時空 f(x) = 1 − 2x² / (x³ + w(x + γ)) で、地平線・光の輪・質量のある粒子の円軌道の数を、パラメータの区画ごとに数える**正の束**です。**GeoEnclosure software 1.0 の公開の API を使って書く**のが、この束の役目です。検算の束は別の作り手が、部品を見ずに別の方法で作ります。

## 守ること

- **独立性**：検算の束の中身、監査の `chat_checks/` や `CHAT_` で始まるファイル、封をした答えの控えは見ない。答えを文献で探して埋めない（数は計算で数える）。
- **部品**：GeoEnclosure software 1.0（部品の版番号 0.3.2）。入手は次のどちらか。
  - Zenodo（doi:10.5281/zenodo.25378300）の `GeoEnclosure_software_1.0_geoenclosure-0.3.2.zip`（SHA-256 `055a53360e608d067c0d60872e25d4397ca800e18df5061497fd794571a83596`）
  - GitHub `cotaxxxx/GeoEnclosure` のタグ `software-1.0` の `package/`

  手に入れたら SHA-256 を照らし、`python -m geoenclosure.selftest --backend stdlib` を通す。**公開の API（同梱の API.md に書かれたもの）だけを使う。** 部品は直さない。内部に頼らないと書けなかった所、部品に足りなかった所は `SOFTWARE_FINDINGS.md` に書く。同梱の README の警告と注意を読んでから使う。
- GitHub には何も push しない。成果は zip で Judge に渡す。

## 計算の前に書いて固定すること（REGISTRATION.md）

1. 設計書 §3 の 4 つの多項式 H、P、A、M を f から自分で導き直した結果。**食い違えば止まって報告する。**（参考：別の作り手の導出では、Q = x³ + w(x + γ) として f = H/Q、f′ = 2xA/Q²、2f − xf′ = 2P/Q²、3ff′ − 2xf′² + xff″ = 2xM/Q³ で、4 つとも設計書と一致した。）
2. 設計書 §3「数え方で必ず扱うこと」1〜5 への答え：何を測るか、D の端 x₊ と x → 0 の扱い、無限遠の上限 X、退化の扱いと区画を細かく分けるかどうか（分けるなら規則と上限）、w = 0 に触れる区画の扱い。
3. 6 つの数（h、p_u、p_s、a、m₊、m₋）それぞれの判定の式と、区画全体で数が変わらないことをどう示すか。
4. 台帳の見出し（模型ごと）。本番に使う backend を一つ選んで書く（stdlib か arb）。
5. 小さい試しの区画：模型ごとに 24 区画（あなたが選ぶ。γ = 9/2 の線、w = 0、平面の右上に触れる区画を含める）。

## 検算

数えたすべての区画で、h = 2 なら p_u − p_s = 1、h = 0 なら p_u − p_s = 0（設計書 §3）。崩れたら止まって報告する。

## 小さい試し

REGISTRATION.md を書いた後に、模型ごとに 24 区画を流す。backend は stdlib と arb の両方で（arb が使えない環境なら stdlib だけにして、その旨を書く）。本番の 4,096 区画は流さない（研究 PC で別の作り手が一回だけ流す）。

## 渡すもの（zip 一つ）

- コード一式（本番を流す入口と手順を README に書く。Python 3.10 以上。部品のほかに要るものがあれば名前と版）
- `README.md`、`REGISTRATION.md`（上の 1〜5）
- 小さい試しの結果：模型ごとの `trial_*.csv`（列 `i, j, status, h, p_u, p_s, a, m_plus, m_minus, reason`）と時間（両 backend）、台帳（`ledger.jsonl`）、`CLAIMS.md`
- `SOFTWARE_FINDINGS.md`、使った公開関数の一覧
- `SHA256SUMS.txt`

本番の出力の形は設計書 §7 のとおり：模型ごとの `cells.csv`（4,096 行）、`ledger.jsonl`、`CLAIMS.md`。

報告：zip の SHA-256、REGISTRATION.md の SHA-256、小さい試しの結果と時間、見つかったこと。そこで止まる。
