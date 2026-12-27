# Testovací návrh interného systému na správu požiadaviek

## Účel
Evidovať interné servisné požiadavky bez osobných a zákazníckych údajov.

## Dátový model
Požiadavka obsahuje ID, čas prijatia, kategóriu, prioritu, stav, zodpovednú rolu a interný opis. Príklady vstupov sú v `zakaznicke-dopyty.csv`; v servisnom systéme možno obchodnú hodnotu vynechať.

## Tok
```mermaid
flowchart TD
 A[Nová] --> B[Pridelená]
 B --> C[V riešení]
 C --> D{Výsledok}
 D -->|Hotovo| E[Uzavretá]
 D -->|Čaká na podklady| F[Čaká]
 F --> C
```

## Používateľské rozhranie
Zoznam, detail, filter stavu a priority, zmena stavu a export reportu.

## Prevádzka
Prvá verzia je lokálny nástroj. Záloha, aktualizácia, kontrola integrity a správa prístupov ešte nie sú rozhodnuté.

## Ochrana údajov
Roly: zadávateľ, spracovateľ a správca; presné oprávnenia, audit a doba uchovávania zatiaľ nie sú rozhodnuté.

## Otvorené otázky
Kto môže uzavretú požiadavku znovu otvoriť? Kto vidí export? Ako sa vyhodnotí čakajúci stav? Ako sa overí prístup jednotlivých rolí?
