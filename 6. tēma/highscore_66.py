import csv
from pathlib import Path


FAILS = Path(__file__).with_name("66_highscore.csv")


def saglaba(vards, punkti):
    with open(FAILS, "a", encoding="utf-8", newline="") as f:
        csv.writer(f).writerow([vards, punkti])


def paradi_top():
    rezultati = []
    with open(FAILS, encoding="utf-8", newline="") as f:
        for vards, punkti in csv.reader(f):
            rezultati.append((vards, int(punkti)))

    rezultati.sort(key=lambda rezultats: rezultats[1], reverse=True)
    print("\nTOP 5")
    for vieta, (vards, punkti) in enumerate(rezultati[:5], 1):
        print(f"{vieta}. {vards} — {punkti}/5")
