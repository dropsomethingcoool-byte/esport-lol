import json

path = "data/backlog.json"
with open(path, encoding="utf-8") as f:
    d = json.load(f)

before = len(d["pages"])
d["pages"] = [p for p in d["pages"] if p["slug"] != "monter-diamant-lol"]
after = len(d["pages"])

with open(path, "w", encoding="utf-8") as f:
    json.dump(d, f, ensure_ascii=False, indent=2)
    f.write("\n")

print("backlog: %d -> %d pages" % (before, after))
print("next:", d["pages"][0]["slug"] if d["pages"] else "vide")
