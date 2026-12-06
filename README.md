# 計算れんしゅう

小学 3 年生向けの計算練習（小数、筆算、かけ算、わり算、分数、□を使った式、単位）。GitHub Pages で配信する単一ページの Web アプリ。

- 公開先: https://bobson-sketch.github.io/keisan-renshu/
- 記録は端末のブラウザ（localStorage）に保存する
- フォント（Zen Maru Gothic、SIL Open Font License）は、ページで使う文字だけに絞った版を `fonts/` に同梱している。外部ドメインを読み込まないので、スクリーンタイムの「承認済みウェブサイトのみ」でもこのドメイン 1 つの許可で動く
- iPhone は Safari の「ホーム画面に追加」、Android は Chrome の「インストール」でアプリとして置ける。Android 用に、縁を切り取られても欠けないアイコン（maskable）を別に持つ
- `sw.js` はネットワーク優先のキャッシュ。つながるときは常に最新を取り、つながらないときだけ前回の内容で開く

## 更新のしかた

元は claude.ai のアーティファクト版。画面や問題を直したら、その `index.html` から作り直す。

```
python3 build.py <claude.ai 版の index.html>
```

外部フォントの読み込みを同梱フォントに置きかえ、ホーム画面用の設定と `sw.js` の登録を足す。ページに出てくる字だけのフォント（Zen Maru Gothic 500/700/900）を Google Fonts の `text=` 指定で取り直すので、文言に新しい字を足してもそのまま動く。
