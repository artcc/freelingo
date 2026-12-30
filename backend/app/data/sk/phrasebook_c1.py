"""Standard Slovak C1 phrases for real-life interaction."""

from app.data._types import PhrasebookCategory, PhrasebookEntry

C1_CATEGORIES: list[PhrasebookCategory] = [
    PhrasebookCategory(
        "sk-checking-sources-c1",
        "C1",
        "Overovanie správ o uzávere cesty",
        "🔎",
        [
            PhrasebookEntry(
                "Videl si tú závoru na vlastné oči alebo to máš z počutia?",
                "Kamarát tvrdí, že cez priesmyk sa už autom nedostanete.",
                "informal",
                "c1-unit-1",
            ),
            PhrasebookEntry(
                "Nevieš, z ktorého dňa je tá fotka? Vlani tam tiež opravovali cestu.",
                "V skupine koluje záber rozkopanej vozovky bez dátumu.",
                "informal",
                "c1-unit-1",
            ),
            PhrasebookEntry(
                "Mohli by ste uviesť, z čoho vychádza váš odhad dĺžky uzávery?",
                "Na verejnom stretnutí sa pýtaš zástupcu správcu ciest na podklady.",
                "formal",
                "c1-unit-1",
            ),
            PhrasebookEntry(
                "Podľa dispečera už autobusy jazdia. O nákladných autách sa nezmienil.",
                "Po telefonáte odovzdávaš kolegom len tú časť správy, ktorú máš overenú.",
                "neutral",
                "c1-unit-1",
            ),
            PhrasebookEntry(
                "Súdiac podľa kolóny sa tam zrejme ešte stále jazdí na striedačku.",
                "Z okna vidíš dlhý rad áut, no na samotnú križovatku nevidíš.",
                "neutral",
                "c1-unit-1",
            ),
        ],
    ),
    PhrasebookCategory(
        "sk-public-correspondence-c1",
        "C1",
        "Vybavovanie spoločnej žiadosti na mestskom úrade",
        "✉️",
        [
            PhrasebookEntry(
                "Obraciam sa na Vás v mene obyvateľov domu na Lipovej ulici.",
                "V úvode listu starostke uvádzaš, koho zastupuješ.",
                "formal",
                "c1-unit-2",
            ),
            PhrasebookEntry(
                "Boli by ste taká láskavá a uviedli, ktoré prílohy ešte chýbajú?",
                "Pracovníčka podateľne ti práve oznámila, že žiadosť je neúplná.",
                "formal",
                "c1-unit-2",
            ),
            PhrasebookEntry(
                "Prosím o potvrdenie, že ste naše podanie postúpili príslušnému odboru.",
                "Písomne zisťuješ, kam úrad poslal podklady po zmene príslušnosti.",
                "formal",
                "c1-unit-2",
            ),
            PhrasebookEntry(
                "Odkedy nám plynie lehota, odo dňa odoslania alebo od prevzatia listu?",
                "Telefonicky si overuješ, ako treba počítať dni na odpoveď.",
                "neutral",
                "c1-unit-2",
            ),
            PhrasebookEntry(
                "Stačí, keď mi dáš splnomocnenie, na úrad už so mnou chodiť nemusíš.",
                "Susedovi, s ktorým si tykáš, vysvetľuješ pokyn z úradu.",
                "informal",
                "c1-unit-2",
            ),
        ],
    ),
    PhrasebookCategory(
        "sk-negotiating-terms-c1",
        "C1",
        "Rokovanie o prenájme dielne",
        "🤝",
        [
            PhrasebookEntry(
                "Pri cene už veľmi nemáme kam ustúpiť. Čo keby sme upravili dĺžku nájmu?",
                "Po ďalšej žiadosti o zľavu otváraš inú možnosť dohody.",
                "neutral",
                "c1-unit-3",
            ),
            PhrasebookEntry(
                "Pristúpili by sme na ročný nájom, keby ste nám odpustili prvú splátku.",
                "Ako záujemca o dielňu ponúkaš dlhší záväzok výmenou za úľavu.",
                "formal",
                "c1-unit-3",
            ),
            PhrasebookEntry(
                "Ak zložíme zábezpeku dnes, máme už dielňu istú?",
                "Majiteľ spomenul podmienku rezervácie a chceš vedieť, či sama postačí.",
                "neutral",
                "c1-unit-3",
            ),
            PhrasebookEntry(
                "Drobné opravy vezmeme na seba s výnimkou zásahov do elektroinštalácie.",
                "Pred podpisom spresňuješ, ktoré práce nájomcovia nezabezpečia.",
                "formal",
                "c1-unit-3",
            ),
            PhrasebookEntry(
                "Dajme si to na papier, nech potom každý vie, na čom je.",
                "S kamarátom ste sa ústne dohodli, ako si rozdelíte náklady na dielňu.",
                "informal",
                "c1-unit-3",
            ),
        ],
    ),
    PhrasebookCategory(
        "sk-repairing-tone-c1",
        "C1",
        "Keď poznámka vyznie inak, ako sme chceli",
        "💬",
        [
            PhrasebookEntry(
                "Veď ja sa na teba nehnevám, len ma zaskočilo, že si odišla bez slova.",
                "Kamarátka si tvoje mlčanie vysvetlila ako hnev.",
                "informal",
                "c1-unit-4",
            ),
            PhrasebookEntry(
                "To malo byť na odľahčenie, ale vidím, že ten vtip nevyšiel. Prepáč.",
                "Po nevydarenom žarte vidíš, že sa kamaráta poznámka dotkla.",
                "informal",
                "c1-unit-4",
            ),
            PhrasebookEntry(
                "Prepáčte, skočila som vám do reči. Čo ste chceli dodať?",
                "Na porade vraciaš slovo kolegovi, ktorého si prerušila.",
                "formal",
                "c1-unit-4",
            ),
            PhrasebookEntry(
                "Výhrady mám k termínu, nie k tomu, ako ste prácu odviedli.",
                "Po kritike časového plánu chceš rozptýliť obavy tímu o hodnotenie práce.",
                "neutral",
                "c1-unit-4",
            ),
            PhrasebookEntry(
                "Čo keby sme si to prešli ešte raz, tentoraz od konca?",
                "V rozhovore sa opakovane míňate a hľadáš spôsob, ako odhaliť príčinu.",
                "neutral",
                "c1-unit-4",
            ),
        ],
    ),
    PhrasebookCategory(
        "sk-clarifying-scope-c1",
        "C1",
        "Spresňovanie podmienok účasti na podujatí",
        "📋",
        [
            PhrasebookEntry(
                "Rozumiem tomu správne, že sprievod sa do celkového počtu už započítava?",
                "Pred prihlásením skupiny si overuješ kapacitu sály.",
                "neutral",
                "c1-unit-5",
            ),
            PhrasebookEntry(
                "Týka sa oslobodenie od poplatku aj tých, čo prídu len na druhý deň?",
                "Pravidlá uvádzajú oslobodenie dobrovoľníkov od poplatku bez údaja o dĺžke účasti.",
                "neutral",
                "c1-unit-5",
            ),
            PhrasebookEntry(
                "Preukaz nemusíš mať vytlačený, pokojne ho ukáž v mobile.",
                "Kamarát zvažuje, či sa pred vstupom ešte musí vrátiť po papierový doklad.",
                "informal",
                "c1-unit-5",
            ),
            PhrasebookEntry(
                "Upozorňujeme, že súhlas s fotografovaním sa nevzťahuje na zverejnenie záberov.",
                "V pokynoch pre fotografov rozlišuješ dve rôzne povolenia.",
                "formal",
                "c1-unit-5",
            ),
            PhrasebookEntry(
                "Nie všetci sa ozvali, takže ešte nevieme, koľko miest môžeme uvoľniť.",
                "Po výzve na potvrdenie účasti vysvetľuješ, prečo zoznam zostáva otvorený.",
                "neutral",
                "c1-unit-5",
            ),
        ],
    ),
    PhrasebookCategory(
        "sk-story-turns-c1",
        "C1",
        "Nečakané stretnutie na ceste domov",
        "🚆",
        [
            PhrasebookEntry(
                "Aby si vedel, prečo ma to tak vzalo, musím sa vrátiť o pár rokov späť.",
                "Pred opisom stretnutia chceš priateľovi priblížiť rodinnú príhodu.",
                "informal",
                "c1-unit-6",
            ),
            PhrasebookEntry(
                "Vtedy mi ani na um nezišlo, že sa ešte niekedy stretneme.",
                "Zo spomienky na dávnu rozlúčku prechádzaš k nečakanému pokračovaniu.",
                "neutral",
                "c1-unit-6",
            ),
            PhrasebookEntry(
                "Ale aby som sa vrátila k tej ceste, vlak práve vchádzal do Žiliny.",
                "Po dlhšej odbočke pripomínaš miesto, kde sa rozprávanie prerušilo.",
                "neutral",
                "c1-unit-6",
            ),
            PhrasebookEntry(
                "A teraz si predstav, otvorím dvere do kupé a oproti mne sedí náš bývalý triedny!",
                "V rozhovore s bývalým spolužiakom oživuješ rozhodujúci okamih.",
                "informal",
                "c1-unit-6",
            ),
            PhrasebookEntry(
                "Až neskôr mi došlo, prečo sa ma hneď vo dverách pýtal na sestru.",
                "Na záver príhody vysvetľuješ detail, ktorému si vtedy nerozumel.",
                "neutral",
                "c1-unit-6",
            ),
        ],
    ),
    PhrasebookCategory(
        "sk-finding-agreement-c1",
        "C1",
        "Susedská dohoda o využívaní dvora",
        "🏘️",
        [
            PhrasebookEntry(
                "Skôr než prejdeme k riešeniam, dajme priestor aj ľuďom z druhého vchodu.",
                "Na schôdzi zatiaľ dostala slovo iba jedna skupina obyvateľov.",
                "neutral",
                "c1-unit-7",
            ),
            PhrasebookEntry(
                "Susedia z prízemia vás prosia, aby ste po desiatej odchádzali bránou do ulice.",
                "Organizátorom premietania tlmočíš prosbu o zmenu trasy odchodu.",
                "neutral",
                "c1-unit-7",
            ),
            PhrasebookEntry(
                "Ak vám dobre rozumiem, prekáža vám najmä hluk pri upratovaní po akcii.",
                "Overuješ si, či si správne vystihol príčinu sťažností.",
                "neutral",
                "c1-unit-7",
            ),
            PhrasebookEntry(
                "Navrhujem, aby sme tento režim po dvoch premietaniach spoločne vyhodnotili.",
                "Ako sprostredkovateľ ponúkaš skúšobné obdobie obom stranám.",
                "formal",
                "c1-unit-7",
            ),
            PhrasebookEntry(
                "Na čase skončenia sme sa zhodli. Otázku upratovania zatiaľ nechávame otvorenú.",
                "Na záver schôdze oddeľuješ výsledok rokovania od nevyriešeného bodu.",
                "formal",
                "c1-unit-7",
            ),
        ],
    ),
]
