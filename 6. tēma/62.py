import csv

with open("62_pasaule.csv", mode="r", encoding="utf-8") as f:
    rindas = list(csv.DictReader(f))

for rinda in rindas:
    print(rinda)

visi_id = []
for rinda in rindas:
    visi_id.append(rinda["id"])

for rinda in rindas:
    merkis = rinda["merkis_a"]
    if merkis and merkis not in visi_id:
        print(f"Brīdinājums: vietai ID {rinda['id']} mērķis '{merkis}' neeksistē!")