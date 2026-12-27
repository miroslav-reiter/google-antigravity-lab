# 🚀 Google Antigravity - Slash Commands a Režimy Agentov

Praktický návod na používanie ôsmich príkazov v Google Antigravity: `/goal`, `/compact`, `/schedule`, `/browser`, `/plan`, `/grill-me`, `/teamwork` a `/learn`. Naučíte sa vybrať správny pracovný postup, formulovať dopyt, nastaviť hranice a skontrolovať výsledok.

[Späť na Google Antigravity Lab](README.md)

## 🧭 Ako začať

![Ponuka ôsmich slash commands v používateľskom rozhraní Google Antigravity](obrazky/slash-commands-antigravity.png)

*Autentická snímka používateľského rozhrania dodaná autorom labu. Zobrazovanie príkazov závisí od rozhrania, verzie, účtu a dostupných funkcií.*

Príkazy začínajú lomkou. Nie sú to Bash, PowerShell ani príkazy operačného systému. Zadajte ich do poľa na komunikáciu s agentom. V aplikácii, mobilnom rozhraní alebo interaktívnom CLI napíšte `/` a vyberte položku z aktuálnej ponuky. Samotné zobrazenie ponuky nespúšťa úlohu.

1. Otvorte správny projekt a vyberte pracovné prostredie.
2. Vyberte model a skontrolujte povolenia agenta.
3. Zadajte príkaz na začiatok správy. Ak vyžaduje zadanie, za príkaz napíšte cieľ.
4. Odoslaním správy spustíte príslušný pracovný postup.
5. Posúďte plán, požiadavky na prístup a výsledok. Neschvaľujte akcie, ktoré presahujú zadanie.

V príkladoch nižšie zadávajte vždy celý blok do konverzácie Antigravity. Otvorte pracovnú kópiu tohto repozitára; všetky uvedené relatívne cesty vychádzajú z jeho koreňa. [Testovacie materiály a návody na ich použitie](materialy/slash-commands-and-modes/README.md) sú súčasťou labu. Vstupy zachovajte bez zmeny; výstupné reporty, logy a testovacie dôkazy vytvárajte až počas cvičenia.

## 📋 Prehľad Príkazov a Dostupnosti

| Príkaz | Účel | Syntax dopytu | Podporované rozhrania |
| --- | --- | --- | --- |
| 🎯 `/goal` | Dlhšia úloha s doloženým dokončením | `/goal <cieľ>` | App, CLI, IDE a podporované rozšírenia |
| 🗜️ `/compact` | Skrátenie kontextu existujúcej konverzácie | `/compact` alebo `/compact <pokyn>` | App, CLI |
| ⏰ `/schedule` | Jednorazová alebo opakovaná kontrola v relácii | `/schedule <čas a úloha>` | App, CLI, IDE a podporované rozšírenia |
| 🌐 `/browser` | Vizuálne overovanie a ďalšie webové úlohy | `/browser <webová úloha>` | App, CLI, IDE a podporované rozšírenia; podľa prístupu |
| 🗺️ `/plan` | Návrh postupu pred zásahom | `/plan` alebo `/plan <úloha>` | App, CLI, IDE a rozšírenia (všetky editory podľa katalógu) |
| 💬 `/grill-me` | Otázky na spresnenie požiadaviek | `/grill-me <úloha>` | App, CLI, IDE a podporované rozšírenia |
| 👥 `/teamwork` | Koordinovaná práca viacerých agentov | `/teamwork <cieľ>` | App, CLI a podporované IDE rozhrania; platené plány |
| 🧠 `/learn` | Uloženie opakovane použiteľného pravidla alebo skillu | `/learn` alebo `/learn <pokyn>` | App, CLI, IDE a podporované rozšírenia |

Dostupnosť je overená podľa oficiálneho katalógu Google. Pri väčšine príkazov všeobecné označenie IDE extensions znamená VS Code, Visual Studio a Eclipse, pokiaľ konkrétna stránka neurčuje inak. Samostatné Antigravity IDE zdieľa príkazy s rozšírením VS Code. Mobilná ponuka môže obsahovať príkazy z pripojenej relácie; nepovažujte to za potvrdenie, že všetky tieto príkazy sú samostatne dostupné v každom mobilnom alebo webovom prostredí.

**Model verzus režim:** Model je jazykový model, ktorý spracúva zadanie. Slash command vyvoláva pracovný postup platformy. Dokumentácia neuvádza samostatnú povinnú rodinu modelov pri každom z týchto ôsmich príkazov. Vyberajte z modelov, ktoré váš účet skutočne ponúka. Pri dlhej úlohe sledujte kvótu; pri Teamwork potrebujete platený plán. Príkazy `/plan`, `/grill-me` sú podľa Google dostupné na všetkých plánoch. Browser má osobitné technické a organizačné podmienky.

### 🧩 Vzťahy Medzi Príkazmi

Príkazy nie sú povinnými krokmi jedného procesu. Podľa typu zadania si vyberte samostatný režim alebo ich zmysluplne kombinujte. Plán alebo spresnenie môže predchádzať vykonaniu; webový agent, tím a plánovanie sa používajú len podľa potreby.

```mermaid
flowchart TB
    A["🎯 Zadanie"] --> P{"Potrebujete<br/>spresnenie?"}
    P -->|Áno| G["/grill-me<br/>Otázky"]
    G --> L["/plan<br/>Návrh"]
    P -->|Nie| L
    L -->|Po schválení| O["/goal<br/>Dlhší cieľ"]
    O --> D{"Podľa potreby"}
    D --> B["/browser<br/>Webový subagent"]
    D --> T["/teamwork<br/>Platený plán"]
    D --> S["/schedule<br/>Platná relácia"]
    D --> R["✅ Výsledok"]
    B --> R
    T --> R
    S --> R
    O -.-> C["/compact<br/>Skráti kontext"]
    C -.-> O
    R --> N["/learn<br/>Návrh znalosti"]
    N -->|Po schválení| K["✅ Pravidlo / skill"]
    classDef normal fill:#dbeafe,stroke:#1d4ed8,color:#172554
    classDef decision fill:#fff3cd,stroke:#b45309,color:#78350f
    classDef done fill:#dcfce7,stroke:#15803d,color:#14532d
    class A,G,L,O,B,T,S,C,N normal
    class P,D decision
    class R,K done
```

Dlhší cieľ aj `/schedule` sledujte v aktívnej relácii a podľa jej dostupnosti. `/compact` upravuje kontext, nie projektové súbory. Návrh `/learn` je možné posúdiť a uložiť po schválení. Pri jednoduchej úlohe nie je potrebný plán ani celý tím.

## 🎯 /goal - Dokončenie Konkrétneho Cieľa

### Čo robí a kedy ho použiť

Udržuje cieľ aktívny, aj keď by agent pri bežnom dopyte už ukončil odpoveď. Pred ukončením sa má vrátiť ku kritériám a overiť ich pomocou skutočných výsledkov, napríklad obsahu súboru alebo testov. Nie je to nový model ani povolenie neobmedzeného prístupu. Zásahy naďalej závisia od oprávnení a pravidiel kontroly.

Použite ho pri rozsahovo jasnej úlohe s viacerými krokmi, ktorú chcete uzavrieť preukázateľným výstupom. Na jednoduchú otázku alebo drobný preklep je zbytočný. Ak neviete opísať dokončenie, najprv použite plán alebo rozhovor.

**Syntax:** `/goal <merateľný cieľ>`. V jednej konverzácii môže byť aktívny iba jeden cieľ. Nový cieľ nahradí predchádzajúci. Nie je tu všeobecný limit iterácií, preto stanovte jasný rozsah, hranice, dôkazy a podmienku zastavenia. Aktívny cieľ môžete zastaviť správou, ktorá to výslovne žiada.

### Praktický Dopyt 1 - Kontrola Mesačného Exportu

```text
/goal Priprav overený mesačný report z testovacieho súboru materialy/slash-commands-and-modes/export-predajov.csv.

Goal: Súhrn tržieb podľa mesiaca, kategórie a regiónu.
Context: Ide o internú kontrolu údajov pred odovzdaním reportu.
Source: Použi iba materialy/slash-commands-and-modes/export-predajov.csv a materialy/slash-commands-and-modes/popis-stlpcov.md v pracovnej kópii.
Expectation: Ulož report.md s tabuľkou výsledkov, zdokumentuj spôsob agregácie a nezrovnalosti; porovnaj celkový súčet so vstupom.
Nemeň vstupné súbory a neposielaj ich na web. Ak chýba schéma alebo údaje nie je možné spoľahlivo spracovať, zastav a uveď dôvod.
```

**Kontrola:** Otvorte výsledný Markdown, porovnajte súčty so zdrojom a skontrolujte, že report označuje chýbajúce hodnoty bez odhadu.

### Praktický Dopyt 2 - Kontrolovaná Oprava Aplikácie

```text
/goal Oprav nefunkčný filter objednávok v testovacej aplikácii.

Najprv prečítaj materialy/slash-commands-and-modes/filter-objednavok/README.md a reprodukuj opísanú chybu v dodanej pracovnej kópii modulu a testov. Uprav iba modul filtrovania a súvisiace testy v pracovnej vetve. Over správanie pri rôznych stavoch objednávok a pri kombinácii dátumu so stavom.
Za dokončenie považuj reprodukovanú pôvodnú chybu, funkčný filter, úspešné súvisiace testy a prehľad diffu.
Nepridávaj nové závislosti, nemeň databázu a nevykonávaj push ani nasadenie. Ak je potrebný zásah mimo dohodnutého modulu, počkaj na schválenie.
```

**Kontrola:** Skontrolujte skutočné výstupy testov, zmenené súbory a výsledok manuálnej kontroly.

## 🗜️ /compact - Kompaktovanie Kontextu

### Čo robí a kedy ho použiť

Dlhá konverzácia spotrebúva kontext modelu. `/compact` vytvorí kontrolný bod, ktorý zachytí dôležité zistenia, rozhodnutia a stav úlohy. Staršie surové kroky nahradí kratším kontextom pre ďalšie požiadavky. História zostáva dostupná a toto samotné zhrnutie nemení pracovné súbory.

Spustite ho po ukončenej analýze, pri dlhom ladení alebo medzi etapami projektu. Nepoužívajte ho ako náhradu zálohy, zmazania histórie alebo dokončenia úlohy. Ak potrebujete pred pokračovaním zachovať presné rozhodnutia, dôležité hodnoty a názvy súborov, výslovne ich zdôraznite.

**Syntax:** `/compact` skompaktuje a zastaví aktuálny krok. `/compact <pokyn>` skráti kontext a následne spracuje aj nový pokyn. Musí byť na začiatku správy. V CLI môžete spotrebu kontextu pred a po skontrolovať cez `/context`.

### Praktický Dopyt 3 - Kontrolný Bod Po Analýze Požiadaviek

```text
/compact Zachovaj schválené požiadavky k evidencii zásob, zvlášť testovací vstup materialy/slash-commands-and-modes/zasoby.csv, dohodnutý dátový model, rozhodnutie o ukladaní bez osobných údajov a všetky otvorené otázky.
V novom kontexte uveď stručný kontrolný bod a navrhni najbližší krok. Zatiaľ nič neupravuj.
```

### Praktický Dopyt 4 - Pokračovanie Po Ladení

```text
/compact Pri zhrnutí zachovaj pôvodný opis chyby z materialy/slash-commands-and-modes/filter-objednavok/README.md, presnú reprodukciu, dotknuté súbory, už vykonané testy a ich výsledky aj neúspešné pokusy.
Potom navrhni ďalšiu odlišnú diagnostickú hypotézu. Nespúšťaj ďalšie zásahy do súborov, kým nepotvrdím riešenie.
```

**Kontrola oboch:** Porovnajte checkpoint s pôvodnými dôležitými rozhodnutiami. Ak zhrnutie vynechalo konkrétnu hodnotu, prečítajte pôvodnú správu a doplňte ju skôr, než agent pokračuje.

## ⏰ /schedule - Naplánovaná Kontrola v Konverzácii

### Čo robí a kedy ho použiť

Agent sa vráti k úlohe po určenom čase alebo opakovane podľa plánu. Po zadaní nemusí blokovať konverzáciu čakaním. Možno zadať čas prirodzeným jazykom, trvanie alebo päťpolový cron.

`/schedule` je viazaný na aktuálnu reláciu. Pri dlhších bezobslužných úlohách, ktoré majú prežiť reštart alebo vypnutie zariadenia, je odlišnou možnosťou `/automation`. Pri plánovaní si overte časové pásmo a to, či relácia a počítač ostanú dostupné.

**Syntax:** `/schedule <kedy>, <čo vykonať>`. Interné voliteľné parametre zahŕňajú jednorazové trvanie a podmienku predčasného zrušenia alebo opakovaný cron a limit iterácií. Nejde o príkaz shellu. V príkladoch používame dokumentovaný prirodzený jazyk namiesto domnelých prepínačov. Aktívne plánovania môžete vypísať a zrušiť prostredníctvom agenta; v CLI existuje aj prehľad `/tasks`.

### Praktický Dopyt 5 - Jednorazová Kontrola Exportu

```text
/schedule o 10 minút skontroluj, či sa dokončil rozpracovaný testovací export z materialy/slash-commands-and-modes/export-predajov.csv do priečinka materialy/slash-commands-and-modes/vystup/.

Ak je export dostupný, uveď názov súboru, stav a počet spracovaných záznamov podľa doloženého logu. Ak nie je hotový, uveď posledný overený stav bez vymýšľania čísel.
Nespúšťaj nový export, nič nemaž a neodosielaj súbory mimo projektu.
```

### Praktický Dopyt 6 - Krátkodobé Opakované Sledovanie Testov

```text
/schedule každých 5 minút počas najbližších 30 minút kontroluj stav testov z materialy/slash-commands-and-modes/filter-objednavok/ v už bežiacej relácii.

Zaujíma ma len zmena stavu: testy úspešné, neúspešné alebo zablokované.
Ak sa testy skončia, uveď výsledok a ukonči sledovanie. Neopakuj neúspešný test automaticky, nemeň kód a nič nenasadzuj.
```

**Kontrola:** Pred odchodom si nechajte agentom vypísať čas, úlohu, stav, maximálny počet opakovaní a podmienku ukončenia. Ak sledovanie už nepotrebujete, zrušte ho.

## 🌐 /browser - Práca Webového Agenta

### Čo robí a kedy ho použiť

Hlavný agent deleguje konkrétnu úlohu špecializovanému browser subagentovi. Ten vie pracovať s používateľským rozhraním, zobraziť stránku, zaznamenať dôkaz, preskúmať konzolu alebo vykonať povolenú interakciu. Je vhodný najmä na overovanie aplikácií a webových postupov.

**Syntax:** `/browser <konkrétna úloha>`. Určte presnú adresu, akcie, ktoré smie vykonať, čo nesmie meniť a požadovaný dôkaz. Nepoužívajte ho na obchádzanie autentifikácie, bezpečnostných pravidiel alebo ochrany stránok. Pri čítaní lokálneho CSV nie je prehliadač potrebný.

### Dostupnosť a Nastavenia

- App s podporovaným účtom: môže použiť vstavaný prehliadač a oddelené karty, bez inštalácie Chrome pre tento režim.
- CLI, IDE alebo App v režime Chrome fallback: potrebuje bežiaci Chrome 144+ na rovnakom počítači, povolené remote debug a podľa rozhrania Node.js/`npx`. Oficiálny postup Google je na odkaze. Použite testovací profil a povoľte iba konkrétnu úlohu.
- Pri spravovaných Gemini Enterprise účtoch môže byť potrebné, aby administrátor organizácie povolil Browser access. Ak funkcia nie je dostupná, skontrolujte účet, verziu a pravidlá správcu; neobchádzajte obmedzenia.
- Rozdiely medzi vstavaným prehliadačom a Chrome DevTools MCP ovplyvňujú dostupnosť niektorých diagnostických funkcií. `/browser` nie je zárukou prístupu ku každej stránke ani používateľskému účtu.

### Praktický Dopyt 7 - Overenie Responzívneho Rozhrania

Pred oboma browser cvičeniami spustite lokálny server podľa [návodu k testovaciemu webu](materialy/slash-commands-and-modes/web/README.md).

```text
/browser Otvor testovaciu lokálnu adresu http://localhost:3000/dashboard/ po spustení servera podľa materialy/slash-commands-and-modes/web/README.md.

Over, či sa tabuľka a grafy zobrazujú na šírke 1440 px a 390 px, či sa dá ovládať navigácia a či sa dlhé názvy neprekrývajú. Zachyť snímku oboch zobrazení a vypíš pozorované chyby.
Použi iba testovacie dáta; neprihlasuj sa do produkčných systémov a neupravuj web.
```

### Praktický Dopyt 8 - Kontrola Dokumentácie

```text
/browser V otvorenom testovacom projekte skontroluj stránku dokumentácie na adrese http://localhost:3000/docs/ po spustení servera podľa materialy/slash-commands-and-modes/web/README.md.

Prejdi dostupné položky navigácie, porovnaj ich s osnovou v materialy/slash-commands-and-modes/web/README.md a zaznamenaj nefunkčné odkazy, nesprávne nadpisy a chybové hlásenia. Ku každému nálezu pridaj pozorovaný dôkaz a presnú lokalitu.
Neodosielaj formuláre, nemeň obsah a neotváraj externé prihlásené stránky.
```

**Kontrola:** Pri prvom dopyte si pozrite snímky v oboch šírkach; pri druhom skontrolujte niekoľko zaznamenaných nálezov. Rozlišujte medzi tým, čo agent reálne videl, a jeho návrhmi na opravu.

## 🗺️ /plan - Plánovanie Pred Vykonaním

### Čo robí a kedy ho použiť

Vhodný pri viacstupňovej úlohe, nejasných požiadavkách, zmene architektúry alebo zmene existujúceho projektu. Agent najprv preskúma podklady, identifikuje nejasnosti a pripraví kontrolovateľný Implementation Plan s krokmi a overovaním.

**Syntax:** `/plan <úloha>` alebo samostatné `/plan`. Samostatný príkaz spustí zistenie požiadaviek podľa pracovného prostredia. Plán môžete komentovať a upravovať. V App je postup schválenia označený `Proceed`. Podmienky automatickej kontroly plánu závisia od nastavenia Plan Review Policy; vopred nedávajte plošný súhlas na zápis. Samotný plán nie je úspešnou implementáciou.

### Praktický Dopyt 9 - Návrh Evidencie Zákazníckych Dopytov

```text
/plan Navrhni internú evidenciu zákazníckych dopytov z materialy/slash-commands-and-modes/zakaznicke-dopyty.csv.

Priprav dátový model, stavy dopytu, spôsob vyhľadávania, filtrovania, pridelenia zodpovednosti a exportu. Navrhni štruktúru projektu, technológie vhodné pre malý lokálny nástroj a spôsob overenia výsledku.
Zatiaľ nevytváraj súbory ani nepripájaj externé služby. Pri rozhodovaní medzi možnosťami vysvetli dôsledky pre údržbu.
```

### Praktický Dopyt 10 - Bezpečný Refaktoring Reportu

```text
/plan Ako zjednodušiť existujúci generátor mesačných reportov v materialy/slash-commands-and-modes/reporting/ bez zmeny výstupného formátu?

Preskúmaj iba pracovnú kópiu. Identifikuj duplicity, prehľad závislostí, riziká pre kompatibilitu a postupnú migráciu. V pláne uveď, ktoré súbory sa zmenia, spôsob porovnania pôvodných a nových reportov a možnosť návratu.
Kód ani vstupy zatiaľ nemeň.
```

**Kontrola:** Plán musí pomenovať dotknuté komponenty, hranice, riziká, očakávaný výstup a overenie. Ak obsahuje nepotrebné zásahy, opravte ho pred schválením.

## 💬 /grill-me - Spresnenie Požiadaviek Rozhovorom

### Čo robí a kedy ho použiť

Agent vedie s používateľom postupný rozhovor o rozhodnutiach, ktoré nevie spoľahlivo odvodiť zo zadania. Na každú otázku môže navrhnúť odporúčanú odpoveď. Pri technických otázkach má využiť projektové súbory namiesto pýtania sa na niečo, čo v nich nájde.

**Syntax:** `/grill-me <úloha>`; dokumentácia pripúšťa aj príkaz bez úlohy. Pri samostatnom `/grill-me` môže agent po dohode prejsť k vykonaniu. Ak chcete najprv písomný plán a výslovnú kontrolu, použite `/plan /grill-me <úloha>`. Nie je to režim neobmedzeného čítania a na exploráciu naďalej platia povolenia.

Nepoužívajte ho pri jednoznačnom preklepe alebo rýchlom faktickom dopyte, kde rozhovor nepridá hodnotu.

### Praktický Dopyt 11 - Ujasnenie CRM Evidencie

```text
/grill-me Pomôž mi spresniť požiadavky na malý interný nástroj na evidenciu dopytov a obchodných príležitostí pomocou materialy/slash-commands-and-modes/zakaznicke-dopyty.csv.

Pýtaj sa po jednej otázke. Zameraj sa na roly používateľov, stavový proces, evidované údaje, prístupové práva, export a zodpovednosť za údaje. Odporuč odpoveď a vysvetli praktický dôsledok.
Po rozhovore zhrň dohodnuté rozhodnutia; výslovne počkaj pred zmenou projektu.
```

### Praktický Dopyt 12 - Dátová Kvalita a Výsledný Report

```text
/plan /grill-me Navrhni nástroj na kontrolu kvality mesačných CSV exportov z testovacieho účtovného systému. Použi materialy/slash-commands-and-modes/uctovny-export-kontrola.csv a materialy/slash-commands-and-modes/uctovny-export-schema.md.

Spresni pravidlá pre prázdne hodnoty, duplicity, neplatné dátumy, sumy a chybnú štruktúru. Po každej otázke vysvetli, ako rozhodnutie ovplyvní výsledný report.
Po dohode vytvor kontrolovateľný implementačný plán, nič zatiaľ nezapisuj.
```

**Kontrola:** Overte, že agent neprešiel mlčky cez otvorené rozhodnutia a že finálny návrh odráža vaše odpovede.

## 👥 /teamwork - Koordinácia Viacerých Agentov

### Čo robí a kedy ho použiť

Využíva organizovaný tím agentov pre rozsiahly projekt s etapami, paralelnými úlohami a nezávislou kontrolou. Dokumentácia opisuje najprv rozhovor o rozsahu a schválenie výsledného zadania, potom samostatnú koordinovanú prácu. Roly Sentinel a Project Orchestrator riadia úlohy, Explorers skúmajú podklady, Workers implementujú a nezávislé kontrolné roly hodnotia výsledky.

**Syntax:** `/teamwork <cieľ>`. Ide o funkciu platených plánov. Pred spustením skontrolujte projektový priečinok a kritériá. Tím používa vyhradené pracovné prostredia a delí zodpovednosť za súbory, ale stále je potrebné posúdiť zmeny, povolenia, spotrebu zdrojov a výsledky. Pri viacdňovom projekte si overte reálny stav relácie a dostupnú kvótu.

Dokumentácia rozlišuje preverovanie pre bežný vývoj (`development`), reprodukovateľné ukážky (`demo`) a prísnu nezávislú evaluáciu (`benchmark`). Ide o interné nastavenia integrity podľa dohody, nie o vymyslené používateľské prepínače.

Nepoužívajte tím kvôli úprave jediného nadpisu alebo malej analýze. Pri jednoduchej paralelnej práci postačí užší subagent alebo iný vhodný pracovný postup.

### Praktický Dopyt 13 - Modernizácia Interného Reportingového Nástroja

```text
/teamwork Modernizuj testovaciu kópiu existujúceho interného reportingového nástroja.

Cieľ: Oddeliť import, validáciu, agregáciu a prezentáciu výsledkov do udržiavateľných modulov.
Podklady: pracovná kópia materialy/slash-commands-and-modes/reporting/, materialy/slash-commands-and-modes/export-predajov.csv a materialy/slash-commands-and-modes/popis-stlpcov.md.
Rozdeľ projekt na etapy a pre každú navrhni nezávislé overovanie. Zachovaj kompatibilitu výstupu a poskytni testovacie dôkazy, diff a návod na spustenie.
Najprv dohodni rozsah a vyhradený adresár. Nepoužívaj produkčné dáta ani účty, nevykonávaj push a nič nenasadzuj.
```

### Praktický Dopyt 14 - Komplexná Revízia Technického Návrhu

```text
/teamwork Vykonaj nezávislú tímovú revíziu návrhu interného systému na správu požiadaviek.

Používaj iba materialy/slash-commands-and-modes/navrh-systemu.md s diagramom a materialy/slash-commands-and-modes/zakaznicke-dopyty.csv. Rozdeľ perspektívy na dátový model, používateľské rozhranie, prevádzku, kvalitu a ochranu údajov. Každý nález odlíš od predpokladu a dolož ho konkrétnou časťou návrhu.
Výstupom má byť zjednotený review-report.md s prioritizáciou rizík a otvorenými otázkami. Pôvodné dokumenty nemeň, externé služby nepripájaj.
```

**Kontrola:** Pred vykonaním schváľte presný rozsah. Po dokončení si pozrite etapy, nezávislé hodnotenia, skutočné výstupy a otvorené nedostatky. Tvrdenie agenta o úspešnej kontrole nenahrádza dôkaz.

## 🧠 /learn - Opakovane Použiteľné Pravidlá a Skilly

### Čo robí a kedy ho použiť

Po úspešnom riešení alebo oprave agentovho postupu môže príkaz pomôcť zaznamenať naučené pravidlo či zručnosť. **Rule** je obvykle trvalá podmienka a **Skill** opakovateľný pracovný postup. Google uvádza, že sa má najprv vytvoriť návrh, ktorý používateľ skontroluje, a až po schválení sa zapíšu konfiguračné súbory.

**Syntax:** `/learn` alebo `/learn <konkrétna lekcia>`. Návrh sa môže zobraziť ako `learning_proposal.md`. Kontrolujte, či ide o rozsah projektu alebo globálny rozsah. Typické projektové pravidlá sú v `AGENTS.md`, `GEMINI.md` alebo `.agents/rules/`; projektové skilly pod `.agents/skills/<name>/SKILL.md`. Dokumentácia uvádza aj príslušné globálne cesty a podmienky frontmatteru. Vždy sa riaďte nájdenou existujúcou konfiguráciou.

Nejde o zmenu váh modelu, všeobecné trénovanie Gemini ani automatické povolenie pre budúce akcie. Nepoužívajte ho na uloženie hesiel, zákazníckych údajov, jednorazových pokynov alebo neoverených záverov.

### Praktický Dopyt 15 - Pravidlo pre Zápis a Kontrolu

```text
/learn Navrhni projektové pravidlo z poslednej kontroly práce.

Pri úpravách tohto projektu musí agent upravovať iba označené súbory, pred zásahom určiť rozsah a po skončení preukázať výsledok pomocou diffu alebo skutočného výstupu. Vstupy a existujúce zmeny používateľa treba zachovať.
Najprv ukáž návrh textu, umiestnenie a presný diff. Nepíš ho globálne ani automaticky, počkaj na potvrdenie.
```

### Praktický Dopyt 16 - Skill pre Kvalitu Exportov

```text
/learn Zachyť opakovane použiteľný postup kontroly testovacích CSV exportov, ktorý sme v tejto relácii overili na materialy/slash-commands-and-modes/uctovny-export-kontrola.csv a materialy/slash-commands-and-modes/uctovny-export-schema.md.

Skill má obsahovať kontrolu hlavičky, dátových typov a duplicít, zistenie chýbajúcich hodnôt, porovnanie súčtov, štruktúru výstupného reportu a postup pri neznámej schéme. Vstupný súbor nesmie meniť.
Najprv zisti, či už podobný skill existuje, priprav návrh prípadnej aktualizácie a uveď zdroje, povolenia a očakávaný výsledok. Bez schválenia nič nezapisuj.
```

**Kontrola:** Prečítajte návrh pravidla alebo skillu, skontrolujte jeho rozsah, obsah, absenciu citlivých údajov a spôsob použitia. Po schválení otvorte presný súbor a skúste nové bezpečné zadanie v testovacom projekte.

## 🔄 Kombinované Pracovné Postupy

Príkazy možno zadať za sebou na začiatku jedného dopytu, oddelené medzerou alebo novým riadkom. Po prvom obyčajnom slove sa nasledujúci text interpretuje ako zadanie. Dokumentácia výslovne uvádza kombináciu `/plan /grill-me`. Pri odlišných fázach je prehľadnejšie použiť samostatné správy.

### Workflow 1 - Od Nápadu k Výsledku

```text
/plan /grill-me Navrhni jednoduchý nástroj pre správu katalógu školení. Pracuj s materialy/slash-commands-and-modes/katalog-skoleni.csv, spresni používateľov, funkcie a očakávané výstupy. Najprv priprav plán bez zásahu do súborov.
```

Po kontrole a schválení plánu pokračujte **samostatným dopytom**:

```text
/goal V pracovnej kópii realizuj výhradne schválený plán katalógu školení. Zahrň vyhľadávanie, filtre, import a čitateľnú dokumentáciu. Over funkcie, zachovaj pôvodný vstup materialy/slash-commands-and-modes/katalog-skoleni.csv a odovzdaj diff, výsledky testov a návod na spustenie. Nenasadzuj aplikáciu.
```

Nakoniec po spustení lokálneho projektu:

```text
/browser Na lokálnej adrese projektu over katalóg a vyhľadávanie, skontroluj mobilné zobrazenie a otvorenie detailu. Pridaj snímky obrazovky a zoznam neoverených funkcií. Nič nepublikuj.
```

### Workflow 2 - Dlhá Kontrola a Záznam Znalosti

```text
/compact Zachovaj z poslednej etapy potvrdené pravidlá kontroly exportu materialy/slash-commands-and-modes/uctovny-export-kontrola.csv, jeho schému materialy/slash-commands-and-modes/uctovny-export-schema.md, spustené testy a otvorené otázky. Vypíš stav bez zápisu.
```

Po dokončení samostatného testu môžete zadať:

```text
/learn Navrhni projektový skill pre opakovateľnú kontrolu exportu materialy/slash-commands-and-modes/uctovny-export-kontrola.csv. Ako zdroj pravidiel použi materialy/slash-commands-and-modes/uctovny-export-schema.md a len postupy preukázané v teste; návrh ukáž pred uložením.
```

### Workflow 3 - Sledovanie Dlhšej Úlohy

```text
/schedule každých 10 minút počas najbližšej hodiny uveď overený stav dlhšieho schváleného cieľa. Pri dokončení, chybe alebo potrebe schválenia ukonči sledovanie. Nevytváraj ďalšie úlohy bez môjho pokynu.
```

**Odporúčanie:** Pri prvom projekte používajte `/plan` a následne bežný dopyt. Až keď viete pomenovať podmienky dokončenia, vyskúšajte `/goal`. Používanie `/teamwork` má význam pri skutočnej potrebe práce viacerých špecializovaných agentov.

## ⌨️ Klávesové Skratky

Nasledujúce skratky sú overené v oficiálnom cheat sheete. Platí predvolené nastavenie; prispôsobené skratky sa môžu líšiť.

### Antigravity App (Desktop)

| Funkcia | Windows / Linux | macOS |
| --- | --- | --- |
| 🔎 Prehľad konverzácií | `Ctrl + K` | `Cmd + K` |
| 📁 Vyhľadanie súboru | `Ctrl + P` | `Cmd + P` |
| ⌨️ Paleta príkazov | `Ctrl + Shift + P` | `Cmd + Shift + P` |
| 📂 Výber projektu | `Ctrl + ;` | `Cmd + ;` |
| 🖥️ Výber pracovného prostredia | `Ctrl + .` | `Cmd + .` |
| 🧠 Výber modelu | `Ctrl + /` | `Cmd + /` |
| 💬 Vstup správy / citácia výberu | `Ctrl + L` alebo `Ctrl + I` | `Cmd + L` alebo `Cmd + I` |
| ✉️ Odoslanie dopytu | `Enter` | `Enter` |
| ↵ Nový riadok | `Shift + Enter` | `Shift + Enter` |
| ➕ Nová konverzácia | `Ctrl + N` | `Cmd + N` |
| 🛑 Prerušenie aktuálnej odpovede | `Ctrl + D` | `Ctrl + C` |
| ✅ Schválenie čakajúceho kroku | `Alt + Enter` | `Option + Enter` |
| ❌ Odmietnutie čakajúceho kroku | `Alt + Shift + Backspace` | `Option + Shift + Backspace` |
| 🖥️ Zobrazenie terminálu | `Ctrl + J` | `Cmd + J` |
| 🎙️ Hlasový vstup | `Ctrl + M` | `Ctrl + M` |
| 🧩 Bočný panel s výstupmi | `Ctrl + Shift + B` | `Cmd + Shift + B` |

V bežnej webovej karte môže prehliadač rezervovať niektoré kombinácie. Používajte alternatívy uvedené v oficiálnom cheat sheete, nie automaticky všetky desktopové skratky.

### Antigravity CLI (Interaktívny Terminál)

| Funkcia | Windows / Linux | macOS |
| --- | --- | --- |
| 📋 Zoznam skratiek v prázdnom vstupe | `?` | `?` |
| 🗺️ Prepínanie režimu vykonávania | `Shift + Tab` | `Shift + Tab` |
| 📄 Kontrola artefaktu | `Ctrl + R` | `Ctrl + R` |
| 🔍 Podrobnosti krokov agenta | `Ctrl + O` | `Ctrl + O` |
| 👥 Prechod k čakajúcemu subagentovi | `Alt + J` | `Option + J` |
| ✅ Schválenie subagenta | `Ctrl + K` | `Ctrl + K` |
| ✏️ Úprava dopytu v externom editore | `Ctrl + G` | `Ctrl + G` |
| ↵ Nový riadok | `Shift + Enter` alebo `Ctrl + J` | `Shift + Enter` alebo `Ctrl + J` |
| 🛑 Prerušenie | `Esc` alebo `Ctrl + C` | `Esc` alebo `Ctrl + C` |
| 🚪 Ukončenie CLI pri prázdnom vstupe | `Ctrl + D` | `Ctrl + D` |

V CLI sa väčšina kombinácií s `Ctrl` používa aj na macOS, nie s `Cmd`. Jedna z možností pri termináli bez podpory `Shift + Enter` je napísať spätné lomítko na koniec riadka a stlačiť Enter. Skratka na ukončenie a skratky aktívnej odpovede majú v App a CLI rozdielny význam.

## 🔒 Bezpečnosť a Kontrola Výsledku

1. **Projekt.** Pracujte na testovacej kópii alebo oddelenej vetve. Neponechávajte celý domovský priečinok vo voľnom rozsahu agenta.
2. **Oprávnenia.** Povoľte iba čítanie, zápis alebo nástroj potrebný na konkrétne zadanie. Príkaz s lomkou práva automaticky nemení. Pri nejasnom alebo nečakanom prístupe pozastavte prácu.
3. **Dáta.** Nahrádzajte citlivé údaje testovacími alebo anonymizovanými vstupmi. Nezverejňujte heslá, tokeny, osobné údaje ani interné súbory.
4. **Plán a kritériá.** Pred spustením dlhých úloh uveďte vstupy, rozsah, požadovaný výstup a dôkaz. Doplňte aj hranice, pri ktorých má agent prestať.
5. **Čas a spotreba.** Pri `/goal`, `/schedule` a `/teamwork` sledujte prebiehajúce úlohy, kvóty a prípadnú požiadavku na schválenie. Ukončené alebo zbytočné sledovanie zastavte.
6. **Nezávislé overenie.** Pri kóde prečítajte rozdiely, spustite relevantné testy a skontrolujte chyby. Pri browser úlohe skontrolujte snímku alebo skutočný stav rozhrania.
7. **Trvalé zmeny.** Pri `/learn` skontrolujte návrh pravidla, jeho dosah a umiestnenie. Nepotvrdzujte globálne pravidlo, ak patrí len jednému projektu.
8. **Publikovanie.** Commit, push, nasadenie a odosielanie údajov sú dodatočné kroky. Schváľte ich samostatne až po kontrole.

Tieto odporúčania sú praktické pracovné hranice, nie tvrdenie, že ich každá inštalácia dokáže technicky vynútiť. Pozrite si aj aktuálne nastavenia a pravidlá organizácie.

## ✅ Kontrolný Zoznam

- [ ] Vybral som správny projekt, model a rozhranie.
- [ ] Príkaz sa skutočne nachádza v dostupnej ponuke.
- [ ] Dopyt vymedzuje cieľ, kontext, zdroje, očakávaný výstup a hranice.
- [ ] Rozumiem rozdielu medzi návrhom, vykonaním a overením.
- [ ] Pri dlhšej práci poznám stav, kvótu a možnosť zastavenia.
- [ ] Neudeľujem zbytočné oprávnenia.
- [ ] Výsledok som porovnal s pôvodným zadaním a dôkazmi.

## 📚 Oficiálne Zdroje

1. [Google Antigravity - Slash commands overview](https://antigravity.google/docs/slash-commands/)
2. [Goal command](https://antigravity.google/docs/commands/goal/)
3. [Compact command](https://antigravity.google/docs/commands/compact/)
4. [Schedule command](https://antigravity.google/docs/commands/schedule/)
5. [Automation command - rozdiel oproti plánovanej kontrole](https://antigravity.google/docs/commands/automation/)
6. [Browser command](https://antigravity.google/docs/commands/browser/)
7. [Plan](https://antigravity.google/docs/plan/)
8. [Grill me command](https://antigravity.google/docs/commands/grill-me/)
9. [Teamwork agent teams](https://antigravity.google/docs/teamwork/)
10. [Learn command](https://antigravity.google/docs/commands/learn/)
11. [Commands and keyboard shortcuts cheat sheet](https://antigravity.google/docs/cheatsheet/)

