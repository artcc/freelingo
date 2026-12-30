"""Estonian A2 placement questions: eight items per skill."""

from app.data._types import AssessmentQuestion

A2_QUESTIONS: list[AssessmentQuestion] = [
    AssessmentQuestion(
        "et-g-a2-001",
        "grammar",
        "A2",
        "„Kust sa rongi peale tulid?“ – „___, aga mu sõber tuli alles Tapalt.“",
        ["Tallinnas", "Tallinnast", "Tallinnasse", "Tallinnal"],
        "Tallinnast",
        "et-elative-a2",
    ),
    AssessmentQuestion(
        "et-g-a2-002",
        "grammar",
        "A2",
        "„Kellelt sa need marjad ostsid?“ – „Ostsin need turult ühelt ___.“",
        [
            "kohalik talunik",
            "kohalikule talunikule",
            "kohalikul talunikul",
            "kohalikult talunikult",
        ],
        "kohalikult talunikult",
        "et-ablative-a2",
    ),
    AssessmentQuestion(
        "et-g-a2-003",
        "grammar",
        "A2",
        "Eile hommikul ___ me järve äärde ja pärast lõunat tulime suvilasse tagasi.",
        ["läksime", "läksite", "läksid", "lähen"],
        "läksime",
        "et-irregular-past-a2",
    ),
    AssessmentQuestion(
        "et-g-a2-004",
        "grammar",
        "A2",
        "„Kas te tegite eile õues tööd?“ – „Ei, me ___ aeda, sest terve päeva sadas.“",
        ["ei läksime", "ei lähe", "ei läinud", "ei läks"],
        "ei läinud",
        "et-negative-past-a2",
    ),
    AssessmentQuestion(
        "et-g-a2-005",
        "grammar",
        "A2",
        "„Mis kell saan homme vastuvõtule ___ ja mida pean kaasa ___?“",
        ["tulema / võtta", "tulla / võtta", "tulema / võtma", "tulla / võtma"],
        "tulla / võtma",
        "et-ma-infinitive-a2",
    ),
    AssessmentQuestion(
        "et-g-a2-006",
        "grammar",
        "A2",
        "„Kas pakk on veel sinu käes?“ – „Ei, ma saatsin ___ eile ära.“",
        ["see pakk", "seda pakki", "selle paki", "sellele pakile"],
        "selle paki",
        "et-total-object-a2",
    ),
    AssessmentQuestion(
        "et-g-a2-007",
        "grammar",
        "A2",
        "Raamatukoguhoidja palub tervel klassil lugemissaalis vaikselt olla. "
        "Kuidas ta pöördub kõigi laste poole korraga?",
        [
            "Ära räägi siin valjusti!",
            "Ärge rääkige siin valjusti!",
            "Rääkige siin valjusti!",
            "Ärge räägi siin valjusti!",
        ],
        "Ärge rääkige siin valjusti!",
        "et-negative-imperative-a2",
    ),
    AssessmentQuestion(
        "et-g-a2-008",
        "grammar",
        "A2",
        "Hommikune pilet maksab kuus eurot ja õhtune üheksa eurot. "
        "Hommikune pilet on õhtusest kolm eurot ___.",
        ["odavam", "kallim", "kõige odavam", "kõige kallim"],
        "odavam",
        "et-comparison-a2",
    ),
    AssessmentQuestion(
        "et-v-a2-001",
        "vocabulary",
        "A2",
        "Mu rong väljus täpselt sõiduplaani järgi kell 8.00. Jõudsin jaama kell 8.05. "
        "Mis juhtus?",
        ["Istusin ümber.", "Tulin rongist maha.", "Jäin rongist maha.", "Jõudsin rongi peale."],
        "Jäin rongist maha.",
    ),
    AssessmentQuestion(
        "et-v-a2-002",
        "vocabulary",
        "A2",
        "Maksan turul neljaeurose ostu eest viieeurose rahatähega. "
        "Kuidas nimetatakse eurot, mille müüja mulle tagasi annab?",
        ["Vahetusrahaks.", "Kilohinnaks.", "Soodustuseks.", "Kaardimakseks."],
        "Vahetusrahaks.",
    ),
    AssessmentQuestion(
        "et-v-a2-003",
        "vocabulary",
        "A2",
        "„Kasvuhoones on muld täiesti kuiv. Toon vett ja annan seda tomatitaimedele.“ "
        "Mida ma teen?",
        ["Rohin peenart.", "Kastan taimi.", "Niidan muru.", "Korjan saaki."],
        "Kastan taimi.",
    ),
    AssessmentQuestion(
        "et-v-a2-004",
        "vocabulary",
        "A2",
        "Pereõde küsib, kas mul on iiveldus. Milline vastus tähendab, et mul on see vaevus?",
        ["Mul on hääl ära.", "Mul on nina kinni.", "Mul kipitab kurk.", "Mul on süda paha."],
        "Mul on süda paha.",
    ),
    AssessmentQuestion(
        "et-v-a2-005",
        "vocabulary",
        "A2",
        "Pakk pole veel kohale jõudnud. Soovin veebist vaadata, kui kaugel see on. "
        "Mida ma saatjalt küsin?",
        ["Paki mõõtmeid.", "Jälgimisnumbrit.", "Saatmiskulu.", "Kapi uksekoodi."],
        "Jälgimisnumbrit.",
    ),
    AssessmentQuestion(
        "et-v-a2-006",
        "vocabulary",
        "A2",
        "Raamat tuleb homme tagasi viia, aga mul on veel sada lehekülge lugeda. "
        "Mida ma palun, kui tahan raamatut veel nädal aega enda käes hoida?",
        [
            "Palun pikendage mu laenutust.",
            "Palun pange mind järjekorda.",
            "Palun tehke mulle lugejakaart.",
            "Palun näidake tagastuskasti.",
        ],
        "Palun pikendage mu laenutust.",
    ),
    AssessmentQuestion(
        "et-v-a2-007",
        "vocabulary",
        "A2",
        "„Sõidame saarele ikka, aga sel laupäeval ei saa keegi tulla. "
        "Lähme parem nädala pärast.“ Mida me reisiga teeme?",
        [
            "Jätame reisi ära.",
            "Lühendame reisi.",
            "Alustame reisi varem.",
            "Lükkame reisi edasi.",
        ],
        "Lükkame reisi edasi.",
    ),
    AssessmentQuestion(
        "et-v-a2-008",
        "vocabulary",
        "A2",
        "„Võtame igaks juhuks lauamängud kaasa. Kui rannas on liiga tuuline, mängime "
        "külalistemajas.“ Kuidas nimetame sellist teist võimalust?",
        ["Kohtumispaigaks.", "Väljumisajaks.", "Varuplaaniks.", "Ööbimiskohaks."],
        "Varuplaaniks.",
    ),
    AssessmentQuestion(
        "et-r-a2-001",
        "reading",
        "A2",
        "Jaamas on teade: „Rööbaste remont algab Tapal. Tartusse sõitjad jätkavad "
        "sealt bussiga. Bussid ootavad jaamahoone ees. Rongipilet kehtib ka bussis.“ "
        "Kuidas saab Tartusse sõitev Kati Tapalt edasi?",
        [
            "Ta ootab järgmist rongi.",
            "Ta ostab jaamast uue bussipileti.",
            "Ta jääb samasse rongi istuma.",
            "Ta läheb oma piletiga asendusbussi.",
        ],
        "Ta läheb oma piletiga asendusbussi.",
    ),
    AssessmentQuestion(
        "et-r-a2-002",
        "reading",
        "A2",
        "Silt turul: „Maasikad: üks karp 4 eurot, kaks karpi kokku 7 eurot. "
        "Täna saab siin maksta ainult sularahas.“ Liisil on taskus viis eurot ja "
        "pangakaart. Mida ta saab sellelt müüjalt kohe osta?",
        [
            "Kaks karpi pangakaardiga.",
            "Ühe karbi sularaha eest.",
            "Kaks karpi sularaha eest.",
            "Ühe karbi pangakaardiga.",
        ],
        "Ühe karbi sularaha eest.",
    ),
    AssessmentQuestion(
        "et-r-a2-003",
        "reading",
        "A2",
        "„Eile jõudsin enne vihma muru ära niita. Öösel sadas kõvasti. "
        "Hommikul oli muld veel märg ja kastekann jäi kuuri. Mari“ Miks Mari lilli ei kastnud?",
        [
            "Muruniiduk ei töötanud.",
            "Mari jõudis alles öösel maale.",
            "Taimed said juba vihmavett.",
            "Mari ei leidnud kastekannu.",
        ],
        "Taimed said juba vihmavett.",
    ),
    AssessmentQuestion(
        "et-r-a2-004",
        "reading",
        "A2",
        "Pereõde kirjutab: „Teie vereproovi aeg jääb esmaspäeva hommikule. "
        "Arstiga kohtute kolmapäeva asemel reedel kell kümme. "
        "Siis arutate ka analüüsi tulemust.“ Millal peab patsient keskusesse minema?",
        [
            "Esmaspäeval ja reedel.",
            "Esmaspäeval ja kolmapäeval.",
            "Kolmapäeval ja reedel.",
            "Ainult reedel.",
        ],
        "Esmaspäeval ja reedel.",
    ),
    AssessmentQuestion(
        "et-r-a2-005",
        "reading",
        "A2",
        "„Tere! Sinu pakk ootab kesklinna pakiautomaadis neljapäeva õhtuni. "
        "Kui sa ei jõua järele, saad enne tähtaja lõppu hoiuaega kahe päeva võrra "
        "pikendada.“ Raul saab linna tulla alles laupäeval. Kuidas ta paki kätte saab?",
        [
            "Ta ootab laupäevani ja küsib siis lisaaega.",
            "Ta võtab paki reedel välja ilma aega muutmata.",
            "Ta pikendab kolmapäeval hoiuaega ja tuleb laupäeval.",
            "Ta läheb laupäeval sama koodiga teise automaadi juurde.",
        ],
        "Ta pikendab kolmapäeval hoiuaega ja tuleb laupäeval.",
    ),
    AssessmentQuestion(
        "et-r-a2-006",
        "reading",
        "A2",
        "„Reedel sulgeme raamatukogu kell 16. Laupäeval ja pühapäeval on maja kinni. "
        "Tagastuskast peaukse kõrval on avatud ööpäev läbi.“ "
        "Eva jõuab kohale reedel kell 18. Kuidas ta saab raamatu samal päeval tagastada?",
        [
            "Ta annab selle laenutusletti.",
            "Ta jätab selle lugemissaali.",
            "Ta viib selle lasteosakonda.",
            "Ta paneb selle maja ees olevasse kasti.",
        ],
        "Ta paneb selle maja ees olevasse kasti.",
    ),
    AssessmentQuestion(
        "et-r-a2-007",
        "reading",
        "A2",
        "„Valida on kahe toa vahel. Aiavaatega tuba maksab 60 eurot ja hommikusöök "
        "on hinnas. Merevaatega tuba maksab 55 eurot, hommikusöök lisaks 8 eurot inimese "
        "kohta.“ Milline valik on kahele inimesele koos hommikusöögiga odavam?",
        [
            "Aiavaatega tuba, kokku 60 eurot.",
            "Merevaatega tuba, kokku 55 eurot.",
            "Merevaatega tuba, kokku 63 eurot.",
            "Aiavaatega tuba, kokku 76 eurot.",
        ],
        "Aiavaatega tuba, kokku 60 eurot.",
    ),
    AssessmentQuestion(
        "et-r-a2-008",
        "reading",
        "A2",
        "„Jaan, praam väljub kell üksteist. Peame olema sadamas pool tundi varem. "
        "Bussijaamast sadamasse läheme koos jalgsi. Selleks kulub veerand tundi. "
        "Liina“ Mis kell peavad Jaan ja Liina hiljemalt bussijaamast liikuma hakkama?",
        ["Kell 10.00.", "Kell 10.15.", "Kell 10.30.", "Kell 10.45."],
        "Kell 10.15.",
    ),
]
