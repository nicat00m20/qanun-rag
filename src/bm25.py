import json
import re

from rank_bm25 import BM25Okapi

def load(path):
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]

def tokenize(text):
    text = text.replace("I", "ı").replace("İ", "i").lower()
    return re.findall(r"\w+", text)

articles = load("data/processed/articles.jsonl")
ids = [a["article"] for a in articles]
bm25 = BM25Okapi([tokenize(a["title"] + " " + a["text"]) for a in articles])

questions = [q for q in load("eval/test.jsonl") if q["article"]]
ranks = []
for q in questions:
    scores = bm25.get_scores(tokenize(q["question"]))
    ranked = [ids[i] for i in scores.argsort()[::-1]]
    rank = ranked.index(q["article"]) + 1
    ranks.append(rank)
    if rank > 5:
        print(f"{q['question']}\n  düzgün: {q['article']} (yer {rank}), tapılan: {ranked[:3]}")

n = len(ranks)
print(f"Recall@1: {sum(r <= 1 for r in ranks) / n:.2f}")
print(f"Recall@5: {sum(r <= 5 for r in ranks) / n:.2f}")
print(f"MRR: {sum(1 / r for r in ranks) / n:.2f}")
