import html
import re
import sys

for f in sys.argv[1:]:
    s = open(f, encoding="utf-8").read()
    s = re.sub(r"<(script|style|svg)[^>]*>.*?</\1>", "", s, flags=re.S)
    body = s.split('<main id="main">')[1].split("</main>")[0]
    body = re.sub(r"<[^>]+>", "\n", body)
    lines = [html.unescape(x).strip() for x in body.split("\n")]
    print("===", f)
    print("\n".join([line for line in lines if line]))
