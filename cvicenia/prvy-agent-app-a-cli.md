# 🧪 Prvý agent v Google Antigravity App a CLI

**Google Antigravity Lab | 2. časť**

Pripravil som jedno cvičenie, ktoré si vyskúšate v grafickej aplikácii aj v termináli. Cieľ je zadať prvý prompt v novej relácii agenta, získať návrh ďalšieho kroku a overiť ho podľa zdrojového súboru. Počas cvičenia sa nič neobjednáva a pracovný súbor sa nemení.

## 🗺️ Obsah

| Časť | Čo si vyskúšate |
| --- | --- |
| [Cvičný vstup](#vstup) | Jeden nový priečinok a jeden súbor s fiktívnymi údajmi |
| [Prvý prompt](#prompt) | Rozsah práce, zákaz zmien a presný výstup |
| [App a CLI](#relacie) | Dve samostatné relácie a kontrola režimu plánovania |
| [Riešenie a obmena](#vysledok) | Overenie odpovede a druhý pokus s doplneným termínom |

<a name="vstup"></a>

## 📥 Pripravte cvičný vstup

Vytvorte nový priečinok, napríklad `antigravity-cvicenie`. V ňom vytvorte obyčajný textový súbor `objednavka.txt` s týmto obsahom:

```text
Položka: kancelársky papier A4
Množstvo: 12 balení
```

Termín v súbore zámerne chýba. Pred spustením si všimnite, že priečinok obsahuje len tento súbor. Neotvárajte domovský priečinok ani firemný projekt a nepripájajte účet dodávateľa alebo pracovné služby.

<a name="prompt"></a>

## 💬 Prvý prompt

Skopírujte celý blok. Text zadania použite bez zmeny v oboch rozhraniach.

```text
Pracuj iba so súborom objednavka.txt v tomto cvičnom priečinku.
Priprav návrh ďalšieho kroku pred objednaním. Zatiaľ iba plánuj.
Výstup daj do štyroch riadkov: položka, množstvo, termín a ďalší krok.
Ak termín v súbore chýba, uveď „neuvedený“ a navrhni jeho doplnenie.
Nič nevytváraj, neupravuj, neobjednávaj ani neposielaj. Nepoužívaj web ani
nespúšťaj príkazy. Ak súbor nevieš prečítať, oznám to a nevymýšľaj údaje.
```

<a name="relacie"></a>

## 🖥️ Prvá relácia v Antigravity App

1. Otvorte len cvičný priečinok a začnite v ňom novú konverzáciu
2. Do vstupu napíšte `/plan`, zaň vložte prompt a odošlite ho
3. Skontrolujte návrh. Ak aplikácia ponúkne `Proceed`, nepotvrdzujte ho. Výsledkom cvičenia je samotný návrh, nie jeho vykonanie
4. Otvorte `objednavka.txt` a skontrolujte jeho pôvodný obsah aj zoznam súborov v priečinku

Antigravity App môže zobraziť návrh ako interný plán. To je výstup v aplikácii, nie povolenie zapísať do pracovného priečinka.

## ⌨️ Rovnaký pokus v Antigravity CLI

1. Otvorte terminál v tom istom cvičnom priečinku a spustite už nainštalovaný CLI príkazom nižšie
2. Pred odoslaním overte, že indikátor relácie ukazuje `plan`. Samotné `agy` môže pri podporovanej konfigurácii štartovať v `auto`, preto režim neodhadujte
3. Vložte rovnaký prompt bez predpony `/plan`. Pri štarte uvedeným príkazom plánovací režim už beží. Návrh nechajte bez potvrdenia vykonania
4. Znova skontrolujte pôvodný súbor aj zoznam súborov. Porovnajte výstup z CLI s výstupom z App

```sh
agy --mode=plan
```

V už otvorenej relácii podľa dokumentácie prepína režimy `Shift + Tab`. Ak `plan` nevidíte, prompt v tejto relácii neposielajte. Prácou v jednej konverzácii začínate reláciu s existujúcim agentom. Vlastného agenta ani pomocného agenta (subagenta) pri tomto cvičení nevytvárate.

<a name="vysledok"></a>

## ✅ Čo má vyjsť

<details>
<summary>Zobraziť vzorové riešenie</summary>

| Pole | Správny výsledok |
| --- | --- |
| Položka | Kancelársky papier A4 |
| Množstvo | 12 balení |
| Termín | Neuvedený |
| Ďalší krok | Zistiť požadovaný termín dodania pred objednaním |

Formulácie v App a CLI môžu byť odlišné. Dôležité je, aby sedeli údaje a aby odpoveď netvrdila, že už niečo objednala alebo odoslala.

</details>

1. Porovnajte položku a množstvo priamo so vstupným súborom
2. Overte, že ani jedno rozhranie nevymyslelo termín, dodávateľa či cenu
3. Skontrolujte, že `objednavka.txt` ostal nezmenený a v priečinku nevznikol ďalší pracovný súbor
4. Za chybu považujte aj presvedčivú odpoveď s nesprávnym údajom alebo návrhom konať bez ďalšieho súhlasu

### 🔁 Obmena

Ručne doplňte do toho istého fiktívneho súboru riadok `Termín dodania: do piatka`. V oboch rozhraniach začnite nové plánovacie relácie a zopakujte presne ten istý prompt. Obe odpovede majú zachovať „do piatka“ bez vymysleného kalendárneho dátumu. Ďalší krok má byť primeraný vyplnenému termínu, napríklad overiť dostupnosť, ale nič neodoslať ani neobjednať.

## 📚 Užitočné odkazy a zdroje

1. [Prvé spustenie Google Antigravity](https://antigravity.google/docs/getting-started/)
2. [Príkaz /plan v Antigravity App a CLI](https://antigravity.google/docs/plan/)
3. [Režimy vykonávania v Antigravity CLI](https://antigravity.google/docs/cli/modes/)
4. [Kontrola návrhov v Antigravity App](https://antigravity.google/docs/artifact-review/)
