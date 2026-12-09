### 7.1 Ko var automatizēt?

- **Process:** Telefona fotoattēlu sakārtošana pēc ekskursijas.
- **Ievade:** 120 nesakārtoti fotoattēli telefonā.
- **Izvade:** Datorā ir mape “Ekskursija”, kurā fotoattēli sakārtoti pa uzņemšanas datumiem, un albums ar maniem izvēlētajiem fotoattēliem.

| Nr. | Solis | A/D/N | Kāpēc |
|---|---|---|---|
| 1 | Pievienoju telefonu datoram ar USB kabeli. | N | Kabelis man jāpievieno ar rokām. |
| 2 | Nokopēju ekskursijas fotoattēlus no telefona mapē “Ekskursija”. | D | Es izvēlos ekskursijas fotoattēlus, un dators tos nokopē. |
| 3 | Nolasu katra fotoattēla uzņemšanas datumu. | A | Programma var nolasīt datumu no katra fotoattēla metadatiem. |
| 4 | Katram atšķirīgajam datumam izveidoju vienu apakšmapi. | A | Ja attiecīgā datuma mapes vēl nav, programma to izveido. |
| 5 | Pārvietoju katru fotoattēlu uz tā uzņemšanas datuma mapi. | A | Visiem fotoattēliem ir viens noteikums – mapes nosaukumam jāsakrīt ar uzņemšanas datumu. |

| 6 | Izvēlos fotoattēlus ekskursijas albumam. | D | Programma parāda priekšskatījumus, bet es izlemju, kurus fotoattēlus iekļaut albumā. |

Programma varētu manā vietā izdarīt soli Nr. 5, jo tā var nolasīt fotoattēla uzņemšanas datumu un pēc tā izvēlēties atbilstošo mapi.

Programmu, kas pārvieto failus, vispirms palaiž ar TIKAI_PARADIT = True, jo tad var pārbaudīt, uz kuru mapi nonāks katrs fails, pirms programma to pārvieto.

Bez pārbaudes exists() mana programma pārrakstīja mapē txt esošo failu piezimes.txt, un tā iepriekšējais saturs pazuda.