"""claude.ai 版の index.html から GitHub Pages 版を作る。

使い方: python3 build.py <claude.ai 版の index.html>

- 外部フォントの読み込みを、同梱の fonts/fonts.css に置きかえる
- ホーム画面用のメタ情報と manifest、sw.js の登録を足す
- ページに出てくる字だけのフォントを Google Fonts から取り直す
"""
import re, sys, urllib.parse, urllib.request

UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Safari/605.1.15"
HEAD = """<meta name="viewport" content="width=device-width, initial-scale=1">
<title>計算れんしゅう</title>
<meta name="apple-mobile-web-app-title" content="けいさん">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="theme-color" content="#2453c6">
<link rel="manifest" href="manifest.webmanifest">
<link rel="apple-touch-icon" href="icon-180.png">
<link rel="icon" href="icon-192.png">
<link rel="stylesheet" href="fonts/fonts.css">
"""
SW = 'if("serviceWorker" in navigator)navigator.serviceWorker.register("sw.js").catch(()=>{});\ntry{if(sessionStorage.getItem("manabi")){const a=document.createElement("a");a.href="/manabi/";a.textContent="← まなびに もどる";a.style.cssText="display:flex;align-items:center;min-height:44px;padding:0 16px;background:#ffc94d;color:#3b2a06;font-weight:700;font-size:16px;text-decoration:none";document.body.prepend(a)}}catch(e){}\n'

src = open(sys.argv[1], encoding="utf-8").read()
s = src[:src.index('<meta name="viewport"')] + HEAD + src[src.index("<style>"):]
end = "newRound();connect();\n}"
assert s.count(end) == 1
s = s.replace(end, "newRound();connect();\n" + SW + "}")
assert "googleapis" not in s and "gstatic" not in s
open("index.html", "w", encoding="utf-8").write(s)

chars = "".join(sorted(set(c for c in s if ord(c) > 126) | set(chr(i) for i in range(32, 127))))
url = ("https://fonts.googleapis.com/css2?family=Zen+Maru+Gothic:wght@500;700;900&display=swap&text="
       + urllib.parse.quote(chars))
css = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA})).read().decode()
out = []
for b in re.findall(r"@font-face\s*{(.*?)}", css, re.S):
    w = re.search(r"font-weight:\s*(\d+)", b).group(1)
    u = re.search(r"url\((https://fonts\.gstatic\.com/[^)]+)\)", b).group(1)
    data = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": UA})).read()
    assert data[:4] == b"wOF2"
    open(f"fonts/ZenMaruGothic-{w}.woff2", "wb").write(data)
    out.append(f'@font-face{{font-family:"Zen Maru Gothic";font-style:normal;font-weight:{w};font-display:swap;src:url(ZenMaruGothic-{w}.woff2) format("woff2")}}')
    print(f"ZenMaruGothic-{w}.woff2 {len(data)} bytes")
assert len(out) == 3
open("fonts/fonts.css", "w").write("\n".join(out) + "\n")
print(f"{len(chars)} 字でフォントを作り直した")
