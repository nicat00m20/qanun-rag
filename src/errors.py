import bm25
import dense
from evaluate import load, split

titles = {a["article"]: a["title"] for a in load("data/processed/articles.jsonl")}
dev, _ = split()
for q in dev:
    gold = q["article"]
    found = dense.search(q["question"])
    e5 = found.index(gold) + 1
    if e5 > 5:
        print(f"\n{q['question']}")
        print(f"  düzgün {gold}: {titles[gold]} | E5 yeri {e5}, BM25 yeri {bm25.search(q['question']).index(gold) + 1}")
        for a in found[:3]:
            print(f"    E5: {a}: {titles[a]}")
