import sys

import psycopg
from pgvector.psycopg import register_vector
from sentence_transformers import SentenceTransformer

from evaluate import load, report, split

model = SentenceTransformer("intfloat/multilingual-e5-base")
db = psycopg.connect("postgresql://postgres:dev@localhost:5440/postgres", autocommit=True)
db.execute("CREATE EXTENSION IF NOT EXISTS vector")
register_vector(db)

def chunks(text, limit=180):
    part = []
    for line in text.splitlines():
        words = line.split()
        if part and len(part) + len(words) > limit:
            yield " ".join(part)
            part = []
        part += words
        while len(part) > limit:
            yield " ".join(part[:limit])
            part = part[limit:]
    if part:
        yield " ".join(part)

def build():
    rows = [(a["article"], f"{a['title']}. {c}")
            for a in load("data/processed/articles.jsonl")
            for c in chunks(a["text"])]
    vectors = model.encode([f"passage: {t}" for _, t in rows],
                           normalize_embeddings=True, show_progress_bar=True)
    db.execute("DROP TABLE IF EXISTS chunks")
    db.execute("CREATE TABLE chunks (article text, content text, embedding vector(768))")
    with db.cursor() as cur:
        cur.executemany("INSERT INTO chunks VALUES (%s, %s, %s)",
                        [(a, t, v) for (a, t), v in zip(rows, vectors)])
    print("Parça sayı:", len(rows))

def search(question):
    vector = model.encode(f"query: {question}", normalize_embeddings=True)
    rows = db.execute("SELECT article FROM chunks GROUP BY article "
                      "ORDER BY MIN(embedding <=> %s)", (vector,))
    return [r[0] for r in rows]

if __name__ == "__main__":
    if "build" in sys.argv:
        build()
    dev, test = split()
    report("E5 dev", search, dev)
    report("E5 test", search, test)
