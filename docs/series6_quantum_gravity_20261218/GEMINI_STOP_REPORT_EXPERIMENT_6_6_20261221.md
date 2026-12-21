停止報告（復元照合・実行環境の確認）
依頼書・バンドル冒頭の指示「一つでも合わなければ止まって報告してください」に従い、計算に進む前に 2 点の障害を報告します。
 * 添付ファイルが途中で切り詰められている
   gemini_6_6_primary_bundle.txt は geoenclosure-0.6.0/geoenclosure/selftest.py の途中（test_format_05_cover_rejects 内の gap[first]...）で途切れており、全 40 本のうち残りのファイル（selftest.py 後半、timing.py、pyproject.toml、prereg/*.jsonl 等）が欠落しています。そのため全 40 本の復元およびバイト数・SHA-256 照合が完了できません。
 * このセッションに Python 実行環境がない
   手元で Python を実行できないため、python -m geoenclosure.selftest --backend stdlib（93 件・FAILURES 0）の実行、小さい試し（本題 24 区画＋RN 24 区画）の計測、ledger.jsonl 生成、check.verify 実行、および zip の実 SHA-256 算出ができません。推測や手計算で実行結果・ハッシュを埋めることは行いません。
一方で、依頼書・設計書・API.md・LEDGER_FORMAT.md は全文受領できており、計算前に固定すべき独立導出（設計書 §8.1）と REGISTRATION.md の設計案までは実行なしで完結できます。以下を先に固定案として提示します（区画の計数は一切行っていません）。
設計書 §8.1：独立導出と照合（食い違いなし）
静的で球対称な時空 ds^2 = -f(x)\,dt^2 + f(x)^{-1}\,dx^2 + x^2\,d\Omega^2（M=1）において、模型 6-1 は


で与えられる（x > 0, w \ge 0, \gamma \ge 0 で N(x) > 0）。
1. 光の輪の多項式 P(x)
N'(x) = 3x^2 + w より x N' - 2N = x^3 - wx - 2\gamma w であり、


よって


展開すると


設計書 §2 の式と完全一致する。有効ポテンシャル V(x) = f(x)/x^2 は V'(x) = -2P(x)/(x^3 N(x)^2) を満たすため、単根 x_0 で P'(x_0) > 0 なら V の極大（不安定な光の輪）、P'(x_0) < 0 なら V の極小（安定な光の輪）である。
2. 角速度 \Omega_c と G_\Omega(x)
アイコナール極限の角速度は \Omega_c = \sqrt{f(x_c)}/x_c（Cardoso et al., Phys. Rev. D 79, 064016 (2009)）。


設計書 §2 と完全一致する。
3. リアプノフ指数 \lambda、K(x)、G_\lambda(x)
Cardoso et al. (2009) の静的球対称時空における光の輪の座標時間リアプノフ指数（動径ポテンシャル V_r(x) = E^2 - L^2 f(x)/x^2 に対し \lambda^2 = V_r''(x_c)/(2\dot{t}^2)、\dot{t} = E/f(x_c)、E^2/L^2 = f(x_c)/x_c^2）から、V(x) = f/x^2 について光の輪条件 x_c f'(x_c) = 2f(x_c) を用いると


ここで D_{\text{lyap}}(x) := 2f(x) - x^2 f''(x) とおく（定義域 D との記号重複を避けて区別する）。一般の質量関数表示 f(x) = 1 - 2m(x)/x を代入すると


模型 6-1 では m(x) = x^3/N(x) = 1 - w(x+\gamma)/N(x) より


よって D_{\text{lyap}} = 2(N^3 - 2x^3 K)/N^3、\lambda^2 = H(N^3 - 2x^3 K)/(x^2 N^4)、および


さらに Q = \Omega_c/(2\lambda) より Q^2 = 1/(2D_{\text{lyap}})。不安定な単根 x_c \in D では H(x_c) > 0, D_{\text{lyap}}(x_c) > 0 が成り立つため、\operatorname{sgn}(\Omega_c - \Omega_S) = \operatorname{sgn}(G_\Omega(x_c))、\operatorname{sgn}(\lambda - \lambda_S) = \operatorname{sgn}(G_\lambda(x_c))、\operatorname{sgn}(Q - 1/2) = \operatorname{sgn}(2 - D_{\text{lyap}}(x_c)) = \operatorname{sgn}(K(x_c)) となる。設計書 §2 の全式と完全一致する。
4. Schwarzschild・RN での照合
 * Schwarzschild（w=0）
   * H = x^2(x-2)、P = x^5(x-3) より x_+ = 2, x_c = 3。
   * N(3)=27, H(3)=9, K(3)=0 より G_\Omega(3) = 0, G_\lambda(3) = 0、\Omega_S = \lambda_S = 1/(3\sqrt{3})、Q_S = 1/2。
   * なお w=0 では G_\Omega(x) = -x^2(x-3)^2(x+6)、G_\lambda(x) = -x^{11}(x-3)^2(x+6) といずれも x=3 に二重根を持つ。そのため w が小さい区画では G_\lambda を因数形 27H(N^3-2x^3 K)-x^2 N^4 のまま評価すると 27HN^3 \approx x^2 N^4 の桁落ち（依存性誤差）が極めて大きくなる。展開した x の多項式にして poly_mv（必要なら split 併用）で評価するのが実装上の鍵になる。
 * Reissner–Nordström（f_{\text{RN}} = 1 - 2/x + w/x^2）
   * H_{\text{RN}}(x) = x^2 - 2x + w、P_{\text{RN}}(x) = x^2 - 3x + 2w（2f_{\text{RN}} - xf'_{\text{RN}} = 2P_{\text{RN}}/x^2）。
   * m_{\text{RN}}(x) = 1 - w/(2x) より 2 - D_{\text{lyap,RN}} = 4m' - 2xm'' = 4w/x^2（設計書 §2 と一致）。
   * G_{\Omega,\text{RN}}(x) = -x^4 + 27x^2 - 54x + 27w、G_{\lambda,\text{RN}}(x) = 27(x^2 - 2x + w)(x^2 - 2w) - x^6、K_{\text{RN}}(x) = w。
REGISTRATION.md 設計案（台帳 0.5・§8 の 2〜7）
台帳の見出し構造（format = ledger.FORMAT5）
GeoEnclosure 0.6.0 の「走査が参照する証人は規則の素の要求で名指し必須」という仕様を満たし、かつ [x_+, \mathrm{hi}(x_+)] の隙間に P の根が隠れないことを台帳単体で示す構成とする。
 * 証人（witnesses、計 6 枠。RN は 4 枠）
   * wit[0] (x_minus)：内側地平線（h=2 の小さい根の窓）
   * wit[1] (x_plus)：外側地平線 x_+（h=2 の大きい根の窓）
   * wit[2]..wit[4] (p_aux0..2)：D 内の x_c より小さい P の根の窓（m \ge 2 で昇順に使用）
   * wit[5] (x_c)：D 内の P の最も大きい根の窓（L=1 の全規則で固定スロット）
 * 走査（scans、3 本）
   * scan 0 (H)：H(x)、範囲 start="0+", end="oo"、roots=(0, 1)、ends は H の係数。全主張葉で覆いを残し、h \in \{0, 2\} を counts で示す。
   * scan 1 (P_pos)：P(x)、範囲 start="0+", end="oo"、roots=(2, 3, 4, 5)、ends は P の係数。h=0 の葉で使用（地平線証人を参照しない）。
   * scan 2 (P_ext)：P(x)、範囲 start=["hi", ["wit", 1]], end="oo"、roots=(2, 3, 4, 5)、ends は P の係数。h=2 の葉で使用。check_cover が全 ROOT 窓の左端 \ge \mathrm{hi}(x_+) を強制する。
 * 規則（rules）の素の要求（require）と counts
   * h=2 の葉（counts=[(0, 2), (2, m)]）：
     * wit[1] をピン留め：H(lo(wit[1])) < 0、H(hi(wit[1])) > 0、H'(wit[1]) > 0、lo(wit[1]) - hi(wit[0]) > 0（x_- と分離した最大の正の根）。
     * 隙間 [x_+, \mathrm{hi}(x_+)] の根不在：P(wit[1]) < 0（poly_mv で評価）。これにより x_+ \in \mathrm{wit}[1] から \mathrm{hi}(x_+) までの間に P の根が存在しないことが台帳から確定する。
     * x_c（wit[5]）が最大かつ不安定：P'(wit[5]) > 0、および m \ge 2 なら補助根との順序 lo(wit[5]) - hi(p_aux) > 0 と各補助根の P' 符号（P' < 0 の個数が t）。
     * 鳴り方の符号：G_Ω(wit[5])、G_λ(wit[5])、K(wit[5])（いずれも poly_mv）の各厳密符号。
   * h=0 の葉（counts=[(0, 0), (1, m)]）：
     * m=0（L=0）：counts=[(0, 0), (1, 0)]（ラベル例 h=0,L=0,t=0,sO=none,sL=none,sQ=none）。
     * m \ge 1（L=1）：x_c の最大性・P'(x_c) > 0・補助根の P' 符号・G_Ω, G_λ, K の各符号。
 * 未決の理由の語（undecided_codes）
   * U_EDGE_W0：w=0 線（Schwarzschild）を含み、三符号が 0 かつ h が跳ぶ区画（i=0）。
   * U_HORIZON_DEGEN：H の根分離・重根近傍・x_+ 窓上で P<0 を示せない区画。
   * U_LR_DEGEN：P の根分離・重根近傍・x_c と x_+ の接触を排除できない区画。
   * U_SIGN_ZERO：G_\Omega, G_\lambda, K の符号が 0 を跨ぐ（境界を含む）または細分化上限で決まらない区画。
 * 本番の backend：stdlib（研究 PC で Arb を併用する場合は別途 arb を登録）。
上界 X・細分化規則・端の扱い（§8.2〜§8.7）
 * 上界 X = 8（2 の冪で全区画一様）
   [0, 8/5] \times [0, 8] 全域で poly.tail 条件が成立する：H に対し 2/8 + 1.6/64 + 12.8/512 = 0.30 < 1、P に対し 3/8 + 3.2/64 + 24/512 + 2.56/4096 + 40.96/32768 + 163.84/262144 = 0.474375 < 1（RN も同様）。
 * 原点側 \varepsilon（NEAR_ZERO）
   w > 0 なら \gamma = 0 を含む j=0 行でも、H は c_0 = \gamma w \ge 0, c_1 = w > 0、P は c_0, c_1 \ge 0, c_2 = w^2 > 0 となるため、poly.near_zero が特別な分岐なしで (0, \varepsilon] の厳密な正符号を与える（\varepsilon = 2^{-k} を k = 1, 2, \dots, 40 で探索）。
 * 窓の縮小と区画の再分割上限
   * 1D 根分離：roots1d.isolate（max_depth=18, max_evals=8000）、窓縮小は roots1d.shrink（times=32, max_evals=200、必要に応じ最大 64 回まで追加縮小して P(x_+)<0 や G_\Omega, G_\lambda, K の符号を確定）。
   * パラメータ区画の細分化：各目標区画（64×64 の 1 セル）内で判定できない場合、まず w 軸・\gamma 軸を交互に最大深さ sub_max_depth = 4（最大 16 子区画）まで内部確認するか、台帳の SPLIT を使う場合は全子葉で組 (h, L, t, s_\Omega, s_\lambda, s_Q) が一致したときのみそのセルを COUNTED とする（台帳上は 1 セル = 1 葉または子葉の統合ルールを登録で一本化）。w=0 列（i=0）は最初から U_EDGE_W0 とし無駄な細分化を行わない。
小さい試し（本題 24 区画・RN 24 区画の選定案）
必須条件（w = 0 列、γ = 0 行、角 (0, 0)、右上 (63, 63)）および RN の全臨界線（w=0, w \approx 0.8, w=1, w=9/8）を跨ぐ・挟む 24 区画を共通選定：
| 区分 | 選定区画 (i, j) |
|---|---|
| 角・w=0 列 | (0, 0), (0, 16), (0, 63) |
| \gamma=0 行（i \ge 1） | (1, 0), (10, 0), (20, 0), (31, 0), (39, 0), (40, 0), (42, 0), (44, 0), (55, 0) |
| 内部・臨界近傍 | (1, 16), (4, 8), (10, 16), (10, 48), (20, 20), (20, 56), (31, 31), (32, 8), (42, 32), (46, 16), (55, 48) |
| 右上角 | (63, 63) |
次の進め方
このセッションでは Python の実行と欠落ファイルの復元ができないため、次のどちらで進めるか指示してください。
 * このチャットで実装一式を書き出す：上記設計で確定させた REGISTRATION.md、README.md、および GeoEnclosure 0.6.0 公開 API 準拠の正の束 Python コード一式（試し 24+24・本番 4,096×2・check.verify 集計）をここで出力し、手元の PC（完全版の gemini_6_6_primary_bundle.txt がある環境）で復元・selftest・試し実行を行う。
 * 実行環境のあるセッションへ切り替える：ファイルが途切れない形で gemini_6_6_primary.zip（または分割したファイル）と Python 実行環境を用意して、復元照合→selftest→登録→小さい試し→zip 梱包までを一貫実行する。
どちらで進めましょうか？（案 1 であれば、台帳設計で修正したい点があればあわせて教えてください。）
