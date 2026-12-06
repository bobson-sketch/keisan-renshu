# 計算れんしゅう

小学 3 年生向けの計算練習（小数、筆算、かけ算、わり算、分数、□を使った式、単位）。GitHub Pages で配信する単一ページの Web アプリ。

- 公開先: https://bobson-sketch.github.io/keisan-renshu/
- 記録は端末のブラウザ（localStorage）に保存する
- フォント（Zen Maru Gothic、SIL Open Font License）は、ページで使う文字だけに絞った版を `fonts/` に同梱している。外部ドメインを読み込まないので、スクリーンタイムの「承認済みウェブサイトのみ」でもこのドメイン 1 つの許可で動く
- iPhone は Safari の「ホーム画面に追加」、Android は Chrome の「インストール」でアプリとして置ける。Android 用に、縁を切り取られても欠けないアイコン（maskable）を別に持つ
- `sw.js` はネットワーク優先のキャッシュ。つながるときは常に最新を取り、つながらないときだけ前回の内容で開く

## フォントの作り直し

文言に新しい字を足したら、フォントの文字が足りなくなる。Google Fonts の `text=` 指定で、ページに出てくる字だけのフォントを取り直す。

1. `index.html` から ASCII 以外の文字と ASCII の印字可能文字を集める
2. `https://fonts.googleapis.com/css2?family=Zen+Maru+Gothic:wght@500;700;900&display=swap&text=<URL エンコードした文字>` を Safari の User-Agent で取得する
3. CSS に書かれた 3 つの woff2 を `fonts/ZenMaruGothic-<太さ>.woff2` として保存する
