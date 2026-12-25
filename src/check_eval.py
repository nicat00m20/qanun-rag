import json

def load(path):
    with open(path, encoding="utf-8") as f:
        return [(i, line) for i, line in enumerate(f, 1) if line.strip()]

articles = {a["article"]: a for a in
            (json.loads(l) for _, l in load("data/processed/articles.jsonl"))}
total = empty = 0
for i, line in load("eval/test.jsonl"):
    try:
        item = json.loads(line)
        assert item["article"] is None or item["article"] in articles
        total += 1
        empty += item["article"] is None
    except (json.JSONDecodeError, KeyError, AssertionError):
        print("Xətalı sətir:", i, line[:80])
print(f"Düzgün: {total}, cavabsız (null): {empty}")
