# Bioloģijas viktorīna
12. klases programmēšanas projekts. Katrā spēlē programma no desmit jautājumiem nejauši izvēlas piecus dažādus jautājumus. Katra pareiza atbilde dod vienu punktu.

## Palaišana
1. Uzstādi Python 3. Atarhivē projekta ZIP failu.
2. VS Code izvēlies **File → Open Folder** un atver mapi, kurā redzams `66.py`.
3. Izvēlies **Terminal → New Terminal**. Windows datorā ievadi `py 66.py`. Ja Python palaid ar komandu `python` vai `python3`, lieto attiecīgi `python 66.py` vai `python3 66.py`.
4. Ievadi vārdu un katram jautājumam izvēlies atbildes numuru. Pēc piektās atbildes programma saglabā rezultātu un parāda labākos piecus. Ja spēļu ir mazāk, redzēsi visus rezultātus.

## Faili
- `66.py` savieno jautājumu ielādi, spēli, rezultāta saglabāšanu un TOP 5 izvadi.
- `data_66.py` ielādē jautājumus no `66_jautajumi.json`.
- `spele_66.py` izvēlas jautājumus, pārbauda atbildes un saskaita punktus.
- `highscore_66.py` pievieno rezultātu CSV failam un sakārto rezultātus dilstoši.
- `66_highscore.csv` rodas pēc pirmās pabeigtās spēles. Katra rinda satur vārdu un punktus, piemēram, `Anna,4`. Failā paliek visi rezultāti.

## Jautājumu formāts
JSON fails satur sarakstu. Katram jautājumam ir teksts, variantu saraksts un pareizās atbildes indekss. Piemēram:

```json
{"teksts": "Kurā organoīdā notiek fotosintēze?", "varianti": ["Mitohondrijā", "Hloroplastā", "Ribosomā"], "pareizais": 1}
```

Spēlētājam hloroplasts ir 2. variants. JSON indeksus skaita no 0, tāpēc laukā `pareizais` ir 1. Ja papildini failu, atdali jautājumu objektus ar komatu.

## Pārbaude un iesniegšana
1. Sākumā jāparādās tekstam “Ielādēti 10 jautājumi.”
2. Izspēlē trīs spēles ar dažādiem vārdiem. Vienā spēlē atbildi pareizi uz visiem pieciem jautājumiem un pārbaudi, ka rezultāts ir 5/5.
3. Atver CSV failu. Pēc pirmajām trim spēlēm tajā jābūt trim rindām, un TOP sarakstā vispirms jāredz lielākais punktu skaits.
4. GitHub Desktop izvēlies **File → Add local repository** un norādi atarhivēto mapi ar `66.py`. Sadaļā **History** pārbaudi četrus darba soļus.
5. Izvēlies **Publish repository**. Ja izmanto privātu repozitoriju, piešķir skolotājam piekļuvi. Atver **Repository → View on GitHub**, nokopē saiti un iesniedz to. Vēlākas izmaiņas nosūti ar **Push origin**.
