import csv

with open("63_pasaule.csv", mode="r", encoding="utf-8") as f:
    rindas = list(csv.DictReader(f))

pasaules_karte = {}
for rinda in rindas:
    print("Ar atstarpēm:", repr(rinda["id"]))
    id_skaitlis = int(rinda["id"].strip())
    pasaules_karte[id_skaitlis] = rinda

print("Tips:", type(2))
print(int(" 2 "), " 2 " == "2")

print("2. lokācijas teksts:", pasaules_karte[2]["teksts"])
print("Lokāciju skaits:", len(pasaules_karte))

parbaudes = 0
atrasta = None
for rinda in rindas:
    parbaudes += 1
    if int(rinda["id"].strip()) == 3:
        atrasta = rinda
        break

print("Pārbaužu skaits sarakstā (id=3):", parbaudes)
print("No vārdnīcas pa tiešo:", pasaules_karte[3]["nosaukums"])