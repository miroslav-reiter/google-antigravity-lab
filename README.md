# 🚀 Google Antigravity Lab

Pripravil som tento lab pre každého, kto si chce Google Antigravity prvýkrát nainštalovať, nastaviť ho a vyskúšať na malom projekte. Porovnávam Antigravity App, terminálový klient Antigravity CLI a samostatné Antigravity IDE. Do cvičení som pridal vlastné fiktívne podklady, kopírovateľné zadanie a spôsob, ako skontrolovať výsledok.

## 📌 Čo je Google Antigravity, AI agent a Gemini?

### Čo je Google Antigravity?

**Google Antigravity je vývojová platforma založená na AI agentoch.** Google ju označuje ako *agentic development platform*. Slúži na vývoj softvéru: zadáte cieľ a agent môže podľa dostupných oprávnení analyzovať projekt, naplánovať prácu, upraviť súbory a overiť výsledok. Antigravity nie je samotný AI model ani názov jedného agenta. [Oficiálne predstavenie Google Antigravity](https://antigravity.google/blog/introducing-google-antigravity/)

### Čo je AI agent?

**AI agent je softvérový systém, ktorý využíva umelú inteligenciu na dosahovanie cieľov a plnenie úloh v mene používateľa.** Podľa Google Cloud dokáže uvažovať, plánovať, využívať pamäť a s určitou mierou samostatnosti rozhodovať o ďalšom postupe. V Antigravity si agent môže prečítať súbor, spustiť povolený nástroj, vyhodnotiť jeho výstup a podľa výsledku zvoliť ďalší krok. Rozsah jeho práce určujú dostupné nástroje a povolenia. [Definícia Google Cloud](https://cloud.google.com/discover/what-are-ai-agents) · [Ako fungujú agenti v Antigravity](https://antigravity.google/docs/learn/how-agents-work/)

#### Základné vlastnosti AI agenta

Podľa [Google Cloud](https://cloud.google.com/discover/what-are-ai-agents#key-features-of-an-ai-agent) sú jadrom práce agenta uvažovanie a konanie. Postupne sa k nim pridali aj ďalšie schopnosti:

1. **Uvažovanie (*reasoning*):** Agent využíva logiku a dostupné informácie na vyvodzovanie záverov a riešenie problémov. Môže analyzovať údaje, hľadať v nich vzory a robiť rozhodnutia na základe dôkazov a kontextu.
2. **Konanie (*acting*):** Agent vykonáva činnosti podľa rozhodnutia, plánu alebo externého podnetu, aby dosiahol cieľ. Pri robotovi môže ísť o fyzický úkon, pri softvérovom agentovi napríklad o odoslanie správy, aktualizáciu údajov alebo spustenie ďalšieho procesu. Koná v rámci dostupných oprávnení.
3. **Pozorovanie (*observing*):** Agent získava informácie o svojom okolí alebo aktuálnej situácii, aby porozumel kontextu a mohol sa rozhodnúť. Môže na to používať napríklad spracovanie obrazu, prirodzeného jazyka alebo údajov zo snímačov.
4. **Plánovanie (*planning*):** Agent rozdelí cieľ na potrebné kroky, porovná možnosti a vyberie postup, ktorý vedie k požadovanému výsledku. Pri plánovaní môže zohľadniť aj to, čo sa pravdepodobne stane ďalej a aké prekážky môžu vzniknúť.
5. **Spolupráca (*collaborating*):** Agent dokáže koordinovať prácu s ľuďmi alebo ďalšími agentmi, aby dosiahli spoločný cieľ. Vyžaduje to komunikáciu, zladenie krokov a zohľadnenie potrieb a pohľadov ostatných.
6. **Priebežné zdokonaľovanie (*self-refining*):** Pokročilý agent môže využiť skúsenosť alebo spätnú väzbu, prispôsobiť správanie a časom zlepšiť výkon. Podľa návrhu systému môže využívať strojové učenie, optimalizačné algoritmy alebo iné mechanizmy samostatných úprav. Nie každý agent túto schopnosť má. Úprava postupu počas jednej úlohy sama osebe neznamená, že sa model pretrénoval.

#### Čo je rámec ReAct?

**ReAct (*Reasoning and Acting*) je prístup, ktorý prepája uvažovanie a konanie jazykového modelu.** Model zvolí ďalší krok, vykoná akciu cez dostupný nástroj, pozoruje jej výsledok a podľa neho upraví ďalší postup. Tento cyklus môže opakovať, kým nedosiahne cieľ alebo nenarazí na obmedzenie. Príklad: pri kontrole zoznamu úloh agent spustí povolený test, z výsledku zistí, že filter zobrazuje aj nedokončené úlohy, a podľa toho rozhodne, čo skontroluje ďalej. ReAct nie je knižnica React na tvorbu používateľských rozhraní. [Pôvodná štúdia: ReAct](https://arxiv.org/abs/2210.03629)

### Čo je Gemini?

**Gemini je rodina modelov umelej inteligencie od Googlu.** Model spracúva vstupy, ako sú text alebo kód, a vytvára výstup. V Antigravity môže byť model Gemini jednou zo súčastí agenta, ktorá mu pomáha porozumieť zadaniu a zvoliť ďalší krok. Nástroje, prístup k projektu a povolenia patria do pracovného prostredia agenta, nie k samotnému modelu. Google používa názov Gemini aj pre samostatnú aplikáciu s AI asistentom; tá nie je totožná s Antigravity. [Oficiálny prehľad modelov](https://aistudio.google.com/docs/models) · [Aplikácia Gemini](https://gemini.google.com/updates)

**Príklad z tohto labu:** Pri zadaní „Naplánujte aplikáciu Moje úlohy, zatiaľ nevytvárajte súbory“ je Antigravity platforma, v ktorej zadanie spustíte. Agent rozloží prácu na kroky a navrhne testy. Gemini môže byť model, ktorý mu pomáha spracovať zadanie. V tejto fáze je požadovaným výstupom plán, nie hotová aplikácia.

### Rozhrania Google Antigravity

Tieto tri rozhrania sa líšia najmä tým, kde prácu zadávate a ako kontrolujete výsledok.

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

```
Môj prvý blok kódu (code snippet)
```


```sh
agy --version
agy
```

`agy --version` overuje, či terminál nájde nainštalovaný klient. `agy` otvorí interaktívne rozhranie v aktuálnom priečinku. Ak terminál príkaz nenájde, najprv otvorte nový terminál a skontrolujte umiestnenie nainštalovaného klienta podľa návodu pre svoj systém.

## 🧭 Používateľské rozhranie Google Antigravity

### Antigravity App

![Antigravity App: konverzácia, vstup na zadanie a panel Overview vpravo](https://antigravity.google/assets/image/docs/side-panel/overview-panel.png)

1. **Bočný panel vľavo:** Slúži na výber projektu a prepínanie medzi konverzáciami. Pred prvým zadaním skontrolujte, či je otvorený správny projekt a iba zamýšľaný cvičný priečinok
2. **Konverzácia uprostred:** Tu vidíte zadania, odpovede a priebeh práce. Do vstupného poľa napíšete úlohu, vyberiete model a skontrolujete režim oprávnení
3. **Overview:** Vpravo zobrazuje výstupy aktuálnej konverzácie. Cez `Files` otvoríte súbor a cez `Review` skontrolujete zmeny v repozitári Git. `Artifacts` obsahuje napríklad plán alebo prehľad vykonaných krokov
4. **Side panel:** Otvára súbor, artefakt alebo porovnanie zmien na samostatnej karte vedľa konverzácie. Pri rozložení `Knowledge Work` sa panel `Overview` môže zobraziť až po vytvorení prvého výstupu a neobsahuje položky `Review` ani `Terminal`

[Zdroj snímky a popisu App: Side panel and Overview panel](https://antigravity.google/docs/side-panel/)

### Pokyny pre hlasového asistenta

Skopírujte si jednu z verzií a odošlite ju v konverzácii Antigravity App. Hlasový režim zapnite v tej istej konverzácii.

**Číslovaný zoznam**

```text
1. Komunikuj so mnou výlučne v slovenčine.
2. Nepýtaj sa ma, ako sa mám ani čo je nové, ani v hlasovom hovore. Prejdi rovno k veci.
3. Hovor čo najmenej a odpovedaj len na vyzvanie.
4. Keď poviem „počkaj“, prestaň hovoriť aj robiť zmeny, kým ťa znova nevyzvem.
5. Pri oprave zmeň len to, čo som označil. Zvyšok nechaj tak.
6. Nepýtaj sa znova na niečo, čo som už zadal. Najprv si pozri podklady a dohodnutý vzor.
7. V návode používaj len názvy tlačidiel, ktoré si overila v mojom rozhraní.
8. „Hotovo“ povedz až po kontrole výsledku tam, kde ho uvidím aj ja. Ak niečo nevieš overiť, povedz presne čo.
```

**Súvislý text**

```text
Komunikuj so mnou výlučne v slovenčine. Nepýtaj sa ma, ako sa mám ani čo je nové, ani v hlasovom hovore. Prejdi rovno k veci. Hovor čo najmenej a odpovedaj len na vyzvanie. Keď poviem „počkaj“, prestaň hovoriť aj robiť zmeny, kým ťa znova nevyzvem. Pri oprave zmeň len to, čo som označil. Zvyšok nechaj tak. Nepýtaj sa znova na niečo, čo som už zadal. Najprv si pozri podklady a dohodnutý vzor. V návode používaj len názvy tlačidiel, ktoré si overila v mojom rozhraní. „Hotovo“ povedz až po kontrole výsledku tam, kde ho uvidím aj ja. Ak niečo nevieš overiť, povedz presne čo.
```

[Stiahnuť GEMINI.md](https://raw.githubusercontent.com/miroslav-reiter/google-antigravity-lab/main/sablony/GEMINI.md) · [Zobraziť súbor na GitHube](sablony/GEMINI.md)

**Trvalé pokyny vo Windowse:** Vybranú verziu uložte do súboru `GEMINI.md` v priečinku `%USERPROFILE%\.gemini`. Ak súbor už existuje, pridajte pokyny na koniec a pôvodný obsah ponechajte. Potom otvorte novú konverzáciu. Pravidlá tak platia pre lokálne projekty aj pri písaní.

![Súbor GEMINI.md uložený priamo v priečinku .gemini vo Windowse](obrazky/gemini-md-windows.png)

[Hlasový režim](https://antigravity.google/docs/voice-mode/) a [trvalé pravidlá](https://antigravity.google/docs/rules/) v dokumentácii Google.

### Vzorový dopyt: Moje úlohy (To-Do List)

```text
Naplánuj vytvorenie jednoduchej webovej aplikácie
s názvom Moje úlohy (To-Do List).

Požiadavky:
- HTML, CSS a JavaScript
- Pridávanie a odstraňovanie úloh
- Označenie dokončených úloh
- Filtrovanie úloh
- Ukladanie údajov do localStorage
- Moderný responzívny dizajn
- Používateľské rozhranie v slovenčine

Navrhni štruktúru projektu, potrebné súbory,
postup implementácie a spôsob testovania.

Zatiaľ nevytváraj žiadne súbory.
Odpovedaj v slovenčine.
```

### Antigravity CLI

![Antigravity CLI: odpoveď agenta hore, vstup dole a stavový riadok s údajom o kvóte](https://antigravity.google/assets/image/docs/cli/usage-indicators-statusline.png)

1. **Aktuálny priečinok:** Interaktívne rozhranie `agy` sa otvorí v priečinku, z ktorého ste ho spustili. Pred zadaním si overte, že agent nemá prístup k širšiemu projektu, než potrebuje
2. **Výstup a priebeh:** Nad vstupom vidíte odpoveď aj kroky agenta. Pred schválením akcie skontrolujte presný príkaz alebo cestu k súboru
3. **Vstupné pole:** Sem píšete zadania aj príkazy rozhrania, napríklad `/diff` na zobrazenie zmien alebo `/usage` na prehľad využitia
4. **Stavový riadok:** Pod vstupom vidíte informácie o relácii, napríklad režim a model. Snímka ukazuje aj voliteľné údaje o využití kontextu a kvóty

[Zdroj snímky: nastavenia Antigravity CLI](https://antigravity.google/docs/settings/?app=cli)

### Samostatné Antigravity IDE

![Antigravity IDE: pracovná plocha editora a panel agenta napravo](https://antigravity.google/assets/image/docs/editor-open-agent-manager.png)

1. **Navigácia vľavo:** Po otvorení priečinka si v strome súborov vyberiete, s čím chcete pracovať
2. **Editor uprostred:** Otvoríte zdrojový súbor, označíte relevantné riadky a porovnáte navrhovanú zmenu s pôvodnou verziou
3. **Agent side panel vpravo:** Zadávate úlohy a sledujete odpovede agenta bez prepínania do inej aplikácie. Panel možno zobraziť alebo skryť cez `Toggle Agent` v hornej lište

[Zdroj snímky a popisu IDE: prvé spustenie](https://antigravity.google/docs/getting-started/?tab=ide)

## ⌨️ Klávesové skratky

### Antigravity App

| Funkcia | Microsoft Windows a Linux | macOS |
| --- | --- | --- |
| Vyhľadanie konverzácie | `Ctrl + K` | `Cmd + K` |
| Vyhľadanie súboru v projekte | `Ctrl + P` | `Cmd + P` |
| Otvorenie palety príkazov | `Ctrl + Shift + P` | `Cmd + Shift + P` |
| Vyhľadanie textu v konverzácii alebo otvorenom súbore | `Ctrl + F` | `Cmd + F` |
| Presun kurzora do vstupného poľa | `Ctrl + L` | `Cmd + L` |
| Nová konverzácia | `Ctrl + N` | `Cmd + N` |
| Predchádzajúca alebo nasledujúca konverzácia | `Alt + ↑` / `Alt + ↓` | `Option + ↑` / `Option + ↓` |
| Zobrazenie alebo skrytie panela Overview | `Ctrl + Alt + O` | `Cmd + Option + O` |
| Zobrazenie alebo skrytie bočného panela | `Ctrl + Shift + B` | `Cmd + Shift + B` |

### Antigravity CLI

| Funkcia v interaktívnom termináli | Skratka |
| --- | --- |
| Odoslanie zadania | `Enter` |
| Prepnutie režimu vykonávania zo vstupného poľa | `Shift + Tab` |
| Otvorenie kontroly artefaktov, napríklad plánu | `Ctrl + R` |
| Zobrazenie detailov zmien súborov alebo vykonania nástroja | `Tab` |
| Prerušenie aktuálneho generovania | `Ctrl + C` |
| Rozbalenie alebo zbalenie detailu aktívneho nástroja | `Ctrl + O` |
| Zatvorenie porovnania zmien alebo prekryvného okna | `Esc` |
| Ukončenie relácie CLI | `Ctrl + D` |

### Samostatné Antigravity IDE

| Funkcia | Microsoft Windows a Linux | macOS |
| --- | --- | --- |
| Presun do panela agenta | `Ctrl + L` | `Cmd + L` |
| Nová konverzácia s agentom | `Ctrl + Shift + L` | `Cmd + Shift + L` |

**Praktický rozdiel:** V App skratka `Ctrl + L` alebo `Cmd + L` presunie kurzor do poľa na správu. V samostatnom IDE presunie kurzor do panela agenta a pri použití z editora môže do zadania pridať označené riadky alebo aktuálny riadok. Rozšírenia pre iné editory tu nie sú zahrnuté.

1. [Oficiálny prehľad skratiek pre App, CLI a IDE](https://antigravity.google/docs/getting-started/#shortcuts-and-commands)
2. [Skratky pre Overview a Side panel](https://antigravity.google/docs/side-panel/#keyboard-shortcuts)

**[Slash Commands a režimy agentov](Slash_Commands_and_Modes.md):** Podrobný prehľad ôsmich príkazov, praktické dopyty, kombinované pracovné postupy, klávesové skratky a bezpečnosť.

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

[Prvý agent v Antigravity App a CLI (2. časť)](cvicenia/prvy-agent-app-a-cli.md): Spustite prvú plánovaciu reláciu v oboch rozhraniach, použite rovnaký prompt a porovnajte výsledky bez zmien v súbore.

## 💳 Účty, tarify a kvóty

| Možnosť | Kedy ju zvážiť |
| --- | --- |
| **Osobný účet bez plateného plánu** | Na prvé spustenie a malé cvičenia; najprv zistite, či vám základná kvóta stačí |
| **Google AI Pro** | Pri pravidelnej práci, ak narážate na základné limity |
| **Google AI Ultra** | Pri intenzívnej práci, ak viete pomenovať limit alebo funkciu, ktorú potrebujete |
| **Firemný účet a Google Cloud** | Keď prístup, licencie alebo fakturáciu musí nastaviť správca; osobný plán Pro alebo Ultra nie je sám osebe riešením pre Workspace |

![Profil Google s označením Pro](obrazky/google-ai-pro-profil.png)

![Ponuka taríf Google AI Pro s kapacitou 5 TB a 10 TB zobrazená na konkrétnom účte](obrazky/google-ai-pro-tarify.png)

*Ceny a kapacity na snímke sú príkladom ponuky zobrazenej na konkrétnom účte. Vaša ponuka sa môže líšiť.*

Kapacita úložiska Google One nie je kvóta agenta. Modely, limity, dokupované kredity aj ponuky sa menia, preto porovnajte [plány pre Antigravity](https://antigravity.google/docs/plans/) s cenou v [ponuke Google One](https://one.google.com/about/google-ai-plans/?hl=sk) pre svoj účet. Pred dokúpením kreditov si overte, čo presne sa účtuje.

## 🔒 Bezpečnosť a prenositeľnosť

### Pripravte projekt a dáta

1. **Začnite v samostatnom priečinku.** Skopírujte doň len súbory potrebné na úlohu. Neotvárajte domovský priečinok, celý disk ani produkčný repozitár, ak stačí malá pracovná kópia
2. **Použite fiktívne alebo anonymizované vstupy.** Pred vložením odstráňte osobné údaje, heslá, tokeny, súbory `.env` a interné adresy. Pri snímkach obrazovky skontrolujte aj otvorené karty, názvy projektov a údaje prihláseného účtu
3. **Určte účet a miesto spracovania.** Práca s lokálnym priečinkom sama osebe neznamená, že sa zadanie spracúva výlučne na počítači. Pri firemných dátach použite schválený účet a overte pravidlá organizácie skôr, než pripojíte externú službu alebo spustíte cloudovú reláciu
4. **Majte bod návratu.** Pri úprave súborov pracujte v kópii alebo na samostatnej vetve. Pred prvou zmenou skontrolujte stav projektu, aby sa dalo rozlíšiť, čo už bolo zmenené a čo pridal agent

### Nastavte povolenia a skontrolujte zmeny

| Situácia | Čo agent potrebuje | Čo skontrolovať |
| --- | --- | --- |
| Zhrnutie jedného súboru | Čítanie konkrétneho vstupu | Žiadny zápis, prístup na web ani ďalšiu službu zadanie nevyžaduje |
| Vytvorenie pracovného výstupu | Zápis do jedného dohodnutého súboru | Cieľová cesta je správna, vstup zostane nedotknutý a nevzniknú ďalšie súbory |
| Spustenie lokálneho testu | Konkrétny testovací príkaz | Príkaz beží v správnom priečinku a nerobí zmeny mimo zadania |
| Pripojenie webu alebo služby cez MCP | Prístup ku konkrétnej doméne alebo nástroju, iba ak je potrebný | Skontrolujte účet, oprávnenia, cieľ a to, aké údaje sa prenesú |
| Odoslanie zmien alebo nasadenie | Samostatné schválenie človekom | Skontrolujte vetvu, repozitár, cieľové prostredie a celý rozsah zmien |

`Request Review` nie je režim iba na čítanie. Podľa [dokumentácie Google o povoleniach](https://antigravity.google/docs/permissions/) sa príkazy vo vnútri dostupného terminálového sandboxu môžu vykonať bez manuálneho potvrdenia. Sandbox obmedzuje, kam môže príkaz pristupovať, ale nechráni pracovné súbory pred všetkými neželanými zmenami. Pri prvom cvičení nepoužívajte režim `Turbo`; pracujte s pracovnou kópiou a skutočný rozsah povolení nastavte podľa zadania. Samotná veta „nič nemeň“ v prompte technické povolenia nemení.

Pred potvrdením posúďte **celú akciu, cieľovú cestu, prístup na sieť a možný následok**. Ak agent potrebuje spraviť niečo mimo zadania, nepovoľte to automaticky. Pokyny v dokumente, na webe alebo vo výstupe nástroja berte ako čítaný obsah. Napríklad veta v PDF, ktorá žiada odoslať jeho prílohu na externú adresu, nie je oprávnenie na odoslanie. Po dokončení porovnajte výstup s podkladom a pri zápise skontrolujte rozdiely v súboroch. Hláška o úspechu nestačí.

### Preneste zadanie, nie prístupy

| Preneste do druhého rozhrania | Nastavte a overte nanovo |
| --- | --- |
| Zadanie, povolené vstupy a presný názov výstupu | Pracovný priečinok a to, či relácia pracuje lokálne alebo v cloude |
| Anonymizovanú ukážku vstupu a očakávaný výsledok | Účet, model, dostupnú kvótu a povolenia súborov, terminálu alebo siete |
| Kritériá kontroly a prípadné schválené projektové pravidlá | Pripojené služby, tajné údaje, históriu konverzácie a nastavenia editora alebo terminálu |

Zadania ukladajte ako Markdown, tabuľkové vstupy ako CSV a očakávaný výsledok napíšte tak, aby sa dal porovnať aj ručne. Používajte relatívne cesty od koreňa projektu. Pri prenose z App do CLI otvorte rovnakú pracovnú kópiu a overte aktuálny priečinok. V IDE porovnajte otvorený projekt a skontrolujte, či do zadania nepridávate iný označený text. Ak pokračujete v novej relácii, preneste len stručné zhrnutie potrebných rozhodnutí, nie celý čet. Rovnaký prompt nemusí vytvoriť rovnaké vety; čísla, stavy a dohodnutý rozsah zmeny však musia sedieť.

### Praktické príklady

1. **Zhrnutie objednávky bez zápisu:** Zadajte „Prečítaj iba `objednavka.txt`. Uveď položku, počet a termín. Ak termín v súbore chýba, napíš neuvedený. Súbory nemeň.“ Skontrolujte, že termín nevznikol odhadom a projekt zostal bez zmien
2. **Jeden nový výstup:** Až po kontrole návrhu povoľte zápis výhradne do `vystup/zhrnutie.md`. Porovnajte stav projektu pred úlohou a po nej. Ak sa zmenil aj vstup alebo pribudol ďalší súbor, zmenu neschvaľujte, kým ju nepreveríte
3. **Rovnaká kontrola v App, CLI aj IDE:** Pošlite rovnaké anonymizované zadanie a porovnajte položku, počet a stav termínu. Ak sa líšia, najprv skontrolujte poradie a verziu vstupov, vybraný priečinok a kontext pridaný editorom
4. **Nečakaná požiadavka na prístup:** Ak pri analýze lokálneho súboru agent navrhne pripojiť e-mail alebo sprístupniť ďalší priečinok, prístup neudeľujte. Najprv dokončite úlohu nad pôvodným vstupom alebo požiadajte o vysvetlenie, prečo bez nového zdroja, ktorý nebol súčasťou zadania, nevie pokračovať

1. [Povolenia Google Antigravity](https://antigravity.google/docs/permissions/)
2. [Terminálový sandbox](https://antigravity.google/docs/permissions/#terminal-commands-and-the-sandbox)
3. [Prvé spustenie a kontext projektu v App, CLI a IDE](https://antigravity.google/docs/getting-started/)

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
10. [Režim plánovania a kontrola plánu](https://antigravity.google/docs/plan/)
11. [Režimy Antigravity CLI](https://antigravity.google/docs/cli/modes/)
12. [Povolenia Google Antigravity](https://antigravity.google/docs/permissions/)
13. [Odkazovanie na súbory a kontext pomocou @](https://antigravity.google/docs/at-mentions/)
14. [Overovanie výsledkov a ochranné opatrenia](https://antigravity.google/docs/learn/verification-and-guardrails/)
15. [Vlastní pomocní agenti (subagents)](https://antigravity.google/docs/subagents/)
16. [Príkazy pre agentov v Antigravity CLI](https://antigravity.google/docs/cli/commands/agents/)
17. [Globálne pravidlá Antigravity](https://antigravity.google/docs/rules/#global-rules)
18. [Rozsah načítavania prispôsobení](https://antigravity.google/docs/customization-discovery/#discovery-scopes)
19. [Ako fungujú agenti](https://antigravity.google/docs/learn/how-agents-work/)
