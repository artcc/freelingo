"""Slovenian B2 phrases for explaining decisions and discussing evidence."""

from app.data._types import PhrasebookCategory, PhrasebookEntry

B2_CATEGORIES: list[PhrasebookCategory] = [
    PhrasebookCategory(
        "sl-open-air-cinema-b2",
        "B2",
        "Po filmskem večeru na prostem",
        "🎬",
        [
            PhrasebookEntry(
                "Če bi vedela, da pride toliko ljudi, bi naročila še eno vrsto stolov.",
                "Po razprodani predstavi s sodelavcem ocenjujeta obisk.",
                "neutral",
                "b2-unit-1",
            ),
            PhrasebookEntry(
                "Brez tebe bi še zdaj iskali pravi kabel!",
                "Prijatelju se v šali zahvališ, ker je rešil težavo z zvokom.",
                "informal",
                "b2-unit-1",
            ),
            PhrasebookEntry(
                "Če bi takrat vzeli manjše platno, bi ga zdaj lahko uporabljali tudi v dvorani.",
                "Ekipa razmišlja, zakaj mora za zimske projekcije najeti dodatno opremo.",
                "neutral",
                "b2-unit-1",
            ),
            PhrasebookEntry(
                "Bi nam lahko pojasnili, ali dovoljenje velja tudi za ponovitev projekcije?",
                "Po prekinitvi zaradi dežja se obrneš na distributerja filma.",
                "formal",
                "b2-unit-1",
            ),
            PhrasebookEntry(
                "Kaj praviš, da bi prihodnjič pogovor z režiserko posneli?",
                "S prijateljico iščeta rešitev za gledalce, ki morajo na zadnji avtobus.",
                "informal",
                "b2-unit-1",
            ),
        ],
    ),
    PhrasebookCategory(
        "sl-stream-sampling-b2",
        "B2",
        "Med meritvami ob potoku",
        "💧",
        [
            PhrasebookEntry(
                "Globino sva že izmerila, pretok pa še meriva.",
                "Vodji skupine sporočaš, katere podatke že lahko vpiše v poročilo.",
                "neutral",
                "b2-unit-2",
            ),
            PhrasebookEntry(
                "Počakaj, da se voda zbistri, sicer bova zajela še blato.",
                "Prijatelju svetuješ, kdaj naj napolni stekleničko z vzorcem.",
                "informal",
                "b2-unit-2",
            ),
            PhrasebookEntry(
                "Meritve smo prekinili, ko se je voda začela prelivati čez breg.",
                "Ob koncu dneva pojasniš vrzel v terenskem dnevniku.",
                "neutral",
                "b2-unit-2",
            ),
            PhrasebookEntry(
                "Ali lahko ostanete pri mostu, dokler ne pride druga skupina?",
                "Prostovoljca prosiš, naj pričaka sodelavce na merilnem mestu.",
                "formal",
                "b2-unit-2",
            ),
            PhrasebookEntry(
                "Ko praviš »nad jezom«, misliš gorvodno ali na vrhu jezu?",
                "Pred odhodom na teren preveriš, kje točno je zbirno mesto.",
                "informal",
                "b2-unit-2",
            ),
        ],
    ),
    PhrasebookCategory(
        "sl-skills-training-b2",
        "B2",
        "Pri organizatorju usposabljanja",
        "🎓",
        [
            PhrasebookEntry(
                "Je bila moja vloga že obravnavana ali še čakate na kakšno dokazilo?",
                "Po oddaji prijave pri svetovalki preveriš, ali moraš še kaj poslati.",
                "formal",
                "b2-unit-3",
            ),
            PhrasebookEntry(
                "Kdo odloča o tem, katere izkušnje se mi lahko priznajo?",
                "Pred vpisom se pozanimaš o upoštevanju dela v domači delavnici.",
                "neutral",
                "b2-unit-3",
            ),
            PhrasebookEntry(
                "Če prav razumem, sta mi bila priznana oba izbirna modula.",
                "Pri mentorju preveriš, ali si pravilno razumel sklep komisije.",
                "neutral",
                "b2-unit-3",
            ),
            PhrasebookEntry(
                "Se pri praktičnem preizkusu ocenjuje tudi postopek ali samo končni izdelek?",
                "Pred vajo želiš izvedeti, na kaj bodo ocenjevalci pozorni.",
                "neutral",
                "b2-unit-3",
            ),
            PhrasebookEntry(
                "Bi mi lahko pisno potrdili, do kdaj moram nadomestiti zamujene ure?",
                "Po daljši odsotnosti prosiš za natančen rok.",
                "formal",
                "b2-unit-3",
            ),
        ],
    ),
    PhrasebookCategory(
        "sl-orchard-b2",
        "B2",
        "Na delovni akciji v sadovnjaku",
        "🍎",
        [
            PhrasebookEntry(
                "Se spomniš, katera od teh dveh jablan je bila cepljena lani?",
                "S prijateljem iščeta drevo, na katerem manjka oznaka sorte.",
                "informal",
                "b2-unit-4",
            ),
            PhrasebookEntry(
                "Pazite, da pri košnji ob ograji pustite pas cvetočih rastlin.",
                "Prostovoljcem pokažeš, kje naj ohranijo pašo za čebele.",
                "neutral",
                "b2-unit-4",
            ),
            PhrasebookEntry(
                "Tiste hruške, pobrane s tal, dajva raje v drug zaboj.",
                "S prijateljico razvrščata pridelek pred shranjevanjem.",
                "informal",
                "b2-unit-4",
            ),
            PhrasebookEntry(
                "Bi nam pokazali, po čem prepoznate odmrlo vejo?",
                "Med prikazom obrezovanja prosiš sadjarja za praktičen nasvet.",
                "formal",
                "b2-unit-4",
            ),
            PhrasebookEntry(
                "Ko končate obiranje, prosim, zložite prazne zaboje pod nadstrešek.",
                "Pred odhodom razdeliš še zadnja opravila v skupini.",
                "neutral",
                "b2-unit-4",
            ),
        ],
    ),
    PhrasebookCategory(
        "sl-returnable-packaging-b2",
        "B2",
        "Pri stojnici s povratnimi lončki",
        "🥤",
        [
            PhrasebookEntry(
                "Če prav vidim, ste mi kavcijo zaračunali dvakrat.",
                "Pri blagajni opozoriš na možno napako na računu.",
                "formal",
                "b2-unit-5",
            ),
            PhrasebookEntry(
                "Ali dobim denar nazaj, tudi če lonček vrnem pri drugi stojnici?",
                "Pred odhodom na drug konec prireditve preveriš pogoje vračila.",
                "neutral",
                "b2-unit-5",
            ),
            PhrasebookEntry(
                "Tista dva evra nista za pijačo, ampak za lonček. Dobiš ju nazaj.",
                "Prijatelj se čudi visoki ceni soka, zato mu pojasniš račun.",
                "informal",
                "b2-unit-5",
            ),
            PhrasebookEntry(
                "Predlagam, da vračila ločimo od prodaje, saj se tu vrsti križata.",
                "Med gnečo organizatorjem predlagaš drugačno razporeditev stojnic.",
                "neutral",
                "b2-unit-5",
            ),
            PhrasebookEntry(
                "Da bi skrajšali čakanje, smo pri izhodu odprli še eno zbirno mesto.",
                "Obiskovalcem v vrsti poveš, kam še lahko odnesejo prazne lončke.",
                "neutral",
                "b2-unit-5",
            ),
        ],
    ),
    PhrasebookCategory(
        "sl-ebook-access-b2",
        "B2",
        "Pomoč pri branju e-knjig",
        "📖",
        [
            PhrasebookEntry(
                "Čeprav sem knjigo prenesla, je na vlaku brez povezave nisem mogla odpreti.",
                "Knjižničarju opišeš težavo z že izposojenim romanom.",
                "neutral",
                "b2-unit-6",
            ),
            PhrasebookEntry(
                "Bi lahko preverili, ali je ta izdaja združljiva z mojim bralnikom zaslona?",
                "Pred izposojo strokovne knjige potrebuješ podatek o dostopnosti.",
                "formal",
                "b2-unit-6",
            ),
            PhrasebookEntry(
                "Poskusi povečati še razmik med vrsticami. Meni je precej pomagalo.",
                "Prijateljici pokažeš nastavitev za udobnejše branje.",
                "informal",
                "b2-unit-6",
            ),
            PhrasebookEntry(
                "Tudi če bi mi rok podaljšali, bi knjigo raje vrnil, ker že drugi čakajo nanjo.",
                "V knjižnici pojasniš, zakaj ne boš prosil za dodaten teden.",
                "neutral",
                "b2-unit-6",
            ),
            PhrasebookEntry(
                "Bralnik je sicer priročen, a po zemljevidu v tiskani izdaji se lažje znajdem.",
                "Sopotnici razložiš, zakaj na pot še vedno vzameš tiskan vodnik.",
                "neutral",
                "b2-unit-6",
            ),
        ],
    ),
    PhrasebookCategory(
        "sl-bike-sharing-b2",
        "B2",
        "Na posvetu o mestnih kolesih",
        "🚲",
        [
            PhrasebookEntry(
                "Zjutraj pri nas zmanjka koles, medtem ko jih pred postajo nimajo kam vrniti.",
                "Sosedom pojasniš, kako sta težavi v dveh delih mesta povezani.",
                "neutral",
                "b2-unit-7",
            ),
            PhrasebookEntry(
                "Ste pri izračunu upoštevali tudi dneve, ko je bila postaja zaprta?",
                "Po predstavitvi rezultatov želiš izvedeti, kako so izračunali povprečje.",
                "formal",
                "b2-unit-7",
            ),
            PhrasebookEntry(
                "Morda se ljudje zdaj vozijo prej. Poglejva še podatke za šesto uro.",
                "S prijateljem iščeta razlago za manj voženj tik pred osmo.",
                "informal",
                "b2-unit-7",
            ),
            PhrasebookEntry(
                "Predlagate dodatna stojala, s čimer se strinjam. Kam bi jih postavili?",
                "Na posvetu podpreš zamisel in prosiš za natančnejši predlog.",
                "formal",
                "b2-unit-7",
            ),
            PhrasebookEntry(
                "Iz tega, da je voženj več, še ne sledi, da imamo tudi več uporabnikov.",
                "Opozoriš, da si lahko isti človek kolo izposodi večkrat na dan.",
                "neutral",
                "b2-unit-7",
            ),
        ],
    ),
]
