import json
import re
from collections import Counter
from pathlib import Path

RAW = Path("data/raw/emek_mecellesi.txt")
OUT = Path("data/processed/articles.jsonl")

HEADER = re.compile(r"^Maddə\s+(\d+(?:-\d+)*)\s*\.\s*(.*)$")
NOTE = re.compile(r"\[(\d+)\]|\bKMQ\d+\b")
SECTION = re.compile(r"^[^\d.;:]{0,40}\s(fəsil|bölmə)$")
END = "istifadə olunmuş mənbə"


def lower_az(text: str) -> str:
    return text.replace("İ", "i").lower()


def parse(text: str) -> list[dict]:
    articles, current = [], None
    for line in text.splitlines():
        notes = [int(n) for n in NOTE.findall(line) if n]
        line = NOTE.sub("", line).strip()
        if not line:
            continue
        if lower_az(line).startswith(END) or line.endswith("MƏCƏLLƏSİNƏ"):
            break
        if match := HEADER.match(line):
            current = {"article": match[1], "title": match[2].strip(),
                       "text": "", "notes": notes}
            articles.append(current)
        elif SECTION.match(lower_az(line)):
            current = None
        elif current:
            current["text"] += line + "\n"
            current["notes"] += notes
    return articles


if __name__ == "__main__":
    articles = parse(RAW.read_text(encoding="utf-8"))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", encoding="utf-8") as f:
        for a in articles:
            f.write(json.dumps(a, ensure_ascii=False) + "\n")

    counts = Counter(a["article"] for a in articles)
    lengths = sorted((len(a["text"].split()), a["article"]) for a in articles)
    print("Maddə sayı:", len(articles))
    print("Təkrarlanan:", [n for n, c in counts.items() if c > 1])
    print("Ən qısa:", lengths[:5])
    print("Ən uzun:", lengths[-5:])
    print("Son maddənin sonu:", articles[-1]["text"][-500:])
