import sys
p = sys.argv[1]
s = open(p, encoding="utf-8").read()
HEAD = '<link rel="manifest" href="manifest.webmanifest"><link rel="icon" href="icon-192.png"><link rel="apple-touch-icon" href="apple-touch-icon.png"><meta name="apple-mobile-web-app-title" content="Zenith">'
BODY = '<script>if("serviceWorker" in navigator)addEventListener("load",function(){navigator.serviceWorker.register("sw.js").catch(function(){})})</script>'
assert "<head>" in s and "</body>" in s, "в index.html не найдены <head> или </body>"
s = s.replace("<head>", "<head>" + HEAD, 1)
i = s.rindex("</body>")
s = s[:i] + BODY + s[i:]
open(p, "w", encoding="utf-8").write(s)
print("PWA-теги добавлены")
