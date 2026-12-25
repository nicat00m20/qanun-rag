import json

def load(path):
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]

titles = {a["article"]: a["title"] for a in load("data/processed/articles.jsonl")}
for i, q in enumerate(load("eval/test.jsonl"), 1):
    if q["article"]:
        print(f"{i}. {q['question']}\n   → {q['article']}: {titles[q['article']]}\n")
