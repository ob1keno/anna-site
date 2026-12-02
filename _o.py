P = r"C:\Users\ob1kenobi\Desktop\анна\site\index.html"
t = open(P, encoding="utf-8").read()
before = t.count("ob1keno.github.io")
t = t.replace("https://ob1keno.github.io/anna-site/img/og.jpg", "https://anna-event.ru/site/img/og.jpg")
t = t.replace('<meta property="og:url" content="https://ob1keno.github.io/anna-site/">',
              '<meta property="og:url" content="https://anna-event.ru/">')
after = t.count("ob1keno.github.io")
open(P, "w", encoding="utf-8").write(t)
print("ссылок на github.io было:", before, "стало:", after)
import re
for m in re.findall(r'<meta property="og:(?:url|image)"[^>]*>', t): print("  ", m)