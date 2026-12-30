"""Estonian B1 placement items with balanced answer positions by skill."""

from app.data._types import AssessmentQuestion

B1_QUESTIONS: list[AssessmentQuestion] = [
    AssessmentQuestion(
        "et-g-b1-001",
        "grammar",
        "B1",
        "Tööandja küsib: „Kas teil on uute töötajate juhendamise kogemust?“ "
        "Kuidas vastad enda ja kolleegi kohta? „Jah, me ___ koos mitut praktikanti juhendanud.“",
        ["olen", "olete", "oleme", "on"],
        "oleme",
        "et-perfect-b1",
    ),
    AssessmentQuestion(
        "et-g-b1-002",
        "grammar",
        "B1",
        "„Pärast kooli õppisin ___ ja nüüd töötan selles muuseumis ___.“ "
        "Milline paar väljendab kõigepealt omandatud ametit ja seejärel praegust rolli?",
        ["giidiks … giidina", "giidina … giidiks", "giidile … giidilt", "giidist … giidini"],
        "giidiks … giidina",
        "et-essive-b1",
    ),
    AssessmentQuestion(
        "et-g-b1-003",
        "grammar",
        "B1",
        "Ringkäik algab kell kaks ja lõpeb kell neli. Külalised peavad kohal olema "
        "hiljemalt kell kaks. „Tulge palun kella ___. Ringkäik kestab kella ___.“",
        ["kaheni … neljaks", "kahest … neljaks", "kaheni … neljast", "kaheks … neljani"],
        "kaheks … neljani",
        "et-terminative-b1",
    ),
    AssessmentQuestion(
        "et-g-b1-004",
        "grammar",
        "B1",
        "Matkajuht kontrollib varustust. „Ilma ___ ei luba ma kedagi kanuusse.“ "
        "Milline vorm sobib lünka, kui vest peab olema kandjale õige suurusega?",
        [
            "parajata päästevestita",
            "paraja päästevestita",
            "parajat päästevesti",
            "paraja päästevestiga",
        ],
        "paraja päästevestita",
        "et-case-modifiers-b1",
    ),
    AssessmentQuestion(
        "et-g-b1-005",
        "grammar",
        "B1",
        "Kuidas väljendab bänd oma eelistust eitavas tingivas kõneviisis? "
        "„Kui saaksime ise valida, siis me ___ nii hilja õhtul.“",
        ["ei alustaks", "ei alustaksime", "ei alustanud", "ei alusta"],
        "ei alustaks",
        "et-conditional-b1",
    ),
    AssessmentQuestion(
        "et-g-b1-006",
        "grammar",
        "B1",
        "„Kui helirežissöör tagasi tuli, oli külaline juba lahkunud, aga saatejuht oli "
        "endiselt stuudios.“ Milline sündmuste järjekord sobib selle lausega?",
        [
            "Helirežissöör tuli tagasi ja alles siis läks külaline ära.",
            "Külaline ja saatejuht lahkusid enne helirežissööri tagasitulekut.",
            "Külaline läks ära enne helirežissööri tagasitulekut.",
            "Saatejuht lahkus, kui helirežissöör koos külalisega tagasi tuli.",
        ],
        "Külaline läks ära enne helirežissööri tagasitulekut.",
        "et-pluperfect-b1",
    ),
    AssessmentQuestion(
        "et-g-b1-007",
        "grammar",
        "B1",
        "„Jätsin eile ratta ühe mehaaniku kätte. Andsin talle ka oma telefoninumbri. "
        "Täna helistas mulle mehaanik, ___ ma oma numbri andsin.“",
        ["kellelt", "kellele", "kellega", "keda"],
        "kellele",
        "et-relative-cases-b1",
    ),
    AssessmentQuestion(
        "et-g-b1-008",
        "grammar",
        "B1",
        "Teisipäeval ütles Liis mulle: „Ma toon sulle homme keldrivõtme.“ "
        "Kuidas annan selle teate kolmapäeva hommikul oma vennale edasi?",
        [
            "Liis ütles eile, et ta toob sulle täna keldrivõtme.",
            "Liis ütles eile, et ma toon talle täna keldrivõtme.",
            "Liis ütles eile, et ta toob mulle homme keldrivõtme.",
            "Liis ütles eile, et ta toob mulle täna keldrivõtme.",
        ],
        "Liis ütles eile, et ta toob mulle täna keldrivõtme.",
        "et-reported-speech-b1",
    ),
    AssessmentQuestion(
        "et-v-b1-001",
        "vocabulary",
        "B1",
        "Tööandja kirjutab: „Palun lisage avaldusele ühe inimese nimi ja telefoninumber. "
        "Soovime temalt küsida, kuidas te oma eelmises ametis hakkama saite.“ "
        "Keda palub tööandja nimetada?",
        ["Uut juhendajat.", "Tulevast kolleegi.", "Teist kandidaati.", "Soovitajat."],
        "Soovitajat.",
    ),
    AssessmentQuestion(
        "et-v-b1-002",
        "vocabulary",
        "B1",
        "„Üks väljapanek jutustab linna ajaloost ja jääb siia aastateks. Selle kõrval "
        "näeb ainult sel kuul kohalike laste joonistusi.“ Kuidas nimetada esimest väljapanekut?",
        ["Ajutine näitus.", "Püsiekspositsioon.", "Giidiga ringkäik.", "Avatud töötuba."],
        "Püsiekspositsioon.",
    ),
    AssessmentQuestion(
        "et-v-b1-003",
        "vocabulary",
        "B1",
        "„Tagasiteel aerutasime kõvasti, aga niipea kui puhkasime, kandis vesi meid "
        "jälle tuldud teed tagasi.“ Kuidas liikusime aerutades?",
        ["Pärivoolu.", "Risti üle jõe.", "Vastuvoolu.", "Ümber paadisilla."],
        "Vastuvoolu.",
    ),
    AssessmentQuestion(
        "et-v-b1-004",
        "vocabulary",
        "B1",
        "Bändi laulja kirjutab: „Reedene proov jääb sel nädalal ära. "
        "Kohtume selle asemel järgmisel esmaspäeval "
        "samas ruumis.“ Mis muutus?",
        [
            "Bänd lükkas proovi edasi.",
            "Bänd tõi proovi varasemaks.",
            "Bänd pikendas reedest proovi.",
            "Bänd vahetas prooviruumi.",
        ],
        "Bänd lükkas proovi edasi.",
    ),
    AssessmentQuestion(
        "et-v-b1-005",
        "vocabulary",
        "B1",
        "Kontserdi kava viimane pala on läbi, kuid publik plaksutab edasi. Muusikud "
        "tulevad lavale tagasi ja mängivad veel ühe pala. Mis see on?",
        ["Avalugu.", "Heliproov.", "Lisalugu.", "Vahemäng."],
        "Lisalugu.",
    ),
    AssessmentQuestion(
        "et-v-b1-006",
        "vocabulary",
        "B1",
        "Saatejuht ütleb: „Enne uudiseid jõuame võtta veel ühe lühikese kõne. "
        "Pikema arutelu jätame järgmiseks nädalaks.“ Milline väljend sobib olukorraga?",
        [
            "Ühendus on katkenud.",
            "Salvestus läks kaduma.",
            "Heliproov alles algab.",
            "Eetriaeg saab otsa.",
        ],
        "Eetriaeg saab otsa.",
    ),
    AssessmentQuestion(
        "et-v-b1-007",
        "vocabulary",
        "B1",
        "Töökojas ütleb meister: „Auk on väike, uut sisekummi pole vaja. Panen "
        "sinna spetsiaalse lapi peale.“ Mida meister teeb?",
        [
            "Paikab sisekummi.",
            "Vahetab piduritrossi.",
            "Kontrollib rehvirõhku.",
            "Keerab mutri kinni.",
        ],
        "Paikab sisekummi.",
    ),
    AssessmentQuestion(
        "et-v-b1-008",
        "vocabulary",
        "B1",
        "Majaelanikud tulevad laupäeval vabatahtlikult kokku. Ühed riisuvad lehti, "
        "teised värvivad pinke ja kolmandad parandavad aeda. Kuidas seda päeva nimetada?",
        ["Ühistu koosolek.", "Hoovitalgud.", "Maja ülevaatus.", "Koristusjärjekord."],
        "Hoovitalgud.",
    ),
    AssessmentQuestion(
        "et-r-b1-001",
        "reading",
        "B1",
        "„Otsime suveks külastusjuhti. Varasem töö muuseumis tuleb kasuks, kuid pole "
        "kohustuslik. Küll aga peab iga kandidaat suutma juhatada ringkäiku nii eesti "
        "kui ka soome keeles.“ Kes vastab kuulutuse kohustuslikule tingimusele?",
        [
            "Anu on töötanud muuseumis ja juhib ringkäike ainult eesti keeles.",
            "Kaur tutvustab turistidele vanalinna mõlemas keeles, muuseumis pole ta töötanud.",
            "Eve töötab muuseumipoes ja alles alustas soome keele õpinguid.",
            "Olli juhib ringkäike soome keeles, eesti keeles oskab ta veel ainult tervitada.",
        ],
        "Kaur tutvustab turistidele vanalinna mõlemas keeles, muuseumis pole ta töötanud.",
    ),
    AssessmentQuestion(
        "et-r-b1-002",
        "reading",
        "B1",
        "„Muuseum on laupäeval avatud kella kuueni. Kassa sulgub pool tundi varem. "
        "Veebist ostetud piletiga pääseb sisse veel veerand tundi pärast kassa sulgemist.“ "
        "Mari ja Tõnu jõuavad ukse juurde kell 17.40. Maril on veebipilet, Tõnu tahab "
        "osta pileti kassast. Milline väide vastab muuseumi teatele?",
        [
            "Mõlemad saavad veel kassast pileti osta.",
            "Kumbki ei pääse enam sel päeval sisse.",
            "Mari saab sisse, Tõnu ei saa enam kassast piletit osta.",
            "Mari peab ootama kella kuueni, Tõnu saab kohe pileti osta.",
        ],
        "Mari saab sisse, Tõnu ei saa enam kassast piletit osta.",
    ),
    AssessmentQuestion(
        "et-r-b1-003",
        "reading",
        "B1",
        "„Jätke oma autod matka lõpp-punkti veski parklasse. Sealt viib meie buss teid "
        "hommikul kanuude juurde. Pärast sõitu olete jälle veski juures ega pea enam "
        "bussi ootama.“ Kuidas jõuavad osalejad matka lõpus oma autode juurde?",
        [
            "Nad lõpetavad kanuusõidu parkla kõrval.",
            "Nad sõidavad veskist bussiga tagasi kanuude juurde.",
            "Nad peavad mööda kallast alguspunkti kõndima.",
            "Nad aerutavad veskist veel ühe lõigu vastuvoolu.",
        ],
        "Nad lõpetavad kanuusõidu parkla kõrval.",
    ),
    AssessmentQuestion(
        "et-r-b1-004",
        "reading",
        "B1",
        "„Väike saal on neljapäeval viiest vaba, aga sinna ei mahu trummid. Suures "
        "saalis lõpeb tantsutund kell kuus. Pärast seda kulub põranda koristamiseks "
        "pool tundi. Mõlemad saalid on lahti kella kaheksani.“ Millal saab kogu bänd "
        "koos trummidega kõige varem proovi alustada?",
        ["Kell 17.00.", "Kell 17.30.", "Kell 18.00.", "Kell 18.30."],
        "Kell 18.30.",
    ),
    AssessmentQuestion(
        "et-r-b1-005",
        "reading",
        "B1",
        "„Saate alguses lubasin, et vastame kuulajate küsimustele otse-eetris. "
        "Esimene külaline rääkis aga nii haaravalt, et märkasin kella alles siis, "
        "kui uudisteni jäi minut. Lugesin veel ette aadressi, kuhu meile kirjutada.“ "
        "Miks andis saatejuht kuulajatele aadressi?",
        [
            "Ta soovis enne intervjuud külalisele küsimusi koguda.",
            "Ta tahtis saata kuulajatele järgmise saate salvestise.",
            "Ta otsis uudiste järel stuudiosse uut külalist.",
            "Ta pakkus võimalust küsida kirjalikult, sest saateaeg oli lõppemas.",
        ],
        "Ta pakkus võimalust küsida kirjalikult, sest saateaeg oli lõppemas.",
    ),
    AssessmentQuestion(
        "et-r-b1-006",
        "reading",
        "B1",
        "„Ratta ülevaatus maksab 15 eurot. Kui tellite paranduse meilt, arvestame "
        "ülevaatuse eest juba makstud summa remondi hinnast maha.“ Jüri maksis eile "
        "ülevaatuse eest. Täna võttis ta vastu sama töökoja 60-eurose remondipakkumise. "
        "Kui palju peab ta rattale järele minnes veel maksma?",
        ["45 eurot.", "60 eurot.", "75 eurot.", "15 eurot."],
        "45 eurot.",
    ),
    AssessmentQuestion(
        "et-r-b1-007",
        "reading",
        "B1",
        "„Palun jätke neljapäeva hommikul väravaesine vabaks. Veoauto peab saama "
        "hoovi tagumisse nurka sõita. Vanad kapid pange juba kolmapäeva õhtul kuuri "
        "kõrvale, mitte värava juurde.“ Mida peaks tegema elanik, kes soovib vanast "
        "kapist lahti saada?",
        [
            "Tõstma kapi neljapäeva hommikuks värava ette.",
            "Viima kapi äraveole eelneval õhtul kuuri kõrvale.",
            "Jätma kapi neljapäeva õhtuni oma korterisse.",
            "Tõstma kapi kolmapäeva õhtul kuuri sisse.",
        ],
        "Viima kapi äraveole eelneval õhtul kuuri kõrvale.",
    ),
    AssessmentQuestion(
        "et-r-b1-008",
        "reading",
        "B1",
        "„Hoovipäeva kontsert toimub ka vihmaga. Sel juhul kolime keldrisaali, kuhu "
        "mahub vaid kolmkümmend inimest. Eelis on neil, kes on oma tulekust ette teatanud. "
        "Õues mahume kõik kuulama.“ Liina pole end kirja pannud. Milleks ta peaks "
        "vihmase ilmaga valmis olema?",
        [
            "Kontsert algab siis järgmisel päeval õues.",
            "Ta peab saali pääsemiseks ise tooli kaasa võtma.",
            "Talle ei pruugi saalis enam kohta jätkuda.",
            "Ta saab koha enne neid, kes oma tulekust varem teatasid.",
        ],
        "Talle ei pruugi saalis enam kohta jätkuda.",
    ),
]
