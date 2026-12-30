"""Slovak B1 placement questions with balanced answer positions by skill."""

from app.data._types import AssessmentQuestion

B1_QUESTIONS: list[AssessmentQuestion] = [
    AssessmentQuestion(
        "sk-g-b1-001",
        "grammar",
        "B1",
        "Petra a ja bývame ďaleko od dielne. Ako vyjadrím našu spoločnú predstavu? "
        "„Keby sme bývali bližšie, do dielne ___ aj cez týždeň.“",
        ["by chodili", "by sme chodili", "by ste chodili", "by som chodila"],
        "by sme chodili",
        "sk-ak-keby-b1",
    ),
    AssessmentQuestion(
        "sk-g-b1-002",
        "grammar",
        "B1",
        "Na pohovore vykáš vedúcej predajne. Ako ju požiadaš o rozpis služieb? "
        "„Pani vedúca, ___ mi ukázať rozpis na júl?“",
        ["mohla by si", "mohla by ste", "mohli by sme", "mohli by ste"],
        "mohli by ste",
        "sk-polite-requests-b1",
    ),
    AssessmentQuestion(
        "sk-g-b1-003",
        "grammar",
        "B1",
        "Kolegyňa sa pýta na prilbu pre pána Hrušku. Ako jej povieš, že pán Hruška "
        "už prilbu dostal od teba? „Ráno ___ odovzdal pri pokladnici.“",
        ["som mu ju", "som jej ho", "som im ju", "som mu ich"],
        "som mu ju",
        "sk-clitic-clusters-b1",
    ),
    AssessmentQuestion(
        "sk-g-b1-004",
        "grammar",
        "B1",
        "Lúku máme po pravej ruke od začiatku až po koniec cesty popri plote. "
        "Na trávu vôbec nevstúpime. Ako opíšeš túto časť výletu?",
        [
            "Prejdeme cez lúku.",
            "Vojdeme na lúku.",
            "Obídeme lúku.",
            "Zídeme z lúky.",
        ],
        "Obídeme lúku.",
        "sk-route-prefixes-b1",
    ),
    AssessmentQuestion(
        "sk-g-b1-005",
        "grammar",
        "B1",
        "„Keď som maľovala vázu, zhaslo svetlo.“ Čo vieme z tejto vety o poradí dejov?",
        [
            "Svetlo zhaslo ešte pred začiatkom maľovania.",
            "Svetlo zhaslo až po dokončení maľby.",
            "Celý čas som maľovala pri zhasnutom svetle.",
            "Svetlo zhaslo v priebehu maľovania.",
        ],
        "Svetlo zhaslo v priebehu maľovania.",
        "sk-narrative-aspect-b1",
    ),
    AssessmentQuestion(
        "sk-g-b1-006",
        "grammar",
        "B1",
        "„O termíne som sa dohodol s pracovníčkou servisu. Pracovníčka, ___ som "
        "sa dohodol na termíne, mi práve volala.“",
        ["o ktorej", "s ktorou", "ku ktorej", "na ktorú"],
        "s ktorou",
        "sk-relative-prepositions-b1",
    ),
    AssessmentQuestion(
        "sk-g-b1-007",
        "grammar",
        "B1",
        "V stredu mi suseda povedala: „Zajtra ti prinesiem kľúč.“ Vo štvrtok ráno "
        "o tom hovorím bratovi. Ako mu presne odovzdám túto informáciu?",
        [
            "Suseda včera povedala, že ti dnes prinesie kľúč.",
            "Suseda včera povedala, že jej dnes prinesiem kľúč.",
            "Suseda včera povedala, že mi dnes prinesie kľúč.",
            "Suseda včera povedala, že mi zajtra prinesie kľúč.",
        ],
        "Suseda včera povedala, že mi dnes prinesie kľúč.",
        "sk-reported-speech-b1",
    ),
    AssessmentQuestion(
        "sk-g-b1-008",
        "grammar",
        "B1",
        "„Sklad nezamknem, kým sa nevrátia obaja susedia.“ Jeden sused už prišiel, "
        "druhý ešte pracuje na dvore. Čo zodpovedá môjmu výroku?",
        [
            "So zamknutím počkám aj na druhého suseda.",
            "Zamknem hneď po návrate prvého suseda.",
            "Zamknem skôr, ako sa druhý sused vráti.",
            "Požiadam prvého suseda, aby teraz zamkol.",
        ],
        "So zamknutím počkám aj na druhého suseda.",
        "sk-until-b1",
    ),
    AssessmentQuestion(
        "sk-v-b1-001",
        "vocabulary",
        "B1",
        "V inzeráte sa píše: „Hľadáme niekoho, kto už aspoň rok opravoval bicykle "
        "v servise.“ Čo bude firmu zaujímať?",
        ["Dĺžka skúšobnej doby.", "Výška príplatkov.", "Prax v odbore.", "Termín nástupu."],
        "Prax v odbore.",
    ),
    AssessmentQuestion(
        "sk-v-b1-002",
        "vocabulary",
        "B1",
        "V požičovni zaplatíš za deň dvanásť eur. Ďalších dvadsať eur dostaneš späť, "
        "keď prinesieš lyže v poriadku. Ako sa volá tých dvadsať eur?",
        ["Vratná záloha.", "Denná sadzba.", "Príplatok za víkend.", "Poplatok za výmenu."],
        "Vratná záloha.",
    ),
    AssessmentQuestion(
        "sk-v-b1-003",
        "vocabulary",
        "B1",
        "„Pri prameni sme si na tabuliach na jednom stĺpe prečítali, že doprava je to "
        "na chatu pol hodiny a doľava k jazeru desať minút.“ Čo sme pri prameni našli?",
        ["Prístrešok.", "Lávku.", "Sedlo.", "Smerovník."],
        "Smerovník.",
    ),
    AssessmentQuestion(
        "sk-v-b1-004",
        "vocabulary",
        "B1",
        "Na kurze už niet voľných miest. Môžeš sa však pridať, ak sa niekto odhlási. "
        "O čo požiadaš organizátorku, aby si mal takúto možnosť?",
        [
            "O presun na ďalší ročník.",
            "O zápis do zoznamu náhradníkov.",
            "O vrátenie poplatku za materiál.",
            "O potvrdenie účasti na kurze.",
        ],
        "O zápis do zoznamu náhradníkov.",
    ),
    AssessmentQuestion(
        "sk-v-b1-005",
        "vocabulary",
        "B1",
        "Po sprchovaní stojím vo vode. Kohútik sa dá zavrieť, ale voda z vaničky "
        "mizne veľmi pomaly. Ktorý problém najlepšie vystihuje tento opis?",
        [
            "Upchatý odtok.",
            "Kvapkajúci kohútik.",
            "Prasknutá prívodná hadica.",
            "Zatvorený hlavný uzáver.",
        ],
        "Upchatý odtok.",
    ),
    AssessmentQuestion(
        "sk-v-b1-006",
        "vocabulary",
        "B1",
        "Technik ti za cestu k tebe domov zaúčtuje pätnásť eur, aj keď nakoniec "
        "nič nevymení. Pod akou položkou bude táto suma na účte?",
        [
            "Náhradný diel.",
            "Záloha na materiál.",
            "Poplatok za výjazd.",
            "Montáž spotrebiča.",
        ],
        "Poplatok za výjazd.",
    ),
    AssessmentQuestion(
        "sk-v-b1-007",
        "vocabulary",
        "B1",
        "Na schôdzi si bol až do konca. Pri rozhodovaní o novej bráne si nedal hlas "
        "ani jednej strane. Ako to povieš?",
        [
            "Hlasoval som proti návrhu.",
            "Zdržal som sa hlasovania.",
            "Podporil som návrh.",
            "Odišiel som pred hlasovaním.",
        ],
        "Zdržal som sa hlasovania.",
    ),
    AssessmentQuestion(
        "sk-v-b1-008",
        "vocabulary",
        "B1",
        "Susedia dnes čistia dvor. Chceš im ponúknuť, že budeš chvíľu pracovať s nimi. "
        "Ktorú vetu zvolíš?",
        [
            "Na túto prácu by som si niekoho zavolal.",
            "Rád by som vás poprosil o pomoc s dvorom.",
            "Dnes by som tú prácu nechal na vás.",
            "Aj ja by som rád priložil ruku k dielu.",
        ],
        "Aj ja by som rád priložil ruku k dielu.",
    ),
    AssessmentQuestion(
        "sk-r-b1-001",
        "reading",
        "B1",
        "„Prvé dva týždne budete pracovať s kolegyňou od ôsmej do štvrtej. Potom sa "
        "budete striedať na rannej a popoludňajšej zmene. Víkendy máte zatiaľ voľné.“ "
        "Čo sa podľa vedúcej zmení od tretieho týždňa?",
        [
            "Nový pracovník začne chodiť aj v sobotu.",
            "Kolegyňa ho začne zaúčať každé ráno.",
            "Bude pracovať už len popoludní.",
            "Nebude začínať každý deň v rovnakom čase.",
        ],
        "Nebude začínať každý deň v rovnakom čase.",
    ),
    AssessmentQuestion(
        "sk-r-b1-002",
        "reading",
        "B1",
        "Odkaz v požičovni: „Pán Bielik vrátil lyže aj prilbu. Palice si nechal v aute, "
        "syn nám ich donesie po škole. Zálohu im vydaj, až keď bude výstroj kompletný.“ "
        "Čo má kolegyňa urobiť, keď syn prinesie obe palice?",
        [
            "Odložiť prilbu pre otca.",
            "Vyplatiť rodine celú zálohu.",
            "Počkať ešte na vrátenie lyží.",
            "Predĺžiť synovi výpožičku palíc.",
        ],
        "Vyplatiť rodine celú zálohu.",
    ),
    AssessmentQuestion(
        "sk-r-b1-003",
        "reading",
        "B1",
        "„Zelená trasa vedie priamo na chatu, ale po búrke je lávka na nej zatvorená. "
        "Po modrej sa dostanete k prameňu. Odtiaľ vedie na chatu žltá značka. "
        "Po modrej ďalej by ste sa vrátili do obce.“ Ako sa teraz dostaneš na chatu?",
        [
            "Pri lávke zo zelenej odbočím na modrú.",
            "Po modrej pôjdem aj za prameňom.",
            "Pri prameni prejdem z modrej na žltú.",
            "Od prameňa pôjdem po zelenej cez lávku.",
        ],
        "Pri prameni prejdem z modrej na žltú.",
    ),
    AssessmentQuestion(
        "sk-r-b1-004",
        "reading",
        "B1",
        "„V sobotu sme misky iba vytvarovali. V utorok ešte neboli suché, a tak "
        "lektorka presunula prvé vypaľovanie na štvrtok. Až po ňom si vyberieme "
        "glazúru a nanesieme ju na misky.“ Čo platilo v stredu večer?",
        [
            "Misky už mali tvar, ale ešte neboli v peci.",
            "Misky už boli v peci a čakali na glazúru.",
            "Farbu glazúry už poznali, ale misky ešte schli.",
            "Na miskách už schla prvá vrstva glazúry.",
        ],
        "Misky už mali tvar, ale ešte neboli v peci.",
    ),
    AssessmentQuestion(
        "sk-r-b1-005",
        "reading",
        "B1",
        "Servis píše: „Za zistenie príčiny poruchy zaplatíte dvadsať eur. Ak nám "
        "potom zveríte aj opravu, túto sumu vám odpočítame z ceny opravy. Cestu "
        "technika účtujeme vždy osobitne.“ Kedy zákazník zaplatí za opravu o dvadsať eur menej?",
        [
            "Keď si sám kúpi potrebnú súčiastku.",
            "Keď mu spotrebič opraví ten istý servis.",
            "Keď technik zistí príčinu pri prvej návšteve.",
            "Keď zaplatí cestu technika vopred.",
        ],
        "Keď mu spotrebič opraví ten istý servis.",
    ),
    AssessmentQuestion(
        "sk-r-b1-006",
        "reading",
        "B1",
        "„Vo štvrtok od ôsmej budeme robiť odpočet meračov. Ak nemôžete byť doma, "
        "poverená osoba môže technika vpustiť namiesto vás. Náhradný termín si treba "
        "dohodnúť len vtedy, ak sa do bytu nedostaneme.“ Eva bude v práci, ale jej "
        "brat má kľúče a môže prísť. Ako môže Eva zachovať pôvodný termín?",
        [
            "Poverí brata, aby technikovi otvoril.",
            "Pošle technikovi číslo bratovho bytu.",
            "Požiada správcu o návštevu v piatok.",
            "Nechá technikovi odkaz s časom návratu.",
        ],
        "Poverí brata, aby technikovi otvoril.",
    ),
    AssessmentQuestion(
        "sk-r-b1-007",
        "reading",
        "B1",
        "„Zajtra mám polievať ja, ale vrátim sa až v nedeľu večer. Zuzka, mohla by si "
        "to zajtra vziať za mňa? Na budúci utorok by som zas polial záhony namiesto "
        "teba. Daj mi vedieť do večera. Peter.“ Na čo Peter čaká?",
        [
            "Na správu, či sa Zuzka v nedeľu vráti.",
            "Na potvrdenie, že zajtra budú polievať spolu.",
            "Na čas, kedy má v utorok prísť Zuzka.",
            "Na súhlas Zuzky s výmenou služieb.",
        ],
        "Na súhlas Zuzky s výmenou služieb.",
    ),
    AssessmentQuestion(
        "sk-r-b1-008",
        "reading",
        "B1",
        "„Sobotná dielňa bude aj za dažďa. Vonku máme dosť miesta pre všetkých, "
        "do klubovne sa však zmestí len prvých desať prihlásených. Ostatným v takom "
        "prípade ponúkneme nedeľný termín.“ Jana sa prihlásila ako dvanásta. "
        "Čo rozhodne o tom, či sa môže zúčastniť v sobotu?",
        [
            "Či príde ku klubovni medzi prvými desiatimi.",
            "Či sa prihlási aj na nedeľnú dielňu.",
            "Či počasie dovolí pracovať vonku.",
            "Či do soboty pribudnú ďalší záujemcovia.",
        ],
        "Či počasie dovolí pracovať vonku.",
    ),
]
