import json
import sys
from pathlib import Path

import ollama

import hybrid
from evaluate import load

SYSTEM = """Sən Əmək Məcəlləsi üzrə məlumat köməkçisisən. Azərbaycan dilində qısa cavab ver.
- Yalnız verilən maddələrə əsaslan.
- İstifadə etdiyin maddənin nömrəsini göstər.
- İstisna və şərtləri buraxma.
- Maddələrdə cavab yoxdursa, yalnız "Bazada bu sualın cavabı tapılmadı." yaz."""

articles = {a["article"]: a for a in load("data/processed/articles.jsonl")}
meta = json.loads(Path("data/raw/metadata.json").read_text(encoding="utf-8"))

def answer(question):
    found = hybrid.search(question)[:5]
    context = "\n\n".join(
        f"Maddə {a}. {articles[a]['title']}\n{articles[a]['text']}" for a in found)
    response = ollama.chat(
        model="gemma4:12b",
        think=False,
        options={"temperature": 0, "num_ctx": 16384},
        messages=[{"role": "system", "content": SYSTEM},
                  {"role": "user", "content": f"{context}\n\nSual: {question}"}])
    return response.message.content, found

if __name__ == "__main__":
    text, found = answer(sys.argv[1])
    print(f"Tapılan maddələr: {found}\n\n{text}")
    print(f"\nMənbə: {meta['source']}, götürülmə tarixi: {meta['retrieved_at']}")
    print("Bu, hüquqi məsləhət deyil.")
