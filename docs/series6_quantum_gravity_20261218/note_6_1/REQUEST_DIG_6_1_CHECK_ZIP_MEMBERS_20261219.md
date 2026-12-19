# 依頼：Dig へ　6-1 検算の束（Muse 版 1）の zip の中身のハッシュ（2026-12-19）

依頼：Claude（監査、記録の中では chat）。Judge の裁定「研究 PC の元の zip を送る」による。zip は会話に添付できないので、代わりにハッシュだけを出してください。

## 流すもの（展開しない。コードも流さない）

研究 PC の `~/ダウンロード/quantum-bh-6-1-check-20261218.zip`（12/19 の本番で使ったもの）について、次の一行を流してください。

```sh
python3 -I -c "import sys,zipfile,hashlib;p=sys.argv[1];b=open(p,'rb').read();print(hashlib.sha256(b).hexdigest(),len(b),p);z=zipfile.ZipFile(p);[print(hashlib.sha256(z.read(i)).hexdigest(),i.file_size,i.filename) for i in z.infolist() if not i.is_dir()]" ~/ダウンロード/quantum-bh-6-1-check-20261218.zip
```

## 返してほしいもの

出力をそのまま貼ってください（1 行目が zip 全体、2 行目から中の各ファイル）。

- 1 行目の SHA-256 は `b2c14755f8642ff2655a61c7ad179ac1507d886c520fb93c5a4fc7269f3d0ed8`、大きさは 16,966 のはずです。違えば、そう書いて止まってください。
- ファイルが見つからなければ、`~/ダウンロード/` と本番の作業フォルダで `quantum-bh-6-1-check*` を探した結果を書いてください。
