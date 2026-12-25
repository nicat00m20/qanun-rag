import json
import random

def load(path):
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]

def split():
    questions = [q for q in load("eval/test.jsonl") if q["article"]]
    arts = sorted({q["article"] for q in questions})
    random.Random(42).shuffle(arts)
    dev_arts = set(arts[: len(arts) // 2])
    dev = [q for q in questions if q["article"] in dev_arts]
    test = [q for q in questions if q["article"] not in dev_arts]
    return dev, test

def report(name, search, questions):
    ranks = []
    for q in questions:
        found = search(q["question"])
        ranks.append(min(found.index(a) for a in q.get("gold", [q["article"]])) + 1)
    n = len(ranks)
    r5 = sum(r <= 5 for r in ranks) / n
    mrr = sum(1 / r for r in ranks) / n
    print(f"{name}: Recall@5={r5:.2f} MRR={mrr:.2f} (n={n})")
