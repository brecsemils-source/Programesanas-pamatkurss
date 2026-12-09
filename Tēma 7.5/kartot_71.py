from pathlib import Path
import shutil

MAPE = Path(__file__).parent / "prakse_71"
TIKAI_PARADIT = False


def izveido_prakses_failus():
    MAPE.mkdir()
    for nosaukums in ["foto1.jpg", "foto2.JPG", "referats.docx", "dziesma.mp3", "piezimes.txt"]:
        (MAPE / nosaukums).write_text("prakses fails", encoding="utf-8")
    print("Izveidoju prakses mapi ar 5 failiem.")


def kartot():
    parvietoti = 0

    for fails in MAPE.iterdir():
        if not fails.is_file():
            continue

        pap = fails.suffix.lower()[1:]
        if pap == "":
            pap = "bez_tipa"
        merkis = MAPE / pap 
        if (merkis / fails.name).exists():
            print(f"Izlaižu {fails.name}: mapē {pap}/ jau ir šāds fails")
            continue
        if TIKAI_PARADIT: 
            
            print(f"[tikai parādu] {fails.name} → {pap}/")
        else:
            merkis.mkdir(exist_ok=True)
            shutil.move(fails, merkis / fails.name)
            print(f"{fails.name} → {pap}/")
            parvietoti += 1

    print(f"Pārvietoti faili: {parvietoti}")


if not MAPE.exists():
    izveido_prakses_failus()

kartot()