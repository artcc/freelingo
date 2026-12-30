"""Slovenian A2 placement questions: eight items per skill."""

from app.data._types import AssessmentQuestion

A2_QUESTIONS: list[AssessmentQuestion] = [
    AssessmentQuestion(
        "sl-g-a2-001",
        "grammar",
        "A2",
        "»Kako bosta prišla s postaje?« »Do hotela se bova peljala ___.«",
        [
            "s mestnim avtobusom",
            "z mestnim avtobusom",
            "z mestnega avtobusa",
            "v mestni avtobus",
        ],
        "z mestnim avtobusom",
        "sl-instrumental-a2",
    ),
    AssessmentQuestion(
        "sl-g-a2-002",
        "grammar",
        "A2",
        "V apartmaju imamo dovolj brisač, nimamo pa ___ za otroka.",
        ["dodatna postelja", "dodatno posteljo", "dodatni postelji", "dodatne postelje"],
        "dodatne postelje",
        "sl-negative-genitive-a2",
    ),
    AssessmentQuestion(
        "sl-g-a2-003",
        "grammar",
        "A2",
        "Eva in Nina potujeta sami. Eva piše domov: »Z Nino ___ v Izolo že včeraj zvečer.«",
        ["sva prišli", "sva prišla", "sta prišli", "smo prišle"],
        "sva prišli",
        "sl-irregular-past-a2",
    ),
    AssessmentQuestion(
        "sl-g-a2-004",
        "grammar",
        "A2",
        "»Je tvoja mama že dobila izvid?« »Ja, zdravnik ___ ga je poslal včeraj.«",
        ["jo", "je", "ji", "mu"],
        "ji",
        "sl-dative-pronouns-a2",
    ),
    AssessmentQuestion(
        "sl-g-a2-005",
        "grammar",
        "A2",
        "»Kaj je naredila Ana po plavanju?« »Najprej se je oprhala, potem ___ posušila lase.«",
        ["je se", "se je", "je si", "si je"],
        "si je",
        "sl-reflexive-si-a2",
    ),
    AssessmentQuestion(
        "sl-g-a2-006",
        "grammar",
        "A2",
        "Na pošti vikate stranko. Prositi jo želite, naj počaka s podpisom do prihoda "
        "sodelavke. Kaj rečete?",
        [
            "Podpišite obrazec kar zdaj.",
            "Ne podpisujte še obrazca.",
            "Ne podpisuj še obrazca.",
            "Podpiši obrazec kar zdaj.",
        ],
        "Ne podpisujte še obrazca.",
        "sl-negative-imperative-a2",
    ),
    AssessmentQuestion(
        "sl-g-a2-007",
        "grammar",
        "A2",
        "Modro kolo tehta dvanajst kilogramov, rdeče pa petnajst. Modro je tri kilograme "
        "___ od rdečega.",
        ["lažji", "lažja", "lažje", "najlažje"],
        "lažje",
        "sl-comparison-a2",
    ),
    AssessmentQuestion(
        "sl-g-a2-008",
        "grammar",
        "A2",
        "Luka in Maja načrtujeta jutrišnji večer. »Kje in kdaj, Maja?« "
        "»Po službi ___ pred kinom, Luka.«",
        ["se bova dobila", "bova se dobila", "se bosta dobila", "se bova dobili"],
        "se bova dobila",
        "sl-reflexive-future-a2",
    ),
    AssessmentQuestion(
        "sl-v-a2-001",
        "vocabulary",
        "A2",
        "V Celju moram izstopiti z vlaka iz Maribora in nadaljevati pot z vlakom za Velenje. "
        "Kaj moram narediti v Celju?",
        ["Podaljšati vozovnico.", "Rezervirati sedež.", "Prestopiti.", "Počakati na avtobus."],
        "Prestopiti.",
    ),
    AssessmentQuestion(
        "sl-v-a2-002",
        "vocabulary",
        "A2",
        "V apartmaju sta dve postelji. Z nama pride še sin in tudi on potrebuje prostor "
        "za spanje. Za kaj prosiva gostitelja?",
        [
            "Za dodatno ležišče.",
            "Za rezervno odejo.",
            "Za svežo posteljnino.",
            "Za stranski vhod.",
        ],
        "Za dodatno ležišče.",
    ),
    AssessmentQuestion(
        "sl-v-a2-003",
        "vocabulary",
        "A2",
        "»Ko vstanem, imam občutek, da se soba vrti.« Katero težavo opisuje bolnica?",
        ["Oteklino.", "Bolečino v križu.", "Zamašen nos.", "Vrtoglavico."],
        "Vrtoglavico.",
    ),
    AssessmentQuestion(
        "sl-v-a2-004",
        "vocabulary",
        "A2",
        "V ambulanti so mi rekli, da moram zjutraj priti na tešče. Kdaj bom zajtrkoval?",
        [
            "Pred odhodom od doma.",
            "Po pregledu.",
            "Na poti v ambulanto.",
            "V čakalnici pred pregledom.",
        ],
        "Po pregledu.",
    ),
    AssessmentQuestion(
        "sl-v-a2-005",
        "vocabulary",
        "A2",
        "Na kopališču hočem med plavanjem pod vodo odpreti oči, a me v vodi pečejo. "
        "Kaj si izposodim?",
        ["Plavalna očala.", "Plavalno kapo.", "Plavalno desko.", "Plavalni obroč."],
        "Plavalna očala.",
    ),
    AssessmentQuestion(
        "sl-v-a2-006",
        "vocabulary",
        "A2",
        "Paket je že na poti. Na spletni strani pošte želim preveriti, kje je zdaj. "
        "Kaj poiščem na potrdilu?",
        ["Ceno poštnine.", "Datum oddaje.", "Številko za sledenje.", "Naslov pošiljatelja."],
        "Številko za sledenje.",
    ),
    AssessmentQuestion(
        "sl-v-a2-007",
        "vocabulary",
        "A2",
        "»Najem stane dvanajst evrov. Pustite še trideset evrov, ki jih dobite nazaj, "
        "ko vrnete nepoškodovano kolo.« Kaj je teh trideset evrov?",
        ["Cena na uro.", "Vračljiva varščina.", "Doplačilo za zamudo.", "Cena čelade."],
        "Vračljiva varščina.",
    ),
    AssessmentQuestion(
        "sl-v-a2-008",
        "vocabulary",
        "A2",
        "Pri petkovem filmu piše »Razprodano«. Kaj to pomeni za prijatelja brez vstopnice?",
        [
            "Film si lahko ogleda brez plačila.",
            "Karto lahko kupi samo na spletu.",
            "Film so prestavili na drug dan.",
            "Za petek ni več prostih mest.",
        ],
        "Za petek ni več prostih mest.",
    ),
    AssessmentQuestion(
        "sl-r-a2-001",
        "reading",
        "A2",
        "Obvestilo na vlaku: »Zaradi del na progi bomo vožnjo končali v Divači. Potnike "
        "za Koper pred postajo čaka avtobus. Vozovnica za vlak velja tudi na avtobusu.« "
        "Kaj naredi potnica z vozovnico do Kopra?",
        [
            "V Divači počaka na naslednji vlak.",
            "Pri vozniku kupi še eno vozovnico.",
            "Do Kopra ostane na istem vlaku.",
            "V Divači gre s svojo karto na avtobus.",
        ],
        "V Divači gre s svojo karto na avtobus.",
    ),
    AssessmentQuestion(
        "sl-r-a2-002",
        "reading",
        "A2",
        "Gostitelj piše: »Danes sem do šestih v službi. Če prideta prej, je ključ v omarici "
        "pri vratih. Kodo sem vama poslal zjutraj. Po šesti vaju pričakam sam.« "
        "Lara in Žan prideta ob petih. Kako lahko takoj vstopita?",
        [
            "Pri gostitelju v službi prevzameta kodo.",
            "Vpišeta kodo iz jutranjega sporočila.",
            "Pri vratih počakata na gostitelja.",
            "V službo pokličeta po rezervni ključ.",
        ],
        "Vpišeta kodo iz jutranjega sporočila.",
    ),
    AssessmentQuestion(
        "sl-r-a2-003",
        "reading",
        "A2",
        "Sporočilo iz ambulante: »V sredo zdravnice ne bo. Vaš pregled bo dan pozneje "
        "ob isti uri. Če vam novi termin ustreza, nam ni treba odgovoriti.« "
        "Nejc je bil naročen za sredo ob desetih. V četrtek ima čas. Kaj naj naredi?",
        [
            "V sredo ob desetih naj gre v ambulanto.",
            "V četrtek ob desetih naj pokliče za termin.",
            "V četrtek ob desetih naj pride na pregled.",
            "V sredo naj pošlje prošnjo za drug datum.",
        ],
        "V četrtek ob desetih naj pride na pregled.",
    ),
    AssessmentQuestion(
        "sl-r-a2-004",
        "reading",
        "A2",
        "Bazen ima štiri proge. Ob njem piše: »Od 16. do 18. ure sta prvi dve progi namenjeni tečaju. "
        "Drugi plavalci lahko takrat uporabljajo zadnji dve progi, a danes je četrta zaprta.« "
        "Kje lahko ob petih popoldne plava Tanja, ki ni na tečaju?",
        ["Na tretji progi.", "Na prvi progi.", "Na četrti progi.", "Na drugi progi."],
        "Na tretji progi.",
    ),
    AssessmentQuestion(
        "sl-r-a2-005",
        "reading",
        "A2",
        "»Anže, jutri zjutraj odnesi paket na pošto. Na mizi sta dve nalepki. "
        "Na beli je star naslov, na rumeni pa naslov novega stanovanja. "
        "Belo lahko vržeš stran. Hvala, Iva.« Kaj želi Iva?",
        [
            "Da Anže na paket nalepi obe nalepki.",
            "Da Anže pošlje paket z rumeno nalepko.",
            "Da Anže odnese paket na stari naslov.",
            "Da Anže pusti paket na mizi do večera.",
        ],
        "Da Anže pošlje paket z rumeno nalepko.",
    ),
    AssessmentQuestion(
        "sl-r-a2-006",
        "reading",
        "A2",
        "Cenik za mestno kolo: »Ena ura: 4 €. Ves dan: 15 €. Čelada je pri celodnevnem "
        "najemu brezplačna, sicer stane 2 € na dan.« Maja potrebuje kolo in čelado za "
        "štiri ure. Kaj je zanjo najceneje?",
        [
            "Štiri ure in čelada za 18 €.",
            "Štiri ure brez čelade za 16 €.",
            "Ves dan z doplačilom za čelado za 17 €.",
            "Ves dan s čelado za 15 €.",
        ],
        "Ves dan s čelado za 15 €.",
    ),
    AssessmentQuestion(
        "sl-r-a2-007",
        "reading",
        "A2",
        "»Nina, film se začne ob devetih. Karte morava prevzeti pol ure prej. "
        "Jaz bom pri blagajni že ob osmih. Prideš deset minut za mano? Rok« "
        "Ob kateri uri Rok predlaga srečanje?",
        ["Ob 20.10.", "Ob 20.30.", "Ob 20.50.", "Ob 21.10."],
        "Ob 20.10.",
    ),
    AssessmentQuestion(
        "sl-r-a2-008",
        "reading",
        "A2",
        "Kino sporoča: »Nocojšnje predstave zaradi dežja ne bo. Film bomo pokazali "
        "v nedeljo. Današnje vstopnice veljajo tudi takrat. Če ne morete priti, jih "
        "do sobote vrnite pri blagajni.« Kaj naj naredi Ema, ki si v nedeljo želi "
        "ogledati film?",
        [
            "Nocoj naj gre v pokrito dvorano.",
            "V soboto naj zamenja vstopnico.",
            "V nedeljo naj prinese današnjo vstopnico.",
            "V nedeljo naj kupi novo vstopnico.",
        ],
        "V nedeljo naj prinese današnjo vstopnico.",
    ),
]
