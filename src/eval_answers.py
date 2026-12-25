import json
import re

from answer import answer
from evaluate import load

CITED = re.compile(r"[Mm]addə\s+(\d+(?:-\d+)*)|(\d+(?:-\d+)*)-\w{2,3}\s+[Mm]addə")

results = []
for i, q in enumerate(load("eval/test.jsonl"), 1):
    text, found = answer(q["question"])
    refused = "tapılmadı" in text
    cited = [a or b for a, b in CITED.findall(text)]
    gold = q.get("gold", [q["article"]]) if q["article"] else []
    results.append({**q, "answer": text, "found": found, "cited": cited,
                    "refused": refused, "hit": bool(set(cited) & set(gold)),
                    "retrieved": bool(set(found) & set(gold))})
    print(i, end=" ", flush=True)

with open("eval/answers.jsonl", "w", encoding="utf-8") as f:
    for r in results:
        f.write(json.dumps(r, ensure_ascii=False) + "\n")

null = [r for r in results if not r["article"]]
real = [r for r in results if r["article"]]
ok = [r for r in real if r["retrieved"]]
print(f"\nCavabsız suallarda imtina: {sum(r['refused'] for r in null)}/{len(null)}")
print(f"Yanlış imtina (maddə tapılıb): {sum(r['refused'] for r in ok)}/{len(ok)}")
print(f"Düzgün maddəyə istinad (maddə tapılıb): {sum(r['hit'] for r in ok)}/{len(ok)}")
