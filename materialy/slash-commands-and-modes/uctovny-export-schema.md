# Pravidlá kvality účtovného exportu

Testovací súbor `uctovny-export-kontrola.csv` má presne sedem stĺpcov a je oddelený čiarkou. Obsahuje zámerne poškodené obchodné hodnoty, nie rozbitú syntaktickú štruktúru CSV.

- document_id: neprázdny jedinečný identifikátor.
- booking_date: platný kalendárny dátum, v tomto cvičení obdobie november 2026.
- account_code a cost_center: neprázdne hodnoty; nákladové strediská sú Marketing, Administrativa, IT, Skolenia.
- document_type: invoice, revenue alebo credit_note.
- amount_eur: známu sumu spracujte ako desatinné číslo; záporná je povolená iba pri credit_note. Neznámu alebo neplatnú sumu neopravujte domnienkou.
- currency: EUR. USD zámerne označuje nezrovnalosť; prevod bez kurzu nevykonávajte.

Report má oddeliť chyby schémy a chybné hodnoty, uviesť čísla riadkov, dôvody a pravidlá agregácie. Zdroj zachovajte. Nejde o účtovné poradenstvo ani produkčné účtovníctvo.
