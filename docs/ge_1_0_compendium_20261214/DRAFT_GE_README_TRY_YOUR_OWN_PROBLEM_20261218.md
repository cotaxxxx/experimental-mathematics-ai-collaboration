# 下書き：GeoEnclosure の README に足す節「自分の問題で試す」（2026-12-18 に main に入れた）

2026-12-18 · Claude（監査）。Judge の手順（①調べたい事項を AI に伝える、②GeoEnclosure software 1.0 を AI に渡す）に、chat が ③〜⑤ を足した 5 段。Judge 承認「いいね」（08:02 JST）。

---

### 自分の問題で試す

**コードを書ける人.** ZIP を展開し、`python -m geoenclosure.selftest --backend stdlib` で自己試験（60 件）を通してから、同梱の README（警告 14 項と注意 7 項）と API.md を読んで、自分の台本を書く。動かすのに AI は要らない。

**AI と一緒に（コードを書かない人も）.**


1. AI に GeoEnclosure software 1.0 の ZIP（`GeoEnclosure_software_1.0_geoenclosure-0.3.2.zip`）を添付する。添付できない AI には、同梱の README と API.md を貼る。
2. 調べたいこと（どの式を、どの範囲で）を伝える。
3. 何を測るかを AI と相談して決め、計算の前に台本と頭書きを書いてもらって固定する。
4. 自分のパソコンで動かす（Python 3.10 以上。動かすのに AI は要らない）。他人が書いた台本は先に読み、隔離して動かす。
5. 主張・除外・未決をそろえて読む。未決を「根がない」と読まない。できれば別の AI に、部品も台本も見せずに検算の束を書かせて突き合わせる。

手元の ZIP は SHA-256 `055a53360e608d067c0d60872e25d4397ca800e18df5061497fd794571a83596` と照らす。

### Try your own problem

**If you write code.** Extract the ZIP, pass the self-test (`python -m geoenclosure.selftest --backend stdlib`, 60 tests), read the bundled README (14 warnings and 7 cautions) and API.md, and write your own script. No AI is needed.

**With an AI (also if you do not write code).**


1. Give an AI the ZIP of GeoEnclosure software 1.0 (`GeoEnclosure_software_1.0_geoenclosure-0.3.2.zip`); if it cannot take attachments, paste the bundled README and API.md.
2. Tell it what you want to examine (which equation, over which range).
3. Decide with it what to measure, and have it write the script and header before any computation, then fix them.
4. Run it on your own computer (Python 3.10 or later; no AI is needed to run it). Read scripts written by others first and run them only in isolation.
5. Read claimed, excluded and undecided together, and never read undecided as "no root". If you can, have a second AI write a check bundle without seeing the package or the script, and compare.

Check your copy of the ZIP against SHA-256 `055a53360e608d067c0d60872e25d4397ca800e18df5061497fd794571a83596`.
