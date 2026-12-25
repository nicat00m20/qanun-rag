import json
import random

with open("data/processed/articles.jsonl", encoding="utf-8") as f:
    articles = [json.loads(line) for line in f]

pool = [a for a in articles if len(a["text"].split()) >= 40]
sample = random.Random(42).sample(pool, 20)

print("""Aşağıdakı hər maddə üçün sadə işçinin verəcəyi 2 sual yaz.
- Danışıq dilində yaz, maddənin ifadələrini və nömrəsini işlətmə.
- Cavab verilən maddə mətnində olmalıdır.
Sonda əmək münasibətlərinə aid olmayan 10 sual əlavə et (article: null).
Yalnız JSONL qaytar: {"question": "...", "article": "12"}
""")
for a in sample:
    words = a["text"].split()[:250]
    print(f"Maddə {a['article']}. {a['title']}\n{' '.join(words)}\n")
