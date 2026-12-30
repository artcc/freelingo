"""Standard Estonian C1 grammar for reporting, interaction and mediation."""

from app.data._types import GrammarExample, GrammarMistake, GrammarTopic

C1_GRAMMAR_TOPICS: list[GrammarTopic] = [
    GrammarTopic(
        "et-quotative-past-c1",
        "Aeg ja eitus teate vahendamisel: polevat näinud või ei öelnud, et nägi",
        "C1",
        "Teabe päritolu",
        "Erista eitavat teadet sellest, et allikas jättis midagi üldse ütlemata.",
        "„Valvur polevat ilvest näinud“ vahendab eitavat väidet. „Valvur ei öelnud, "
        "et ta ilvest nägi“ kirjeldab üksnes vestlust ega välista kohtumist loomaga. "
        "Kui jutt läheb praeguselt olukorralt varasemale, vaheta ka kaudse kõneviisi "
        "ajavormi: „ei nägevat“ asemel „polevat näinud“.",
        structure="ei nägevat → polevat näinud; ei öelnud, et nägi ≠ ütles, et ei näinud",
        rules=[
            "Eitavas minevikuvormis on „polevat“ ja „ei olevat“ mõlemad võimalikud.",
            "Kontrolli, kas allikas eitas juhtumit või jättis selle lihtsalt mainimata.",
        ],
        examples=[
            GrammarExample(
                "Ilves liikuvat nüüd jõe ääres, aga eile olevat ta käinud keset linna.",
                note="Mõlemad tähelepanekud pärinevad kelleltki teiselt.",
            ),
            GrammarExample(
                "Koerad polevat tol ööl haukunud. Kassi kohta ei öelnud naaber sõnagi.",
                note="Koerte kohta on meil teade, kassi käitumise kohta teavet pole.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Valvur ei maininud jälgi. Järelikult polevat ta neid näinud.",
                "Valvur ei maininud jälgi. Ma ei tea, kas ta neid nägi.",
                "Mainimata jätmine ei anna alust omistada valvurile eitavat väidet.",
            ),
        ],
        related=["et-impersonal-quotative-c1", "et-inference-c1"],
    ),
    GrammarTopic(
        "et-impersonal-quotative-c1",
        "Umbisikuline kaudne kõneviis: otsitavat ja olevat leitud",
        "C1",
        "Teabe päritolu",
        "Vahenda teadet, kui tegija on teadmata või jääb tagaplaanile.",
        "Lauses „Jälgi otsitavat veel“ on korraga näha kaks asja: kõneleja annab edasi "
        "kuuldut ja otsijaid ei nimetata. Varasema tegevuse puhul kasuta ühendit "
        "„olevat otsitud“. Kui tegija on oluline ja teada, võid valida isikulise vormi.",
        structure="otsitakse → otsitavat; on leitud → olevat leitud; polevat leitud",
        rules=[
            "Võrdle olevikuvorme „vaadatakse“ ja „vaadatavat“, „käiakse“ ja „käidavat“.",
            "Minevikus erista tegijat ja tegevuse objekti: „olevat leidnud“ ja „olevat leitud“.",
        ],
        examples=[
            GrammarExample("Jõe äärde paigaldatavat praegu veel üht rajakaamerat."),
            GrammarExample(
                "Põõsa alt olevat leitud karvatutt, aga proovi polevat veel uuritud.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Pargi servast olevat leidnud kaks käpajälge.",
                "Pargi servast olevat leitud kaks käpajälge.",
                "Kui sa ei nimeta leidjat ja tahad kasutada umbisikulist vormi, vali „leitud“.",
            ),
        ],
        related=["et-quotative-past-c1", "et-nominalisation-roles-c1"],
    ),
    GrammarTopic(
        "et-inference-c1",
        "Kuuldu ja oma järeldus: kuuldavasti, jälgede järgi, küllap",
        "C1",
        "Teabe päritolu",
        "Erista teiste väiteid sellest, mida sa ise tõendite põhjal arvad.",
        "„Kuuldavasti“ juhatab sisse teistelt saadud teabe. „Jälgede järgi otsustades“ "
        "nimetab järelduse aluse. „Küllap“ annab märku, et pead seletust tõenäoliseks, "
        "kuid ei ütle iseenesest, kust sa teabe said.",
        structure="kuuldavasti …; mille järgi otsustades …; küllap + öeldis + alus",
        rules=[
            "Kasuta tagasõna „järgi“ ees omastavat käänet: „pildi järgi“, „andmete järgi“.",
            "Kui lähed vahendatud teatelt üle oma oletusele, märgi vaatepunkti muutus sõnadega.",
        ],
        examples=[
            GrammarExample("Kuuldavasti käis ilves ka kooli juures. Ise nägin seal ainult jälgi."),
            GrammarExample(
                "Jälgede sügavuse järgi otsustades oli loom raske. Küllap oli see põder."
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Käitumist järgi otsustades on loom inimestega harjunud.",
                "Käitumise järgi otsustades on loom inimestega harjunud.",
                "Siin vastab „käitumise“ küsimusele „mille järgi?“.",
            ),
        ],
        related=["et-quotative-past-c1", "et-narrative-perspective-c1"],
    ),
    GrammarTopic(
        "et-polite-address-c1",
        "Teietamine, sinatamine ja tingivas kõneviisis palve",
        "C1",
        "Suhtlusregister",
        "Kohanda pöördumist vastavalt sellele, kellele ja mis asjus kirjutad.",
        "Ühe inimese poole pöördudes võid kirjas austuse märgiks kirjutada „Teie“ "
        "suure algustähega. Mitmele inimesele kirjutades on tavapärane „teie“. "
        "Pikem tingiva kõneviisi vorm „saaksite“ näitab isikut, lühem „saaks“ võib "
        "koos asesõnaga täita sama ülesannet.",
        structure="kas Te saaksite …? / kas te saaks …? / kas sa saaksid …?",
        rules=[
            "Teietades kasuta pöördelõpuga vormis mitmuse teist pööret ka ühe inimese puhul.",
            "Kirja alguses jäta tervituse ja nime vahele koma: „Tere, proua Kask!“.",
        ],
        examples=[
            GrammarExample("Kas Te saaksite täpsustada, milline plaan tuleb taotlusele lisada?"),
            GrammarExample("Kuule, kas sa heidaksid enne saatmist mu kirjale pilgu peale?"),
        ],
        common_mistakes=[
            GrammarMistake(
                "Kas Te oleksid nõus meie aeda vaatama tulema?",
                "Kas Te oleksite nõus meie aeda vaatama tulema?",
                "„Oleksid“ sobib sinatamisel, teietamisel on pikem vorm „oleksite“.",
            ),
        ],
        related=["et-official-clauses-c1", "et-conditional-offer-c1"],
    ),
    GrammarTopic(
        "et-nominalisation-roles-c1",
        "Tegusõnast tuletatud nimisõna ja omastava käände kaks rolli",
        "C1",
        "Ametikeel",
        "Selgita tegusõna abil, kes kellele midagi teeb.",
        "Ühendis „komisjoni kogunemine“ nimetab omastavas käändes sõna tegijat. "
        "Ühendis „komisjoni moodustamine“ on komisjon aga see, mis luuakse. "
        "Kui mitu omastavat satuvad kõrvuti, otsi tekstist tegija ja sõnasta tegevus "
        "pöördelise tegusõnaga.",
        structure="komisjoni kogunemine → komisjon koguneb; komisjoni loomine → kes loob komisjoni?",
        rules=[
            "Taasta esmalt mine-lõpulise nimisõna aluseks olev tegusõna.",
            "Säilita saaja kääne: „linnale esitamine“ tähendab, et dokument esitatakse linnale.",
        ],
        examples=[
            GrammarExample(
                "Ühistu ülesanne on taotluse esitamine linnale.",
                note="Ühistu peab esitama linnale taotluse.",
            ),
            GrammarExample(
                "Enne juhatuse kogunemist tuleb läbi lugeda aia kasutamise kord.",
                note="Kord tuleb läbi lugeda enne seda, kui juhatus koguneb.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Taotleja teavitamine on linna ülesanne. Taotleja peab linnale teatama.",
                "Taotleja teavitamine on linna ülesanne. Linn peab taotlejale teatama.",
                "Esimene ümbersõnastus vahetab teate saatja ja saaja ära.",
            ),
        ],
        related=["et-official-clauses-c1", "et-impersonal-quotative-c1"],
    ),
    GrammarTopic(
        "et-official-clauses-c1",
        "Ametijuhise lahtikirjutamine: esitamisel, esitamiseks, pärast esitamist",
        "C1",
        "Ametikeel",
        "Muuda lühike nõue juhiseks, millest selguvad toimingu aeg ja eesmärk.",
        "Alalütlev „esitamisel“ võib osutada ajale või tingimusele. Saav kääne "
        "„esitamiseks“ näitab siin eesmärki. „Pärast esitamist“ tähendab, et eelmine "
        "toiming on juba tehtud. Vali kõrvallause sidend tähenduse järgi.",
        structure="esitamisel → kui esitad; esitamiseks → selleks et esitada",
        rules=[
            "Eessõna „pärast“ järel kasuta osastavat: „pärast taotluse esitamist“.",
            "Kui juhises on tähtaeg, nimeta sündmus, millest alates seda arvestatakse.",
        ],
        examples=[
            GrammarExample(
                "Puuduste ilmnemisel võtame ühendust. Kui leiame puudusi, võtame teiega ühendust."
            ),
            GrammarExample(
                "Taotluse muutmiseks logi sisse. Pärast muutmist allkirjasta taotlus uuesti."
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Pärast lepingu sõlmimine saab ühistu võtme.",
                "Pärast lepingu sõlmimist saab ühistu võtme.",
                "Aega väljendav eessõna „pärast“ nõuab siin osastavat käänet.",
            ),
        ],
        related=["et-nominalisation-roles-c1", "et-necessary-condition-c1"],
    ),
    GrammarTopic(
        "et-conditional-offer-c1",
        "Pakkumine ja lubadus: võiksime, oleksime valmis, võtame enda kanda",
        "C1",
        "Läbirääkimised",
        "Näita, kas pakud võimalust arutamiseks või võtad endale kohustuse.",
        "„Võiksime“ avab arutelu. „Oleksime valmis“ väljendab valmisolekut, sageli "
        "vastutasu oodates. Kui tingimused on läbi räägitud, sobib kindlas kõneviisis "
        "„võtame enda kanda“ kokkuleppe kinnitamiseks.",
        structure="võiksime + da-tegevusnimi; oleksime valmis + ma-tegevusnimi; kui …, siis …",
        rules=[
            "Ütle „võiksime maksta“, aga „oleksime valmis maksma“.",
            "Kui pakud vahetust, nimeta kummagi poole ülesanne eraldi.",
        ],
        examples=[
            GrammarExample("Võiksime pressi ise ära tuua. Kas see teeks rendi odavamaks?"),
            GrammarExample("Kui teie annate voolikud kaasa, võtame puhastamise enda kanda."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Oleksime valmis vedu korraldada.",
                "Oleksime valmis vedu korraldama.",
                "Ühendi „valmis olema“ juurde kuulub siin ma-tegevusnimi.",
            ),
        ],
        related=["et-polite-address-c1", "et-necessary-condition-c1"],
    ),
    GrammarTopic(
        "et-necessary-condition-c1",
        "Vajalik ja piisav tingimus: ainult siis, kui; piisab sellest, kui",
        "C1",
        "Läbirääkimised",
        "Tee kindlaks, mida nõude täitmine tagab ja mida tuleb veel uurida.",
        "„Ainult siis, kui“ nimetab eelduse, mille puudumisel kokkulepe ei kehti. "
        "Muid eeldusi võib olla veel. „Piisab sellest, kui“ ütleb, et nimetatud sammust "
        "on kindla tulemuse saavutamiseks küllalt.",
        structure="… ainult siis, kui …; … jaoks piisab sellest, kui …",
        rules=[
            "Sõnasta vajalik tingimus kontrolliks ümber kujul „ilma selleta ei saa …“.",
            "Pööra tähelepanu sellele, kas jutt käib päringust, broneeringust või üleandmisest.",
        ],
        examples=[
            GrammarExample("Saate pressi kätte ainult siis, kui leping on allkirjastatud."),
            GrammarExample(
                "Hinnapakkumise saamiseks piisab sellest, kui ütlete koguse ja asukoha."
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Tagatis on rendi eeltingimus. Järelikult tagab selle tasumine rendi.",
                "Tagatis on rendi eeltingimus. Järelikult ei saa ilma tagatiseta rentida.",
                "Esimene järeldus jätab võimalike lisanõuetega arvestamata.",
            ),
        ],
        related=["et-conditional-offer-c1", "et-exception-clauses-c1"],
    ),
    GrammarTopic(
        "et-exception-clauses-c1",
        "Erandi sõnastamine: välja arvatud juhul, kui; kui just ei",
        "C1",
        "Läbirääkimised",
        "Täpsusta, mis juhul võib kokkulepitud korrast kõrvale kalduda.",
        "Ühend „kui just ei“ toob esile asjaolu, mis võib tavapärase käigu katkestada. "
        "„Tuleme, kui just tormi ei tõuse“ tähendab, et tulekut võib takistada torm. "
        "Lepingus saad sama erandi esitada jaatava kui-lausega.",
        structure="…, kui just … ei …; …, välja arvatud juhul, kui …",
        rules=[
            "Üleminekul ühelt tarindilt teisele kontrolli, kas eitus on veel vajalik.",
            "Seo erand just selle kohustusega, mille täitmisest pooled võivad loobuda.",
        ],
        examples=[
            GrammarExample("Maksame esmaspäeval, kui just pank ülekannet kinni ei pea."),
            GrammarExample(
                "Rentnik tasub veo eest, välja arvatud juhul, kui vedu jääb rendileandja süül ära."
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Tuleme reedel, välja arvatud juhul, kui press katki ei lähe.",
                "Tuleme reedel, välja arvatud juhul, kui press katki läheb.",
                "Kui tulekut takistab rike, peab erand nimetama just rikke tekkimist.",
            ),
        ],
        related=["et-necessary-condition-c1", "et-modal-scope-c1"],
    ),
    GrammarTopic(
        "et-discourse-particles-c1",
        "Ühine teadmine ja ootus: ju ja ometi",
        "C1",
        "Suhtluspartiklid",
        "Tunne ära, kas kõneleja rahustab, meenutab või väljendab kärsitust.",
        "Sõnaga „ju“ võib rääkija toetuda millelegi, mida ta peab mõlemale teadaolevaks. "
        "„Ometi“ võib osutada täitumata ootusele või anda palvele hoogu juurde. Sama "
        "sõnastus võib eri hääletooniga mõjuda kas julgustuse või etteheitena.",
        structure="meil on ju …; sa ju tead …; ütle ometi …",
        rules=[
            "Vaata, millisele eelmisele väitele „ju“ või „ometi“ vastab.",
            "Ära eralda sõna „ju“ komadega, kui see kuulub lause sisse.",
        ],
        examples=[
            GrammarExample("„Nüüd jääme küll hätta.“ – „Meil on ju teine käru veel, ära muretse.“"),
            GrammarExample("Pane ometi kindad kätte! Alles eile said sa ju pinnu sõrme."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Ma, ju, ütlesin, et värav on lahti.",
                "Ma ju ütlesin, et värav on lahti.",
                "„Ju“ rõhutab meeldetuletust ega ole siin omaette kiil.",
            ),
        ],
        related=["et-ega-eks-c1", "et-emphatic-clitics-c1"],
    ),
    GrammarTopic(
        "et-ega-eks-c1",
        "Ettevaatlik küsimus ja kinnituse otsimine: ega ja eks",
        "C1",
        "Suhtluspartiklid",
        "Kontrolli oma oletust nii, et kaaslasel oleks lihtne seda parandada.",
        "Küsimuses „Ega sul kiire ole?“ arvestab küsija võimalusega, et teisel on kiire. "
        "„Eks ole?“ kutsub sagedamini öelduga nõustuma. Kui pakud teisele valikut, "
        "võib neutraalne kas-küsimus jätta talle rohkem otsustusruumi.",
        structure="ega … ole? / ega … ei ole?; …, eks ole?",
        rules=[
            "Ega-küsimuses on tavalised nii „ega sa pahanda?“ kui ka „ega sa ei pahanda?“.",
            "Eralda lause lõpus kinnitust otsiv „eks ole“ komaga.",
        ],
        examples=[
            GrammarExample("Ega sulle tüli tee, kui ma su käru veel korraks laenan?"),
            GrammarExample("Me pidime ju enne lõunat ploomid ära korjama, eks ole?"),
        ],
        common_mistakes=[
            GrammarMistake(
                "Ega sa pahandad, kui ma natuke hiljem tulen?",
                "Ega sa pahanda, kui ma natuke hiljem tulen?",
                "Selles ega-küsimuses kasuta sama verbivormi nagu ühendis „ei pahanda“.",
            ),
        ],
        related=["et-discourse-particles-c1", "et-polite-address-c1"],
    ),
    GrammarTopic(
        "et-emphatic-clitics-c1",
        "Ootuse täitumine või luhtumine: tuligi ja ei tulnudki",
        "C1",
        "Suhtluspartiklid",
        "Näita tegusõna rõhutades, kuidas tegelik tulemus suhestub varasema ootusega.",
        "„Mari tuligi“ võib kinnitada, et oodatud või kaheldav tulek sai tõesti teoks. "
        "„Mari ei tulnudki“ ütleb sageli, et oodatud tulek jäi ära. Võrdle seda lausega "
        "„Mari ei ole veel tulnud“, mis jätab hilisema tuleku selgemini lahtiseks.",
        structure="tuli + gi → tuligi; ei tulnud + ki → ei tulnudki; läks + ki → läkski",
        rules=[
            "Liida „-gi“ või „-ki“ valmis verbivormile: „ütleski“, „ongi“, „ei saanudki“.",
            "Kasuta eelnevat lauset, et näidata, millist tulemust oodati.",
        ],
        examples=[
            GrammarExample("Ootasime õhtuni, aga lubatud abiväge ei tulnudki."),
            GrammarExample("Kartsin, et sadu sunnib meid lõpetama, ja nii juhtuski."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Vihma ei hakanudgi sadama.",
                "Vihma ei hakanudki sadama.",
                "Nud-kesksõna lõpus oleva d järel kirjutame „-ki“.",
            ),
        ],
        related=["et-discourse-particles-c1", "et-focus-particles-c1"],
    ),
    GrammarTopic(
        "et-modal-scope-c1",
        "Kohustuse puudumine ja keeld: ei pea, ei tohi",
        "C1",
        "Eituse mõjuala",
        "Selgita, kas inimest vabastatakse kohustusest või piiratakse tema tegevust.",
        "„Ei pea“ tähendab siinses juhises, et kohustus puudub. „Ei tohi“ väljendab "
        "keeldu. „Ei saa“ võib viidata tegelikule takistusele, aga ka korraldaja "
        "keeldumisele. Vaidluse korral täpsusta põhjust.",
        structure="ei pea + ma-tegevusnimi; ei tohi / ei saa + da-tegevusnimi",
        rules=[
            "Vali „ei pea maksma“ ja „ei tohi maksta“ vastavalt reegli sisule.",
            "Täpsusta takistust: „Kaardiga ei saa maksta, sest terminal on rikkis.“",
        ],
        examples=[
            GrammarExample("Oma lauda ei pea kaasa võtma, kuid vahekäiku ei tohi lauda panna."),
            GrammarExample("Täna ei saa laadaplatsile sõita, sest sillal vahetatakse laudu."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Müüjad ei pea oma telki kaasa võtta.",
                "Müüjad ei pea oma telki kaasa võtma.",
                "Kohustust väljendav „pidama“ nõuab ma-tegevusnime ka eituses.",
            ),
        ],
        related=["et-quantified-negation-c1", "et-exception-clauses-c1"],
    ),
    GrammarTopic(
        "et-quantified-negation-c1",
        "Kaks osalist: mõlemad, üks kahest ja kumbki ei",
        "C1",
        "Eituse mõjuala",
        "Anna täpselt edasi, kumba kahest osalisest väide puudutab.",
        "Kui tahad öelda, et kahest müüjast ei vastanud keegi, sobib „kumbki ei vastanud“. "
        "Kui vastas täpselt üks, ütle „vastas ainult üks kahest“. Sõnastus „mõlemad "
        "ei vastanud“ võib jätta lahtiseks, kas vastus jäi saamata ühelt või mõlemalt.",
        structure="mõlemad müüjad vastasid; vastas üks kahest; kumbki müüja ei vastanud",
        rules=[
            "Sõna „kumbki“ järel on nimisõna ainsuses, sõna „mõlemad“ järel mitmuses.",
            "Kasuta vormi „kummaltki“, kui räägid sellest, kellelt sa vastust ei saanud.",
        ],
        examples=[
            GrammarExample("Mõlemad said kutse, aga kohale tuli ainult üks kahest peremehest."),
            GrammarExample("Kummaltki naabrilt ei tulnud vastuväiteid."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Kumbki kauplejad ei küsinud raha tagasi.",
                "Kumbki kaupleja ei küsinud raha tagasi.",
                "Kahe kaupleja kohta käib siin ainsuslik ühend „kumbki kaupleja“.",
            ),
        ],
        related=["et-modal-scope-c1", "et-focus-particles-c1"],
    ),
    GrammarTopic(
        "et-focus-particles-c1",
        "Piirang ja ootus: ainult, isegi ja alles",
        "C1",
        "Fookus",
        "Täpsusta sõnajärje abil, keda või mida piirang puudutab.",
        "„Ainult“ välistab teised võimalused, „isegi“ hõlmab ka vähe oodatud juhtumi. "
        "Ajaväljendi ees annab „alles“ sageli mõista, et miski juhtus oodatust hiljem. "
        "Kõnes aitab rõhk, kirjalikus teates on tähtis sõna asukoht.",
        structure="ainult + piiratud valik; isegi + ootamatu juhtum; alles + ajahetk",
        rules=[
            "Aseta „ainult“ vahetult selle sõna või sõnarühma ette, mida soovid esile tõsta.",
            "Erista „juba kell kuus“ ja „alles kell kuus“: kellaaeg on sama, ootus erineb.",
        ],
        examples=[
            GrammarExample(
                "Ainult talunikud müüvad siin mett. Talunikud müüvad siin ainult mett.",
                note="Esimene lause piirab müüjate ringi, teine talunike kaubavalikut.",
            ),
            GrammarExample("Isegi korraldajad said uuest asukohast teada alles avamispäeval."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Ainult liikmed saavad soodustust laupäeval.",
                "Liikmed saavad soodustust ainult laupäeval.",
                "Kui soovid piirata soodustuse aega, tõsta esile nädalapäev.",
            ),
        ],
        related=["et-emphatic-clitics-c1", "et-quantified-negation-c1"],
    ),
    GrammarTopic(
        "et-narrative-perspective-c1",
        "Tagasivaade ja vaatepunkt: selleks ajaks, toona, tagantjärele",
        "C1",
        "Jutustamine",
        "Seo varasem sündmus jutustuse põhiliiniga ja erista sellest hilisem hinnang.",
        "Enneminevik viib lugeja juba mainitud minevikuhetkest veel kaugemale tagasi. "
        "„Toona“ aitab taastada tolle hetke vaatepunkti, „tagantjärele“ jätab ruumi "
        "hilisemale teadmisele. Nii ei pea loo tegelane teadma kõike, mida teab jutustaja.",
        structure="kui …, oli … juba …; toona arvasin …; tagantjärele mõistan …",
        rules=[
            "Anna väljendile „selleks ajaks“ selge ajaline pidepunkt.",
            "Pärast kõrvalepõiget korda vajaduse korral pooleli jäänud tegevust või kohta.",
        ],
        examples=[
            GrammarExample("Kui vanaisa aeda jõudsin, oli ta vana õunapuu juba maha saaginud."),
            GrammarExample(
                "Toona pidasin oksa väärtusetuks. Tagantjärele mõistan, miks ta selle alles hoidis."
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Kui kohale jõudsin, oli torm juba puud murdis.",
                "Kui kohale jõudsin, oli torm juba puud murdnud.",
                "Enneminevikus järgneb abiverbile nud-kesksõna, mitte teine pöördeline vorm.",
            ),
        ],
        related=["et-narrative-interruption-c1", "et-inference-c1"],
    ),
    GrammarTopic(
        "et-narrative-interruption-c1",
        "Pooleliolev ja äsja lõppenud tegevus: olin just minemas või olin just läinud",
        "C1",
        "Jutustamine",
        "Näita, kas teine sündmus tabas sind tegevuse keskel või vahetult pärast seda.",
        "„Olin just lahkumas“ viib kuulaja hetke, mil lahkumine oli kohe algamas või "
        "parajasti käsil. „Olin just lahkunud“ paigutab sama hetke pärast lahkumist. "
        "Kui-lausega saad lisada sündmuse, mis senist plaani muutis.",
        structure="olin just + mas-vorm, kui …; olin just + nud-kesksõna, kui …",
        rules=[
            "Ära järelda vormist „oli minemas“, et inimene jõudiski kohale.",
            "Erista eelnevat ja järgnevat tegevust: „olin sulgemas“ ja „olin sulgenud“.",
        ],
        examples=[
            GrammarExample("Olin just kuuri ust sulgemas, kui märkasin läve all vana silti."),
            GrammarExample("Olin just kuuri ukse sulgenud, kui seest kostis kolks."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Olin just aeda minema, kui tädi helistas.",
                "Olin just aeda minemas, kui tädi helistas.",
                "Kohe algavat tegevust väljendab siin tegusõna „olema“ koos mas-vormiga.",
            ),
        ],
        related=["et-narrative-perspective-c1", "et-near-miss-c1"],
    ),
    GrammarTopic(
        "et-near-miss-c1",
        "Peaaegu juhtunud sündmus: pidin äärepealt, vähe puudus",
        "C1",
        "Jutustamine",
        "Erista napilt välditud sündmust kohustusest ja tegelikust tulemusest.",
        "„Pidin oksa lõikama“ võib väljendada kohustust või plaani. „Pidin äärepealt "
        "oksa maha lõikama“ kirjeldab napilt välditud tegu. Ühend „vähe puudus, et“ "
        "juhatab samas tähenduses sageli sisse tingivas kõneviisis lause.",
        structure="pidin äärepealt + ma-tegevusnimi; vähe puudus, et oleksin + nud-kesksõna",
        rules=[
            "Nimeta sõna „äärepealt“ järel tegevus, mis peaaegu toimus.",
            "Lisa järgmises lauses, mis pöörde tõi või kuidas lugu lõppes.",
        ],
        examples=[
            GrammarExample(
                "Pidin äärepealt sildi minema viskama, aga õde märkas sellel aastaarvu."
            ),
            GrammarExample("Vähe puudus, et oleksime viimasest praamist maha jäänud."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Vähe puudus, et oleksin redelilt kukkusin.",
                "Vähe puudus, et oleksin redelilt kukkunud.",
                "Tingiva kõneviisi minevikus kasuta sõna „oleksin“ järel nud-kesksõna.",
            ),
        ],
        related=["et-narrative-interruption-c1", "et-conditional-offer-c1"],
    ),
    GrammarTopic(
        "et-reported-requests-c1",
        "Palve vahendamine: palus mul, palus, et ma, palus endale",
        "C1",
        "Vahendamine",
        "Säilita kõneleja vahetudes palve esitaja, täitja ja vastuse saaja.",
        "Lauses „Liis palus mul endale kirjutada“ võib saaja jääda segaseks. "
        "Kui Liis ütles „Kirjuta mulle“, saad mõtte edasi anda sõnadega „Liis palus, "
        "et ma talle kirjutaksin“. Mitme võimaliku saaja korral korda nime.",
        structure="palus mul + da-tegevusnimi; palus, et ma talle + tingiv kõneviis",
        rules=[
            "Võrdle „palus mul saata“ ja „palus mul mitte saata“ ning säilita palve sisu.",
            "Erista palve täitjat ja saajat: „mul“ näitab siin täitjat, „talle“ saajat.",
        ],
        examples=[
            GrammarExample("Mesinik palus mul talle uue värava asukohta näidata."),
            GrammarExample(
                "Ütlesin naabrile: „Palun saada mulle plaan.“ Palusin, et ta saadaks selle mulle."
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Naaber palus mul talle ülevaate saadaksin.",
                "Naaber palus mul talle ülevaate saata.",
                "Kasuta da-tegevusnime või vali teine tarind: „palus, et ma saadaksin“.",
            ),
        ],
        related=["et-nominalisation-roles-c1", "et-mediation-links-c1"],
    ),
    GrammarTopic(
        "et-thematic-contrast-c1",
        "Teema piiritlemine: mis puutub, mis puudutab, seevastu",
        "C1",
        "Vahendamine",
        "Kõrvuta seisukohti ühe küsimuse kaupa ja näita, kelle arvamust vahendad.",
        "Sarnase algusega väljendid „mis puutub“ ja „mis puudutab“ nõuavad eri käänet. "
        "Esimeses sobib „mis puutub tarudesse“, teises „mis puudutab tarusid“. "
        "Sõnaga „seevastu“ saad esile tuua teise poole erineva eelistuse.",
        structure="mis puutub millessegi, siis …; mis puudutab mida, siis …; teine pool seevastu …",
        rules=[
            "Tegusõna „puutuma“ nõuab selles väljendis sisseütlevat, „puudutama“ osastavat.",
            "Võrdle sama teemat mõlema poole vaatenurgast, enne kui liigud järgmise juurde.",
        ],
        examples=[
            GrammarExample("Mis puutub lennuavade suunda, siis selles oleme ühel meelel."),
            GrammarExample(
                "Mis puudutab hekki, siis naabrid soovivad sirelit, mesinikud seevastu pajusid."
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Mis puutub aia kõrgust, siis otsus on veel lahtine.",
                "Mis puutub aia kõrgusesse, siis otsus on veel lahtine.",
                "Osastav „kõrgust“ sobiks alguse „mis puudutab“ järele.",
            ),
        ],
        related=["et-reported-requests-c1", "et-mediation-links-c1"],
    ),
    GrammarTopic(
        "et-mediation-links-c1",
        "Protokolli täpsus: otsustati teha või otsustati uurida, kas teha",
        "C1",
        "Vahendamine",
        "Erista otsust, uurimisülesannet ja veel lahtist küsimust.",
        "„Otsustati tarud ümber tõsta“ kinnitab tegevuse valikut. „Otsustati uurida, "
        "kas tarud ümber tõsta“ kinnitab üksnes uurimisülesannet. Kui osalised on "
        "tegevuses kokku leppinud, võib veel lahtise üksikasja nimetada küsisõnaga.",
        structure="otsustati + da-tegevusnimi; lepiti kokku, et …; lahtiseks jäi, kes / kas …",
        rules=[
            "Pane kõrvallause ette koma ka kaudses küsimuses „uurime, kas …“.",
            "Kui lause tervikuna teatab otsusest, lõpeta see punktiga.",
        ],
        examples=[
            GrammarExample(
                "Lepiti kokku, et enne juunit uuritakse, kas kuuri taga on piisavalt ruumi."
            ),
            GrammarExample("Tarud tõstetakse ümber. Lahtiseks jäi, kes veab kohale uued alused."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Juhatus selgitab välja kas naabrid on nõus?",
                "Juhatus selgitab välja, kas naabrid on nõus.",
                "Protokoll teatab juhatuse ülesandest. Küsimus on selle teate sees.",
            ),
        ],
        related=["et-thematic-contrast-c1", "et-necessary-condition-c1"],
    ),
]
