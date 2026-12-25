import json

with open("data/processed/articles.jsonl", encoding="utf-8") as f:
    articles = [json.loads(line) for line in f]

numbers = {int(a["article"].split("-")[0]) for a in articles}
print("Buraxılan nömrələr:", sorted(set(range(1, max(numbers) + 1)) - numbers))
print(articles[-1]["title"])
print(articles[-1]["text"][:2000])
