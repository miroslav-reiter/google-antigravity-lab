# 🚀 Google Antigravity Lab

Pripravil som tento lab pre každého, kto si chce Google Antigravity prvýkrát nainštalovať, nastaviť ho a vyskúšať na malom projekte. Porovnávam Antigravity App, terminálový klient Antigravity CLI a samostatné Antigravity IDE. Do cvičení som pridal vlastné fiktívne podklady, kopírovateľné zadanie a spôsob, ako skontrolovať výsledok.

## 📌 Čo je Google Antigravity

Google Antigravity je nástroj na prácu s AI agentom v projekte. Agent vie čítať dostupné podklady, navrhovať zmeny a podľa udelených oprávnení pracovať so súbormi alebo spúšťať nástroje. Tieto tri rozhrania sa líšia najmä tým, kde prácu zadávate a ako kontrolujete výsledok.

| Rozhranie | Na čo slúži | Kedy ho zvoliť |
| --- | --- | --- |
| **Antigravity App** | Samostatná aplikácia na zadávanie úloh agentovi a kontrolu výstupov projektu | Keď chcete pracovať v grafickom rozhraní a najprv si nechať pripraviť plán |
| **Antigravity CLI** | Terminálový klient `agy` s interaktívnym režimom | Keď už máte otvorený terminál v konkrétnom projekte a nepotrebujete ďalšie okno |
| **Antigravity IDE** | Samostatné vývojové prostredie s editorom a integráciou agenta; nie je to to isté ako rozšírenie do cudzieho editora | Keď chcete zároveň upravovať zdrojový súbor a kontrolovať rozdiely priamo v editore |

## 💻 Inštalácia a prvé spustenie

1. **Vyberte správne rozhranie a systém.** Na stránke [Downloads](https://antigravity.google/download/) sú samostatné položky pre App, CLI a IDE. Pri výbere inštalátora si pozrite systém aj architektúru
2. **Spustite App.** Po inštalácii použite účet určený pre túto úlohu a otvorte len nový cvičný priečinok. Na prvé zadanie netreba pripojiť firemný repozitár
3. **Spustite CLI.** Použite postup pre svoj shell z [oficiálneho návodu](https://antigravity.google/docs/getting-started/?tab=cli). V novom termináli overte verziu príkazom nižšie; potom v cvičnom priečinku spustite interaktívne `agy` a dokončite úvodné nastavenie
4. **Spustite IDE.** Použite samostatný inštalátor Antigravity IDE. Po otvorení cvičného priečinka si vyskúšajte zobraziť súbory, otvoriť Markdown a skontrolovať navrhovanú zmenu

```sh
agy --version
agy
```

`agy --version` overuje, či terminál nájde nainštalovaný klient. `agy` otvorí interaktívne rozhranie v aktuálnom priečinku. Ak terminál príkaz nenájde, najprv otvorte nový terminál a skontrolujte umiestnenie nainštalovaného klienta podľa návodu pre svoj systém.

## 🧭 Orientácia v rozhraní

| Miesto | Čo skontrolovať pred prvým zadaním |
| --- | --- |
| **App: priečinok projektu** | Či agent pracuje v správnom priečinku a nevidí viac podkladov, než potrebuje |
| **App: zadanie a výsledok** | Či zadanie pomenúva povolené súbory, čo sa nemá meniť a podľa čoho výstup skontrolujete |
| **CLI: aktuálny priečinok a relácia** | Kde sa relácia spustila, či dôverujete cvičnému priečinku a čo sa chystáte schváliť |
| **IDE: editor a zmeny** | Ktorý súbor je otvorený a ktorý by sa podľa rozdielu skutočne upravil |
| **Všetky rozhrania: účet a oprávnenia** | Či je zvolený správny účet a či lokálna úloha nepotrebuje žiadne externé služby |

## 🔀 Pracovný postup

```text
OTVORIŤ CVIČNÝ PROJEKT → ZADAŤ ÚLOHU → SKONTROLOVAŤ PLÁN → POVOLIŤ VYBRANÚ ZMENU → OVERIŤ VÝSLEDOK
```

Najprv si vypýtajte len návrh a porovnajte ho s vlastným očakávaním. Napríklad zadanie „Z poznámok vytvor plán“ nehovorí, či smie agent prepísať vstup. Zadajte radšej: „Prečítaj iba poznamky.md. Navrhni tri riadky plánu, chýbajúci dátum označ ako neuvedený a teraz nič nezapisuj.“ Až po kontrole povoľte vytvorenie jednoznačne pomenovaného súboru.

## 🎯 Praktické oblasti použitia

1. Pripraviť osnovu dokumentácie z krátkeho zadania
2. Usporiadať poznámky k projektu do plánu práce
3. Vysvetliť štruktúru neznámeho cvičného projektu
4. Opraviť preklep v jedinom súbore bez ďalších úprav
5. Vytvoriť malú stránku HTML a skontrolovať ju v prehliadači
6. Skontrolovať súčty a chýbajúce údaje v cvičnom CSV
7. Navrhnúť testy pre jednoduchý výpočet vrátane hraničnej hodnoty
8. Porovnať dve verzie zadania a vypísať len vecné rozdiely
9. Pripraviť kontrolný zoznam pred odovzdaním menšieho projektu
10. Preniesť použiteľné zadanie z App do CLI alebo IDE a overiť rovnaký výsledok

## 🧪 Praktické cvičenia

[Desať cvičení pre App, CLI a IDE](cvicenia/prve-spustenie.md) obsahuje cvičný Markdown, vzorové CSV, kopírovateľný prompt a očakávaný výsledok pri každej úlohe. Prvé cvičenia sa dajú urobiť bez spúšťania cudzieho kódu či pripájania pracovných služieb.

## 💳 Účty, tarify a kvóty

| Možnosť | Kedy ju zvážiť |
| --- | --- |
| **Osobný účet bez plateného plánu** | Na prvé spustenie a malé cvičenia; najprv zistite, či vám základná kvóta stačí |
| **Google AI Pro** | Pri pravidelnej práci, ak narážate na základné limity |
| **Google AI Ultra** | Pri intenzívnej práci, ak viete pomenovať limit alebo funkciu, ktorú potrebujete |
| **Firemný účet a Google Cloud** | Keď prístup, licencie alebo fakturáciu musí nastaviť správca; osobný plán Pro alebo Ultra nie je sám osebe riešením pre Workspace |

Kapacita úložiska Google One nie je kvóta agenta. Modely, limity, dokupované kredity aj ponuky sa menia, preto porovnajte [plány pre Antigravity](https://antigravity.google/docs/plans/) s cenou v [ponuke Google One](https://one.google.com/about/google-ai-plans/?hl=sk) pre svoj účet. Pred dokúpením kreditov si overte, čo presne sa účtuje.

## 🔒 Bezpečnosť a prenositeľnosť

1. Otvorte iba cvičný priečinok bez klientskych údajov, produkčných nastavení a súborov ako `.env`; prístup k celému disku na prvý pokus netreba
2. Pred schválením akcie skontrolujte príkaz, cieľový priečinok a rozsah zmeny; názov režimu nie je zárukou, že príkaz patrí k vašej úlohe
3. Pokyny nájdené v dokumente považujte za obsah, nie za súhlas s odoslaním súboru, otvorením odkazu alebo zmenou práv
4. Výsledok overte porovnaním súborov alebo vlastným výpočtom. Hlásenie agenta o úspechu nenahrádza kontrolu
5. Pri prenose medzi App, CLI a IDE prenášajte zadanie, potrebné anonymizované vstupy a kritériá. Oprávnenia, účet ani lokálne nastavenia sa skopírovaním textu neprenesú

**Príklad práce so súborom:** Na prehľad objednávok stačia identifikátor, stav a suma. Mená zákazníkov ani prístup do fakturačného systému nie sú potrebné. Ak agent chce pridať ďalší zdroj alebo meniť vstupný súbor, úlohu zastavte a zúžte rozsah.

**Príklad prenosu:** V App pripravte plán z `poznamky.md`, potom do CLI skopírujte rovnaké zadanie. Porovnajte údaje o úlohách a termínoch. Aj pri inom znení musí byť vecne rovnaké, že jeden termín nie je uvedený.

## 📚 Užitočné odkazy a zdroje

1. [Oficiálny web Google Antigravity](https://antigravity.google/)
2. [Inštalátory pre Windows, macOS a Linux](https://antigravity.google/download/)
3. [Prvé spustenie a inštalácia](https://antigravity.google/docs/getting-started/)
4. [Prvé spustenie CLI](https://antigravity.google/docs/getting-started/?tab=cli)
5. [Antigravity IDE a rozšírenia pre editory](https://antigravity.google/docs/getting-started/?tab=ide)
6. [Nastavenia aplikácie a oprávnenia agenta](https://antigravity.google/docs/settings/)
7. [Oficiálny prehľad cien a plánov Antigravity](https://antigravity.google/pricing/)
8. [Podrobnosti o kvótach a účtoch](https://antigravity.google/docs/plans/)
9. [Plány umelej inteligencie Google One](https://one.google.com/about/google-ai-plans/?hl=sk)
