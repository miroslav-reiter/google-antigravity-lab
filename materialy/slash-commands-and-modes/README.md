# Testovacie Materiály k Slash Commands

Všetky súbory používajte v pracovnej kópii repozitára. Cesty v dopytoch sú relatívne od jeho koreňa; vstupy nemeníte. CSV používajú UTF-8, čiarku a desatinnú bodku; hodnoty sú testovacie a bez osobných údajov.

| Materiál | Úloha |
| --- | --- |
| [export-predajov.csv](export-predajov.csv), [popis-stlpcov.md](popis-stlpcov.md) | /goal, /schedule, /teamwork a reporting; súhrn tržieb, schéma a kontrola |
| [filter-objednavok/](filter-objednavok/) | /goal, /compact, /schedule; lokálna aplikácia s reprodukovateľnou zámernou chybou |
| [zasoby.csv](zasoby.csv) | /compact; evidenčný návrh a kontext |
| [zakaznicke-dopyty.csv](zakaznicke-dopyty.csv), [navrh-systemu.md](navrh-systemu.md) | /plan, /grill-me a /teamwork; CRM, požiadavky a revízia |
| [uctovny-export-kontrola.csv](uctovny-export-kontrola.csv), [uctovny-export-schema.md](uctovny-export-schema.md) | /goal, /plan, /grill-me, /compact a /learn; úmyselné dátové nezrovnalosti |
| [katalog-skoleni.csv](katalog-skoleni.csv) | Workflow 1; návrh katalógu a implementácia po schválení |
| [reporting/](reporting/) | /plan a /teamwork; východiskový kód pre refaktoring |
| [web/](web/) | /browser; lokálny dashboard a dokumentácia s návodom na spustenie |

Reporty, testovacie protokoly, diffy, návrhy plánov, priečinok `vystup/` a snímky obrazovky sú výstupy cvičení. Nie sú dodané ako falošné hotové výsledky. Pred úlohami /schedule musí skutočne prebiehať export alebo test, pred /compact a /learn musí byť relevantná predchádzajúca práca v relácii. Zatiaľ nič nenasadzujte ani neposielajte na web.
