"""Slovenian A2 phrases for seven everyday situations."""

from app.data._types import PhrasebookCategory, PhrasebookEntry

A2_CATEGORIES: list[PhrasebookCategory] = [
    PhrasebookCategory(
        "sl-rail-journey-a2",
        "A2",
        "Na poti proti Kopru",
        "🚆",
        [
            PhrasebookEntry(
                "Eno povratno do Kopra za jutri, prosim.",
                "Pri okencu kupuješ vozovnico za pot tja in nazaj.",
                "neutral",
                "a2-unit-1",
            ),
            PhrasebookEntry(
                "Ali gre ta vlak naravnost do Kopra ali moram prestopiti?",
                "Na postaji preverjaš, ali lahko ostaneš na istem vlaku do cilja.",
                "neutral",
                "a2-unit-1",
            ),
            PhrasebookEntry(
                "Oprostite, s katerega tira odpelje vlak za Divačo?",
                "Uslužbenca prosiš za podatek, ki ga na tabli še ni.",
                "formal",
                "a2-unit-1",
            ),
            PhrasebookEntry(
                "Kje na vlaku je prostor za kolesa?",
                "Pred vstopom iščeš pravi vagon za kolo.",
                "neutral",
                "a2-unit-1",
            ),
            PhrasebookEntry(
                "Sem že na peronu. V katerem vagonu si?",
                "Po telefonu iščeš prijatelja, ki je že na vlaku.",
                "informal",
                "a2-unit-1",
            ),
            PhrasebookEntry(
                "Od tu naprej potujemo z avtobusom. Kje ustavi?",
                "Zaradi del na progi iščeš nadomestni prevoz.",
                "neutral",
                "a2-unit-1",
            ),
        ],
    ),
    PhrasebookCategory(
        "sl-apartment-stay-a2",
        "A2",
        "Pogovor z gostiteljem",
        "🔑",
        [
            PhrasebookEntry(
                "Dober večer, rezervacijo imava na priimek Zupan.",
                "Ob prihodu v apartma poveš, na katero ime je rezervirana nastanitev.",
                "formal",
                "a2-unit-2",
            ),
            PhrasebookEntry(
                "Prišla sva do hiše, a ne najdeva omarice za ključe.",
                "Zvečer pokličeš gostitelja, ker ne moreta v apartma.",
                "neutral",
                "a2-unit-2",
            ),
            PhrasebookEntry(
                "Vhodna koda ne deluje. Ali lahko preverite številke?",
                "Po neuspešnem poskusu odpiranja vrat prosiš za pomoč.",
                "formal",
                "a2-unit-2",
            ),
            PhrasebookEntry(
                "V kopalnici ni brisač. Jih imate morda v omari?",
                "Gostitelja vprašaš, kje so pripravljene brisače.",
                "formal",
                "a2-unit-2",
            ),
            PhrasebookEntry(
                "Ponoči je bilo v sobi hladno. Imate še kakšno odejo?",
                "Po prvi noči prosiš za dodatno odejo.",
                "formal",
                "a2-unit-2",
            ),
            PhrasebookEntry(
                "Ključe sva pustila na mizi in zaprla vrata. Hvala za vse!",
                "Po odhodu s sporočilom potrdiš dogovorjeno vračilo ključev.",
                "neutral",
                "a2-unit-2",
            ),
        ],
    ),
    PhrasebookCategory(
        "sl-clinic-pharmacy-a2",
        "A2",
        "Po telefonu, pri zdravniku in v lekarni",
        "🩺",
        [
            PhrasebookEntry(
                "Kličem zaradi pregleda. Ali imate danes še kaj prostega?",
                "V ambulanti preverjaš, ali lahko prideš še isti dan.",
                "formal",
                "a2-unit-3",
            ),
            PhrasebookEntry(
                "Že od nedelje me boli grlo in težko požiram.",
                "Zdravnici poveš, kdaj so se težave začele in kaj te moti.",
                "neutral",
                "a2-unit-3",
            ),
            PhrasebookEntry(
                "Zjutraj mi je bilo slabo, zdaj me pa boli še trebuh.",
                "Med pregledom opišeš spremembo počutja.",
                "neutral",
                "a2-unit-3",
            ),
            PhrasebookEntry(
                "Ali mi lahko izvid pošljete po pošti?",
                "Po pregledu vprašaš, kako lahko dobiš rezultate na dom.",
                "formal",
                "a2-unit-3",
            ),
            PhrasebookEntry(
                "Zdravnica je sinu predpisala sirup. Kolikokrat na dan naj ga vzame?",
                "V lekarni preverjaš, kako pogosto otrok potrebuje zdravilo.",
                "neutral",
                "a2-unit-3",
            ),
            PhrasebookEntry(
                "Ali vzamem tableto pred jedjo ali po njej?",
                "Ob prevzemu zdravila preverjaš navodilo glede obroka.",
                "neutral",
                "a2-unit-3",
            ),
        ],
    ),
    PhrasebookCategory(
        "sl-pool-visit-a2",
        "A2",
        "V garderobi in ob bazenu",
        "🏊",
        [
            PhrasebookEntry(
                "Ali si lahko pri vas izposodim plavalna očala?",
                "Na blagajni kopališča sprašuješ po manjkajoči opremi.",
                "formal",
                "a2-unit-4",
            ),
            PhrasebookEntry(
                "Kje se lahko preoblečem v kopalke?",
                "Po vstopu na kopališče iščeš garderobo.",
                "neutral",
                "a2-unit-4",
            ),
            PhrasebookEntry(
                "S to zapestnico ne morem odpreti omarice. Mi lahko pomagate?",
                "Pri omaricah za pomoč prosiš zaposlenega na kopališču.",
                "formal",
                "a2-unit-4",
            ),
            PhrasebookEntry(
                "Najprej se oprham, potem pridem za tabo.",
                "Prijateljici poveš, naj te ne čaka v garderobi.",
                "informal",
                "a2-unit-4",
            ),
            PhrasebookEntry(
                "Je ta proga prosta ali imate tukaj tečaj?",
                "Ob robu bazena preverjaš, kje lahko plavaš.",
                "neutral",
                "a2-unit-4",
            ),
            PhrasebookEntry(
                "Koliko dolžin si preplavala, ko sem počival?",
                "Po odmoru vprašaš prijateljico, kako daleč je prišla.",
                "informal",
                "a2-unit-4",
            ),
        ],
    ),
    PhrasebookCategory(
        "sl-mail-counter-a2",
        "A2",
        "Oddaja in prevzem pošiljke",
        "📦",
        [
            PhrasebookEntry(
                "Tole pismo želim poslati priporočeno, prosim.",
                "Pri poštnem okencu izbereš način pošiljanja.",
                "neutral",
                "a2-unit-5",
            ),
            PhrasebookEntry(
                "Mi lahko pokažete, kam moram vpisati svoj naslov?",
                "Pri izpolnjevanju obrazca ne ločiš polj za pošiljatelja in naslovnika.",
                "formal",
                "a2-unit-5",
            ),
            PhrasebookEntry(
                "Zadnjo rubriko pustite prazno in se podpišite spodaj.",
                "Stranki razložiš, kako naj dokonča obrazec.",
                "formal",
                "a2-unit-5",
            ),
            PhrasebookEntry(
                "Ne zalepi še kuverte, manjka še ena fotografija.",
                "Doma prijatelja spomniš, da pismo še ni pripravljeno za oddajo.",
                "informal",
                "a2-unit-5",
            ),
            PhrasebookEntry(
                "Ali mi lahko na potrdilu označite številko za sledenje?",
                "Po oddaji paketa želiš na spletu preverjati, kje je.",
                "formal",
                "a2-unit-5",
            ),
            PhrasebookEntry(
                "Imam obvestilo o pošiljki. Potrebujete še osebno izkaznico?",
                "Ob prevzemu preverjaš, katere dokumente moraš pokazati.",
                "formal",
                "a2-unit-5",
            ),
        ],
    ),
    PhrasebookCategory(
        "sl-renting-bikes-a2",
        "A2",
        "V izposojevalnici koles",
        "🚲",
        [
            PhrasebookEntry(
                "Katero kolo je primernejše za pot ob obali?",
                "Pred izletom prosiš za pomoč pri izbiri med dvema kolesoma.",
                "neutral",
                "a2-unit-6",
            ),
            PhrasebookEntry(
                "Tole mi je malo previsoko. Imate kaj manjšega?",
                "Po kratki vožnji prosiš za drugo velikost kolesa.",
                "formal",
                "a2-unit-6",
            ),
            PhrasebookEntry(
                "Prosim, nastavite mi sedež še malo nižje.",
                "Z nogami komaj dosežeš pedala.",
                "formal",
                "a2-unit-6",
            ),
            PhrasebookEntry(
                "S tem kolesom se precej lažje peljem v klanec.",
                "Po preizkusu obeh koles pojasniš svojo izbiro.",
                "neutral",
                "a2-unit-6",
            ),
            PhrasebookEntry(
                "Kaj se bolj splača, najem za pet ur ali za ves dan?",
                "Pri blagajni primerjaš stroške dveh možnosti.",
                "neutral",
                "a2-unit-6",
            ),
            PhrasebookEntry(
                "Poglej, po tej poti prideva najhitreje do plaže.",
                "S prijateljem na zemljevidu izbirata med več potmi.",
                "informal",
                "a2-unit-6",
            ),
        ],
    ),
    PhrasebookCategory(
        "sl-cinema-plans-a2",
        "A2",
        "Povabilo na film in sprememba načrta",
        "🎬",
        [
            PhrasebookEntry(
                "Greš v petek z nami v kino na prostem?",
                "Prijatelja povabiš na skupen večerni ogled filma.",
                "informal",
                "a2-unit-7",
            ),
            PhrasebookEntry(
                "Z veseljem! Kje se bomo dobili?",
                "Sprejmeš povabilo in preveriš kraj srečanja.",
                "informal",
                "a2-unit-7",
            ),
            PhrasebookEntry(
                "Jaz bom kupila vstopnice, ti pa prinesi odejo.",
                "S prijateljem si razdelita priprave na večer pod zvezdami.",
                "informal",
                "a2-unit-7",
            ),
            PhrasebookEntry(
                "Čez deset minut bom tam. Mi prihraniš mesto?",
                "Med potjo prijateljici sporočiš, da malo zamujaš.",
                "informal",
                "a2-unit-7",
            ),
            PhrasebookEntry(
                "Film so prestavili na nedeljo. Ti tudi takrat ustreza?",
                "Po spremembi datuma preveriš, ali dogovor še velja.",
                "informal",
                "a2-unit-7",
            ),
            PhrasebookEntry(
                "V nedeljo žal ne morem. Do kdaj lahko vrnem vstopnico?",
                "Pri blagajni preverjaš rok za vračilo po spremembi sporeda.",
                "neutral",
                "a2-unit-7",
            ),
        ],
    ),
]
