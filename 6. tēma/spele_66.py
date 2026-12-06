import random


def spele_quiz(jautajumi, vards):
    punkti = 0
    for numurs, jautajums in enumerate(random.sample(jautajumi, 5), 1):
        print(f"\n{numurs}. {jautajums['teksts']}")
        varianti = jautajums["varianti"]
        for i, variants in enumerate(varianti, 1):
            print(f"  {i}. {variants}")

        while True:
            ievade = input("Atbildes numurs: ").strip()
            if ievade in [str(i) for i in range(1, len(varianti) + 1)]:
                break
            print(f"Ievadi skaitli no 1 līdz {len(varianti)}.")

        if int(ievade) - 1 == jautajums["pareizais"]:
            punkti += 1
            print("Pareizi!")
        else:
            print(f"Pareizā atbilde: {varianti[jautajums['pareizais']]}")
    print(f"\n{vards}, tavs rezultāts ir {punkti} no 5.")
    return punkti
