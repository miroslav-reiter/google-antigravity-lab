# Pravidlá a inštrukcie pre Google Antigravity

Návod pre Antigravity App, CLI a IDE. Ukazuje, kedy stačí napísať pokyn do četu a kedy ho uložiť ako pravidlo. Obsahuje aj dve verzie slovenských pokynov pre hlasového asistenta na priame skopírovanie.

## Čo sú globálne pravidlá?

Pravidlá sú trvalé pokyny, ktoré Antigravity vyhľadá v súboroch a pridá do kontextu agenta. Globálne pravidlá platia naprieč projektmi na danom počítači. Hodí sa do nich napríklad jazyk odpovedí alebo požiadavka pred zásahom vysvetliť jeho rozsah. Projektové pravidlá platia pre príslušný projekt, napríklad keď projekt vyžaduje konkrétnu knižnicu. Antigravity nájdené pravidlá kombinuje, preto do globálneho a projektového súboru nevkladajte protichodné pokyny.

| Potrebujem | Kam to napísať |
| --- | --- |
| Pokyn len pre jeden rozhovor | Do četu v príslušnej konverzácii |
| Rovnaké pokyny vo všetkých lokálnych projektoch | Do `~/.gemini/GEMINI.md` alebo `~/.gemini/AGENTS.md` |
| Pravidlá len pre jeden projekt | Do `AGENTS.md` alebo `GEMINI.md` v projekte |
| Samostatné pravidlo s podmienkou aktivácie | Do globálneho `~/.gemini/config/rules/` alebo projektového `.agents/rules/` |

Tento dokument **Pravidlá a inštrukcie.md je návod**, nie konfiguračný súbor. Ak chcete trvalé pokyny, skopírujte jednu verziu do súboru s rozpoznávaným názvom.

## ⚙️ Ako nastaviť globálne pravidlá vo Windowse

1. V Prieskumníkovi zadajte do adresného riadka `%USERPROFILE%\.gemini`.
2. Otvorte alebo vytvorte súbor `GEMINI.md`. Ak už existuje, zachovajte pôvodný obsah a nové pravidlá pridajte na koniec. Skontrolujte, že názov nekončí na `.md.txt`.
3. Vložte len jednu verziu pokynov nižšie a uložte súbor. Pre tento typ súboru netreba hlavičku YAML.
4. Otvorte novú konverzáciu. Bez opakovania pokynov položte kontrolnú otázku, napríklad: „Vysvetli mi na dvoch vetách, čo je Git.“ Overte, či odpoveď prišla stručne a po slovensky. Ak chcete skontrolovať globálny rozsah, zopakujte skúšku v inom projekte.

![Súbor GEMINI.md uložený priamo v priečinku .gemini v Prieskumníkovi Windows](obrazky/gemini-md-windows.png)

Na macOS a Linuxe je zodpovedajúca cesta `~/.gemini/GEMINI.md`. Google pre App a CLI dokumentuje aj samostatné súbory `AGENTS.md` a `GEMINI.md` pod `~/.gemini/config/`; na tento postup stačí cesta priamo v `.gemini`.

## 🎙️ Pokyny pre hlasového asistenta

Ak ich chcete použiť len raz, skopírujte si jednu verziu a odošlite ju v konverzácii Antigravity App. Hlasový režim zapnite v tej istej konverzácii. Ak ich chcete používať naprieč projektmi, vložte jednu verziu do globálneho `GEMINI.md` podľa postupu vyššie.

### Číslovaný zoznam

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

### Súvislý text

```text
Komunikuj so mnou výlučne v slovenčine. Nepýtaj sa ma, ako sa mám ani čo je nové, ani v hlasovom hovore. Prejdi rovno k veci. Hovor čo najmenej a odpovedaj len na vyzvanie. Keď poviem „počkaj“, prestaň hovoriť aj robiť zmeny, kým ťa znova nevyzvem. Pri oprave zmeň len to, čo som označil. Zvyšok nechaj tak. Nepýtaj sa znova na niečo, čo som už zadal. Najprv si pozri podklady a dohodnutý vzor. V návode používaj len názvy tlačidiel, ktoré si overila v mojom rozhraní. „Hotovo“ povedz až po kontrole výsledku tam, kde ho uvidím aj ja. Ak niečo nevieš overiť, povedz presne čo.
```

[Stiahnuť GEMINI.md](https://raw.githubusercontent.com/miroslav-reiter/google-antigravity-lab/main/sablony/GEMINI.md) · [Zobraziť súbor na GitHube](sablony/GEMINI.md)

## 🧩 Príklady podľa dokumentácie Googlu

Google uvádza ako príklad pravidla požiadavku používať knižnicu `zod` pri validácii. To je trvalá zásada. Návod, ako postupne vykonať databázovú migráciu, už patrí skôr do skillu. Nasledujúce príklady sú spracované po slovensky podľa dokumentácie.

### Samostatné pravidlo pre migrácie databázy

Súbor `.agents/rules/databazove-migracie.md` sa použije, keď agent podľa opisu vyhodnotí, že úloha súvisí s migráciou.

```markdown
---
trigger: model_decision
description: "Použi pri návrhu alebo kontrole databázových migrácií a zmien SQL schémy."
---

# Bezpečná zmena názvu stĺpca

Premenovanie rozdeľ na viac nasadení. Najprv pridaj nový stĺpec, potom prenes údaje a prepni aplikáciu. Pôvodný stĺpec odstráň až po overení.
```

### Pravidlo pre konkrétny typ súboru

Súbor `.agents/rules/protobuf.md` je príklad pravidla, ktoré sa aktivuje pri práci so súborom zodpovedajúcim uvedeným vzorom.

```markdown
---
trigger: glob
globs: "*.proto, **/*.pb.go"
description: "Dodržuj kompatibilitu schém Protocol Buffers."
---

# Kompatibilita Protocol Buffers

Nepoužívaj znova číslo zrušeného poľa. Číslo aj názov pôvodného poľa označ ako rezervované.
```

### Kedy sa samostatné pravidlo aktivuje?

| Hodnota `trigger` | Kedy funguje |
| --- | --- |
| `always_on` | Vždy, keď je pravidlo v rozsahu konverzácie |
| `model_decision` | Podľa opisu úlohy. Pole `description` je povinné |
| `glob` | Pri práci so súborom zodpovedajúcim vzoru v `globs` |
| `manual` | Pri výslovnom pridaní pravidla pomocou `@` v rozhraní, ktoré to podporuje. CLI tento spôsob nepodporuje |

Súbory v priečinkoch s modulárnymi pravidlami musia mať platnú hlavičku YAML. Pre prvé nastavenie hlasového asistenta je jednoduchšie použiť samotný `GEMINI.md`.

## Čo pravidlá nedokážu

- Pokyn „nič nemeň“ nemení technické oprávnenia. Ak nechcete zápis do súborov alebo spúšťanie príkazov, nastavte zodpovedajúce povolenia a skontrolujte navrhnuté akcie.
- Do pravidiel nevkladajte heslá, prístupové kľúče ani osobné údaje. Projektové súbory sa môžu dostať do verejného repozitára.
- Pravidlá na jednom počítači automaticky neprenesú nastavenie na druhý. Ak nefungujú, overte začiatok novej konverzácie, presnú cestu a názov súboru. Pri samostatnom pravidle skontrolujte aj YAML hlavičku.

## Oficiálne zdroje

1. [Globálne pravidlá](https://antigravity.google/docs/rules/#global-rules)
2. [Režimy aktivácie pravidiel a príklady](https://antigravity.google/docs/rules/#activation-modes)
3. [Rozsah načítavania prispôsobení](https://antigravity.google/docs/customization-discovery/#discovery-scopes)
4. [Hlasový režim Antigravity](https://antigravity.google/docs/voice-mode/)
5. [Povolenia Antigravity](https://antigravity.google/docs/permissions/)
