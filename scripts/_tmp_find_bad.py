import json, re
p = json.load(open("content/monter-diamant-lol.json", encoding="utf-8"))
for x in re.findall(r"<p>(.*?)</p>", p["body"], re.S):
    if len(re.findall(r"<strong>", x)) != 1:
        print("BAD:", x)
