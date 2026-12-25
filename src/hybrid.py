import bm25
import dense
from evaluate import report, split

def search(question, k=60):
    scores = {}
    for ranked in (bm25.search(question), dense.search(question)):
        for rank, article in enumerate(ranked, 1):
            scores[article] = scores.get(article, 0) + 1 / (k + rank)
    return sorted(scores, key=scores.get, reverse=True)

if __name__ == "__main__":
    dev, test = split()
    for name, fn in [("BM25", bm25.search), ("E5", dense.search), ("Hibrid", search)]:
        report(f"{name} dev", fn, dev)
        report(f"{name} test", fn, test)
