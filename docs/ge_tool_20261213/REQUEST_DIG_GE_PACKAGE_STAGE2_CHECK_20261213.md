# 依頼書：Dig 宛　GeoEnclosure 部品 v0.1 段 2 の研究 PC での確認

- 日付：2026-12-13。承認：Judge「承認」（ボタン、18:0x JST）。python-flint==0.9.0 を、研究 PC の**新しい仮想環境**に入れてよい。既存の環境には入れない。
- 対象：GeoEnclosure の枝 `astra/ge-package-v0-1-20261213` @ `67f7aaf83bff15125273f61981a484d632bb732e`。読むだけで、push はしない。
- 監査：`docs/ge_tool_20261213/CHAT_AUDIT_ASTRA_GE_PACKAGE_STAGE2_20261213.md`。

## 手順

```bash
set -eu
W=~/ge_pkg_check_20261213; mkdir -p "$W"; cd "$W"
git clone --quiet https://github.com/cotaxxxx/GeoEnclosure.git src
cd src && git checkout --quiet 67f7aaf83bff15125273f61981a484d632bb732e && cd ..
python3 -m venv venv
./venv/bin/pip install --quiet python-flint==0.9.0
./venv/bin/python -c "import flint; print('python-flint', flint.__version__, 'FLINT', flint.__FLINT_VERSION__)"
python3 --version

# 1. 組み立て直しとハッシュ
cd src/package
../../venv/bin/python -B build_backend.py
sha256sum dist/geoenclosure-0.1.0.zip dist/geoenclosure-0.1.0-py3-none-any.whl

# 2. 自己試験（ソースから、二つの土台）
../../venv/bin/python -B -m geoenclosure.selftest --backend arb    2>&1 | tail -4
../../venv/bin/python -B -m geoenclosure.selftest --backend stdlib 2>&1 | tail -4

# 3. zip だけで、flint のない Python（-S で site を読まない）
cd "$W"
env -i PATH=/usr/bin:/bin PYTHONPATH="$W/src/package/dist/geoenclosure-0.1.0.zip" \
  python3 -B -S -m geoenclosure.selftest 2>&1 | tail -4
```

## 期待値

- 組み立て直し：
  - zip `af3485ca0bcc771ee7244ca90074de805c431e0aee8b4b517ea51be43084352c`
  - wheel `28f3a9c6a92aec45b64b615cb2fc21ab8063bf51409c7dac97b98cbfbff2e4e9`
- 自己試験：三つとも末尾が `FAILURES 0`。3 番目は土台の指定なしで stdlib が選ばれること。
- python-flint 0.9.0、FLINT の版（Astra の手元では 3.6.0）。

## 止まる条件

- pip が python-flint 以外の部品を入れようとしたとき。
- ハッシュが合わないとき。
- 自己試験に失敗が出たとき。

どれもそこで止めて、出力をそのまま報告すること。

## Muse の確認器（届いてから）

Muse の確認器の直した版（一行の直しの後）が届いたら、空のディレクトリに展開する。`SHA256SUMS.txt` を照合してから、上の仮想環境で `python -B tests.py` を一度実行し、出力の末尾を報告する。

## 報告

- 各段の出力の末尾
- 二つのハッシュ
- python と FLINT の版
- かかった時間

## 追記：仮想環境が作れず止まった件（18:04 JST）と Judge の裁定

- Dig の報告：
  - 研究 PC の Python 3.14.4 には ensurepip がなく、`python3 -m venv` が失敗した。
  - 承認の範囲の外に出ないよう、そこで止めた。部品は何も入れていない。
- Judge 裁定（ボタン、chat の推奨どおり）：**新しいフォルダだけに入れる.**
  - 既存の隔離環境（2026-12-12 に事後承認した Python 3.12.16 の環境）の pip で、python-flint==0.9.0 を作業用の新しいフォルダ `$W/flintlib` に `--target` で入れる。
  - システムにも既存の環境にも手を付けない。
  - 動かすときは PYTHONPATH でそのフォルダを指す。
- 手順の差し替え：

```bash
set -eu
W=~/ge_pkg_check_20261213; cd "$W"
rm -rf "$W/venv"          # 失敗した venv の残り（この作業で作ったものだけ）
P312=<既存の隔離環境の python のパス>
"$P312" -m pip install --quiet --no-deps --only-binary=:all: --target "$W/flintlib" python-flint==0.9.0
ls "$W/flintlib" | grep -i dist-info && cat "$W"/flintlib/python_flint-0.9.0.dist-info/WHEEL | grep Tag
PY=/usr/bin/python3; "$PY" --version
PYTHONPATH="$W/flintlib" "$PY" -B -c "import flint; print('python-flint', flint.__version__, 'FLINT', flint.__FLINT_VERSION__)"

# 1. 組み立て直しとハッシュ（標準ライブラリだけ）
cd "$W/src/package"
"$PY" -B build_backend.py
sha256sum dist/geoenclosure-0.1.0.zip dist/geoenclosure-0.1.0-py3-none-any.whl

# 2. 自己試験（ソースから、二つの土台、Python 3.14）
PYTHONPATH="$W/flintlib" "$PY" -B -m geoenclosure.selftest --backend arb    2>&1 | tail -4; echo "exit ${PIPESTATUS[0]}"
"$PY" -B -m geoenclosure.selftest --backend stdlib                          2>&1 | tail -4; echo "exit ${PIPESTATUS[0]}"

# 3. zip だけで、flint のない Python
cd "$W"
env -i PATH=/usr/bin:/bin PYTHONPATH="$W/src/package/dist/geoenclosure-0.1.0.zip" \
  /usr/bin/python3 -B -S -m geoenclosure.selftest 2>&1 | tail -4; echo "exit ${PIPESTATUS[0]}"

# 4. 参考：既存の隔離環境の Python 3.12 でも（環境は変えない。PYTHONPATH だけ）
cd "$W/src/package"
PYTHONPATH="$W/flintlib" "$P312" -B -m geoenclosure.selftest --backend arb 2>&1 | tail -4; echo "exit ${PIPESTATUS[0]}"
```

- wheel の Tag は `cp310-abi3-manylinux…` のはず（3.12 でも 3.14 でも使える）。違えば止める。
- 期待値と止まる条件は上のとおり。Python 3.14 は Astra が試していない版なので、3.14 で失敗が出たら、版の違いによるものかを含めて報告する。

## 追記 2：既存の隔離環境に pip がなく止まった件（18:2x JST）と Judge の裁定

- Dig の報告：
  - 既存の隔離環境（Python 3.12.16）は uv で作られていて、pip がない。ensurepip はある。
  - 部品は何も入れていない。
- Judge 裁定（ボタン、Dig の案、chat の推奨どおり）：作業フォルダの中に、Python 3.12.16 から新しい仮想環境 `$W/venv312` を作る。その pip で python-flint==0.9.0 を `$W/flintlib` に入れる。
  - システムと既存の環境は変えない。
  - 手順 1〜4 は追記 1 のとおり。`P312` の代わりに、pip を呼ぶところだけ `$W/venv312/bin/python` を使う。
  - 手順 4（参考の 3.12）は `$W/venv312/bin/python` で実行してよい。
