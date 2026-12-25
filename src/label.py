import sys

import bm25
import dense
from evaluate import load

arts = {a["article"]: a for a in load("data/processed/articles.jsonl")}
questions = [q for q in load("eval/test.jsonl") if q["article"]]
start = int(sys.argv[1])
for i, q in enumerate(questions[start:start + 10], start + 1):
    text = q["question"]
    words = set(bm25.tokenize(text))
    pool = {q["article"], *bm25.search(text)[:3], *dense.search(text)[:3]}
    print(f"\n### {i}. {text} [etiket: {q['article']}]")
    for a in sorted(pool):
        best = max(dense.chunks(arts[a]["text"], 100),
                   key=lambda c: len(words & set(bm25.tokenize(c))))
        print(f"- {a}. {arts[a]['title']}: {best}")
