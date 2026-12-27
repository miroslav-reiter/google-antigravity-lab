# Schéma testovacieho exportu predajov

Súbor `export-predajov.csv` je v UTF-8. Identifikátory a hodnoty sú testovacie, neobsahujú údaje skutočných osôb ani zákazníkov.

| Stĺpec | Význam |
| --- | --- |
| order_id | Jedinečný identifikátor objednávky |
| date | Dátum objednávky YYYY-MM-DD |
| region | Región predaja; prázdna hodnota je neznámy región |
| category | Kategória produktu alebo služby |
| quantity | Počet kusov |
| net_revenue_eur | Čistá hodnota objednávky v EUR; desatinná bodka, prázdna hodnota znamená neznámu sumu |
| status | completed alebo cancelled |

Do súhrnu tržieb patria iba completed, so známou čistou hodnotou. Zrušené objednávky reportujte samostatne. Prázdny región označte ako Neznámy, chýbajúcu sumu neodhadujte. Čiastkové súčty porovnajte s celkom oprávnených známych súm. Mesiac odvoďte z date. Zdroj nemeňte.
