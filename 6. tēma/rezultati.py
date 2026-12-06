import json

try:
    with open("64_scores.json", "r", encoding="utf-8") as f:
        top = json.load(f)
except (FileNotFoundError, json.JSONDecodeError):
    top = []

print("Nolasītie rezultāti:", top)

jauns = {"vards": "Drosmīgais", "punkti": 120}
top.append(jauns)

top.sort(key=lambda ieraksts: ieraksts["punkti"], reverse=True)
top = top[:5]

with open("64_scores.json", "w", encoding="utf-8") as f:
    json.dump(top, f, indent=4, ensure_ascii=False)

print("TOP 5")
for vieta, ieraksts in enumerate(top, start=1):
    print(f"{vieta}. {ieraksts['vards']} — {ieraksts['punkti']} punkti")