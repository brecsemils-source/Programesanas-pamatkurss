# Bioloģijas viktorīna

Spēlētājs ievada savu vārdu un atbild uz 5 nejauši izvēlētiem jautājumiem no 10 bioloģijas jautājumiem. Par katru pareizo atbildi var iegūt 1 punktu. Spēles beigās programma parāda rezultātu un piecus labākos līdzšinējos rezultātus.

## Kā palaist spēli

1. Datorā jābūt instalētam Python 3.
2. Atver projekta mapi programmā Visual Studio Code.
3. Izvēlies **Terminal → New Terminal**.
4. Terminālī ieraksti `.\66.py` un nospied Enter. Ja lieto macOS vai Linux, ieraksti `python3 .\66.py`.
5. Ievadi savu vārdu. Lai atbildētu uz jautājumu, ievadi izvēlētā varianta numuru no 1 līdz 3 un nospied Enter.

## Jautājumu JSON formāts

Failā `66_jautajumi.json` visi jautājumi ir apkopoti vienā sarakstā. Katram jautājumam ir trīs lauki: `teksts` satur jautājumu, `varianti` satur iespējamās atbildes, un `pareizais` norāda pareizās atbildes indeksu.

```json
[
  {
    "teksts": "Kurā organoīdā notiek fotosintēze?",
    "varianti": ["Mitohondrijā", "Hloroplastā", "Ribosomā"],
    "pareizais": 1
  }
]
```

Šajā piemērā pareizā atbilde ir “Hloroplastā”. Spēlētājs ievada `2`, jo tas ir otrais variants. Failā tā indekss ir `1`, jo indeksus skaita no nulles.

## Rezultātu saglabāšana

Pēc katras spēles programma failam `66_highscore.csv` pievieno vienu rindu ar spēlētāja vārdu un punktu skaitu. Piemēram, `Anna,4` nozīmē, ka Anna ieguva 4 punktus no 5. Programma sakārto rezultātus no lielākā uz mazāko un parāda TOP 5.
