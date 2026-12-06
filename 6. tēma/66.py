from data_66 import ielade_jautajumus
from spele_66 import spele_quiz
from highscore_66 import saglaba, paradi_top


jautajumi = ielade_jautajumus()
print(f"Ielādēti {len(jautajumi)} jautājumi.")
vards = input("Ievadi savu vārdu: ").strip()
while not vards:
    vards = input("Vārds ir tukšs. Ievadi savu vārdu: ").strip()
punkti = spele_quiz(jautajumi, vards)
saglaba(vards, punkti)
paradi_top()
