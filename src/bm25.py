import re

from rank_bm25 import BM25Okapi

from evaluate import load, report, split

def tokenize(text):
    text = text.replace("I", "ı").replace("İ", "i").lower()
    return [w[:4] for w in re.findall(r"\w+", text)]

articles = load("data/processed/articles.jsonl")
index = BM25Okapi([tokenize(a["title"] + " " + a["text"]) for a in articles])

def search(question):
    order = index.get_scores(tokenize(question)).argsort()[::-1]
    return [articles[i]["article"] for i in order]

if __name__ == "__main__":
    dev, test = split()
    report("BM25 dev", search, dev)
    report("BM25 test", search, test)
