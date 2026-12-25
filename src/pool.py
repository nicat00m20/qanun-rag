import bm25
import dense
from evaluate import load

titles = {a["article"]: a["title"] for a in load("data/processed/articles.jsonl")}
for i, q in enumerate(load("eval/test.jsonl"), 1):
    if not q["article"]:
        continue
    q_text = q["question"]
    pool = {q["article"], *bm25.search(q_text)[:3], *dense.search(q_text)[:3]}
    print(f"\n{i}. {q_text}   [etiket: {q['article']}]")
    for a in sorted(pool):
        print(f"    {a}: {titles[a]}")
