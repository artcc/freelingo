"""Estonian B2 grammar: unreal conditions, voice, connected speech and the quotative."""

from app.data._types import GrammarExample, GrammarMistake, GrammarTopic

B2_GRAMMAR_TOPICS: list[GrammarTopic] = [
    GrammarTopic(
        "et-past-counterfactual-b2",
        "Kui oleksime varem teele asunud …",
        "B2",
        "Tingiva kõneviisi minevik",
        "Kujutame ette, kuidas möödunud sündmus oleks võinud teisiti lõppeda.",
        "Jõudsime sadamasse liiga hilja. Lausega „Kui oleksime varem väljunud, "
        "oleksime laevale jõudnud“ muudame mõttes nii väljasõidu aega kui ka tulemust. "
        "Mõlemas osalauses vaatame tagasi juba möödunud võimalusele.",
        structure="kui oleksin + nud-kesksõna, oleksin + nud-kesksõna",
        rules=[
            "Isikut näitab abiverb: oleksin jõudnud, oleksime jõudnud. Võib öelda ka "
            "„ma oleks jõudnud“ ja „me oleks jõudnud“.",
            "Eituses kasutame kõigi isikute puhul kuju ei oleks või poleks.",
        ],
        examples=[
            GrammarExample("Kui sa oleksid mulle helistanud, oleksin su sadamast peale võtnud."),
            GrammarExample("Me poleks proovist ilma jäänud, kui oleksime varem ärganud."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Kui oleksime varem tulnud, oleksime laevale jõuda.",
                "Kui oleksime varem tulnud, oleksime laevale jõudnud.",
                "Ka tagajärge väljendavas osas on sõna oleksime järel vaja nud-kesksõna.",
            ),
        ],
        related=["et-mixed-conditions-b2", "et-abessive-condition-b2"],
    ),
    GrammarTopic(
        "et-mixed-conditions-b2",
        "Toonane valik ja praegune olukord",
        "B2",
        "Tingimuslaused",
        "Seostame minevikus tegemata jäänud sammu võimaliku tagajärjega olevikus.",
        "„Kui oleksin lapsena viiulit õppinud, mängiksin praegu ansamblis.“ "
        "Esimene pool räägib lapsepõlvest, teine aga sellest, milline võiks elu olla nüüd. "
        "Vormiga oleksin mänginud viiksime ka mängimise minevikku.",
        structure="kui oleksin siis … teinud, teeksin nüüd …",
        rules=[
            "Mineviku tingimust väljendame ühendiga oleksin õppinud või oleks õppinud.",
            "Praeguse tulemuse puhul kasutame tingiva kõneviisi olevikku: mängiksin, oskaksin.",
        ],
        examples=[
            GrammarExample("Kui oleksime eile saarele jõudnud, oleksime praegu juba laagris."),
            GrammarExample("Ma ei otsiks praegu öömaja, kui oleksin kevadel toa kinni pannud."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Kui oleksin eile harjutanud, ma nüüd ei eksiksin.",
                "Kui oleksin eile harjutanud, ei eksiks ma nüüd.",
                "Eitavas tingivas kõneviisis ei lisata isikulõppu: ma ei eksiks.",
            ),
        ],
        related=["et-past-counterfactual-b2", "et-hypothetical-concession-b2"],
    ),
    GrammarTopic(
        "et-abessive-condition-b2",
        "Ilma sinu abita poleks me hakkama saanud",
        "B2",
        "Tingimuslaused",
        "Nimetame lühidalt inimese või asja, millest tulemus sõltus.",
        "„Ilma juhendajata oleksime hätta jäänud“ tähendab sama mis „Kui meil poleks "
        "juhendajat olnud, oleksime hätta jäänud“. Sellise lausega saab ka tänada inimest, "
        "kelle panus osutus otsustavaks.",
        structure="(ilma) + nimisõna ilmaütlevas käändes + tingiv kõneviis",
        rules=[
            "Ilmaütleva käände lõpp on -ta ja sõna ilma võib ära jätta: ilma pillita, pillita.",
            "Ees olev omadussõna jääb omastavasse: ilma korraliku pillita.",
        ],
        examples=[
            GrammarExample("Ilma varupillita oleks meie etteaste ära jäänud."),
            GrammarExample("Sinu julgustuseta poleks ma lavale läinud."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Ilma hea õpetaja poleks ma seda lugu selgeks saanud.",
                "Ilma hea õpetajata poleks ma seda lugu selgeks saanud.",
                "Sõna ilma ei asenda käändelõppu. Lisame nimisõnale lõpu -ta.",
            ),
        ],
        related=["et-past-counterfactual-b2", "et-mixed-conditions-b2"],
    ),
    GrammarTopic(
        "et-impersonal-b2",
        "Siin parandatakse väikeseid kodumasinaid",
        "B2",
        "Umbisikuline tegumood",
        "Kirjeldame inimeste tegevust, kui pole tähtis või teada, kes täpselt tegutseb.",
        "„Töökojas parandatakse lampe“ ütleb, mida inimesed seal teevad. Tegija jääb "
        "nimetamata. Umbisikuliselt saame rääkida ka tegevusest, millel pole sihitist: "
        "„Pärast tööd istuti veel koos“.",
        structure="parandatakse / ei parandata · parandati / ei parandatud",
        rules=[
            "Jaatava oleviku vormid on näiteks tehakse, võetakse ja tuuakse.",
            "Eitavas lihtminevikus kasutame ei ja tud-kesksõna: ei tehtud, ei toodud.",
        ],
        examples=[
            GrammarExample("Kas siin teritatakse ka kääre?"),
            GrammarExample("Möödunud korral jootekolbi ei kasutatud."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Täna siin telefone ei parandatakse.",
                "Täna siin telefone ei parandata.",
                "Jaatavale vormile parandatakse vastab eitav vorm ei parandata.",
            ),
        ],
        related=["et-impersonal-object-b2", "et-state-passive-b2"],
    ),
    GrammarTopic(
        "et-impersonal-object-b2",
        "Kas parandati lampi või parandati lamp ära?",
        "B2",
        "Umbisikuline tegumood ja sihitis",
        "Sihitise kääne aitab eristada töö käiku ja saavutatud tulemust.",
        "„Hommikul parandati lampi“ jätab lahtiseks, kas lamp sai korda. „Hommikul "
        "parandati lamp ära“ annab teada, et töö jõudis lõpule. Umbisikulises lauses "
        "on selline täissihitis nimetavas käändes.",
        structure="parandati lampi · parandati lamp ära · lampi ei parandatud",
        rules=[
            "Võrdle täissihitist: meister vahetas juhtme välja → juhe vahetati välja.",
            "Eitavas lauses kasutame osasihitist ka siis, kui jutt käib tervest esemest.",
        ],
        examples=[
            GrammarExample("Raadiot uuriti pool tundi, aga riket ei leitud."),
            GrammarExample("Lõpuks vahetati katkine lüliti välja."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Töökojas vahetati katkise juhtme välja.",
                "Töökojas vahetati katkine juhe välja.",
                "Vormi „vahetati välja“ juures on täissihitis nimetavas: katkine juhe.",
            ),
        ],
        related=["et-impersonal-b2", "et-state-passive-b2"],
    ),
    GrammarTopic(
        "et-state-passive-b2",
        "Uksed suleti või uksed olid suletud?",
        "B2",
        "Umbisikuline tegumood ja seisundipassiiv",
        "Eristame tegevust ja selle tulemusena tekkinud seisundit.",
        "„Kell kuus suleti uksed“ kirjeldab kellegi tegevust. „Kell seitse olid uksed "
        "ikka veel suletud“ kirjeldab uste seisundit. Lause „Uksed on suletud“ võib "
        "olenevalt olukorrast teatada nii töö lõpetamisest kui ka praegusest seisundist.",
        structure="uksed suleti → uksed olid suletud · uks oli suletud",
        rules=[
            "Seisundipassiivis ühildub olema alusega arvus: aken oli kinni kaetud, aknad olid "
            "kinni kaetud.",
            "Umbisikulises lihtminevikus vorm arvu järgi ei muutu: suleti üks uks või mitu ust.",
        ],
        examples=[
            GrammarExample("Enne töö algust kaeti lauad paksu papiga."),
            GrammarExample("Kui külalised saabusid, olid lauad juba papiga kaetud."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Mõlemad tööruumid oli terve päeva suletud.",
                "Mõlemad tööruumid olid terve päeva suletud.",
                "Kirjeldame kahe ruumi seisundit, seega on öeldise pöördeline osa mitmuses.",
            ),
        ],
        related=["et-impersonal-b2", "et-past-participles-b2"],
    ),
    GrammarTopic(
        "et-present-participles-b2",
        "Niitev inimene ja niidetav ala",
        "B2",
        "Oleviku kesksõnad",
        "Tunneme ära, kes tegutseb ja millele tegevus on suunatud.",
        "„Heina niitev inimene“ on inimene, kes niidab heina. „Niidetav ala“ on ala, "
        "mida niidetakse või kavatsetakse niita. Täpsem aeg selgub ülejäänud lausest.",
        structure="niitma → niitev / niidetav · hooldama → hooldav / hooldatav",
        rules=[
            "Isikulise tegumoe v-kesksõna seob tegevuse tegijaga: pesitsev lind.",
            "Nii v- kui ka tav-kesksõna käändub nimisõna ees nagu omadussõna: "
            "pesitsevaid linde, hooldataval alal.",
        ],
        examples=[
            GrammarExample("Niidul pesitsevatele lindudele tuleb anda rahu."),
            GrammarExample("Sel suvel niidetavad alad on kaardil kollased."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Jälgisime rannas pesitsev linde.",
                "Jälgisime rannas pesitsevaid linde.",
                "Sõna linde on mitmuse osastavas ja sama vormi vajab pesitsev.",
            ),
        ],
        related=["et-past-participles-b2", "et-impersonal-b2"],
    ),
    GrammarTopic(
        "et-past-participles-b2",
        "Niidule tulnud talgulised ja niidult kogutud hein",
        "B2",
        "Mineviku kesksõnad",
        "Anname lühidalt edasi, mida keegi on teinud või mida millegagi on tehtud.",
        "„Aia parandanud rühm“ on rühm, kes aia parandas. „Rühma parandatud aed“ "
        "on aed, mille rühm parandas. Teises ühendis näitab omastavas käändes sõna "
        "„rühma“, kes töö tegi.",
        structure="töö lõpetanud inimesed · inimeste lõpetatud töö",
        rules=[
            "Nimisõna ees jäävad nud- ja tud-kesksõna tavaliselt muutumatuks ka mitmuses.",
            "Tegija võib tud-kesksõna ees olla omastavas: talguliste parandatud aed.",
        ],
        examples=[
            GrammarExample("Andsime varakult saabunud abilistele tööriistad kätte."),
            GrammarExample("Kõndisime mööda kohalike rajatud laudteed."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Vaatasime eile niidetuid alasid.",
                "Vaatasime eile niidetud alasid.",
                "Nimisõna alasid ees ei lisata kesksõnale niidetud käändelõppu.",
            ),
        ],
        related=["et-present-participles-b2", "et-state-passive-b2"],
    ),
    GrammarTopic(
        "et-des-clause-b2",
        "Mida märkasime niidul kõndides?",
        "B2",
        "Lauselühend",
        "Kirjeldame põhitegevusega samal ajal toimuvat tegevust des-vormi abil.",
        "„Mööda rada kõndides märkasime pesa“ tähendab, et meie kõndisime ja meie "
        "märkasime pesa. Kui kõndis hoopis giid ja pesa märkasime meie, saab erinevad "
        "tegijad selgelt välja tuua kui-lausega.",
        structure="kõndida → kõndides · tulla → tulles · teha → tehes",
        rules=[
            "Kui des-vormil pole omaette tegijat, seostame tegevuse enamasti põhilause tegijaga.",
            "Kui des-vorm on lühendi lõpus, ei ole lühendi järel tavaliselt koma: "
            "väravast sisse astudes nägin karja.",
        ],
        examples=[
            GrammarExample("Karjamaalt lahkudes pane värav enda järel kinni."),
            GrammarExample("Vaadates üle lahe, nägime eemal väikest paati."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Binokliga vaadates lendas lind minema.",
                "Kui ma binokliga vaatasin, lendas lind minema.",
                "Binoklit kasutasin mina. Nii on selge, kes vaatas ja kes lendas.",
            ),
        ],
        related=["et-present-participles-b2", "et-past-participles-b2"],
    ),
    GrammarTopic(
        "et-causal-argument-b2",
        "Põhjendus ja järeldus: sest ja seetõttu",
        "B2",
        "Põhjendamine",
        "Esitame valiku põhjuse või alustame asjaolust ja teeme selle põhjal järelduse.",
        "„Valin õhtuse rühma, sest töötan päeval“ algab otsusest. Sama mõtte saab "
        "esitada teises järjekorras: „Töötan päeval. Seetõttu valin õhtuse rühma.“ "
        "Teises variandis seob seetõttu otsuse eelmise lausega.",
        structure="otsus, sest põhjus · põhjus. Seetõttu + öeldis + alus …",
        rules=[
            "Sidesõna sest juhatab sisse põhjenduse ja selle ette käib koma.",
            "Kui väitlause algab sõnaga seetõttu, järgneb sellele tavaliselt pöördeline verb.",
        ],
        examples=[
            GrammarExample("Eelistan kontaktõpet, sest mul on kodus raske keskenduda."),
            GrammarExample("Meie tööpäev lõpeb hilja. Seetõttu sobib meile laupäevane kursus."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Kandideerin sügisel sest praegu pole mul aega.",
                "Kandideerin sügisel, sest praegu pole mul aega.",
                "Põhjust väljendav kõrvallause eraldatakse pealausest komaga.",
            ),
        ],
        related=["et-purpose-result-b2", "et-corrective-contrast-b2"],
    ),
    GrammarTopic(
        "et-purpose-result-b2",
        "Eesmärk ja tagajärg: et ja nii et",
        "B2",
        "Põhjendamine",
        "Teeme vahet soovitud muutusel ja tegelikul tulemusel.",
        "„Et kõik saaksid harjutada“ vastab küsimusele „Mis eesmärgil?“. "
        "Kui lisame pärast tegevuse kirjeldust „nii et kõik said harjutada“, "
        "kinnitame, et võimalus tõepoolest tekkis.",
        structure="…, et + tingiv kõneviis · …, nii et + kindel kõneviis",
        rules=[
            "Kui tegija on sama, saab eesmärki väljendada ka da-tegevusnimega: tulin, et õppida.",
            "Kui nii et juhatab tervikuna sisse tagajärje, paneme koma sõna nii ette.",
        ],
        examples=[
            GrammarExample("Koolitaja saatis näited varem, et saaksime küsimusi ette valmistada."),
            GrammarExample("Kaks osalejat loobusid, nii et sain siiski koha."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Tund jäi ära nii et jõudsin varasemale bussile.",
                "Tund jäi ära, nii et jõudsin varasemale bussile.",
                "Bussile jõudmine oli tagajärg. Koma tuleb ühendsidendi nii et ette.",
            ),
        ],
        related=["et-causal-argument-b2", "et-clause-reference-b2"],
    ),
    GrammarTopic(
        "et-corrective-contrast-b2",
        "Mitte õppemaksu, vaid sõidukulu",
        "B2",
        "Vastandamine",
        "Parandame arusaamatuse, näidates, millist väite osa tuleb muuta.",
        "„Mitte mina, vaid tööandja tasus arve“ täpsustab maksjat. „Tööandja tasus "
        "mitte kogu arve, vaid poole sellest“ täpsustab summat. Sõna mitte asukoht "
        "näitab, mida kõneleja parandab.",
        structure="mitte …, vaid … · ei …, vaid …",
        rules=[
            "Paneme mitte vahetult selle sõna või ühendi ette, mida vastandame.",
            "Kui mõlemad osad sõltuvad samast tegusõnast, arvestame mõlemas selle rektsiooni.",
        ],
        examples=[
            GrammarExample("Ma ei räägi õppemaksust, vaid sõidukulust."),
            GrammarExample("Praktika toimub mitte koolis, vaid ettevõttes."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Ma ei loobunud kursusest, vaid ainult üks tund.",
                "Ma ei loobunud kursusest, vaid ainult ühest tunnist.",
                "Loobuma nõuab seestütlevat käänet: millest? Kursusest, ühest tunnist.",
            ),
        ],
        related=["et-causal-argument-b2", "et-kull-kuid-b2"],
    ),
    GrammarTopic(
        "et-factual-concession-b2",
        "Kuigi tellimus kehtib, ei pääse ma lehte lugema",
        "B2",
        "Mööndus",
        "Kirjeldame tegelikku asjaolu, mille põhjal ootaks teistsugust tulemust.",
        "„Kuigi ma uuendasin rakendust, ei avane leht ikka veel“ kinnitab, et uuendus "
        "on tehtud. Sama olukorda saab kirjeldada nimisõna abil: „Uuendusest hoolimata "
        "ei avane leht ikka veel“.",
        structure="kuigi + osalause · millest? + hoolimata · vaatamata + millele?",
        rules=[
            "Kaassõna hoolimata käib seestütlevaga: tõrkest hoolimata.",
            "Kaassõna vaatamata juurde kuulub alaleütlev: vaatamata tõrkele.",
        ],
        examples=[
            GrammarExample("Kuigi arve on tasutud, küsib leht uuesti raha."),
            GrammarExample("Hinnatõusust hoolimata jäi enamik lugejaid lehele truuks."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Vaatamata hinnatõusust jätkan tellimust.",
                "Vaatamata hinnatõusule jätkan tellimust.",
                "Sobivad nii „vaatamata hinnatõusule“ kui ka „hinnatõusust hoolimata“.",
            ),
        ],
        related=["et-hypothetical-concession-b2", "et-kull-kuid-b2"],
    ),
    GrammarTopic(
        "et-hypothetical-concession-b2",
        "Isegi kui hind langeks …",
        "B2",
        "Mööndus",
        "Selgitame, miks võimalik muutus ei mõjutaks meie otsust.",
        "„Isegi kui hind langeks, ei telliks ma lehte uuesti“ ei ütle, et hind on "
        "langenud. Kõneleja kaalub üht võimalust ja annab teada, et tema otsus "
        "jääks ka sel juhul samaks.",
        structure="isegi kui … -ks, … ikkagi … · ka siis, kui …",
        rules=[
            "Tingiv kõneviis sobib oletusliku olukorra kirjeldamiseks mõlemas osalauses.",
            "Kui isegi kuulub sidendi kui juurde, ei pane me nende vahele koma.",
        ],
        examples=[
            GrammarExample("Isegi kui saaksin digilehe tasuta, loeksin pühapäeval paberlehte."),
            GrammarExample("Ma ei jagaks oma parooli isegi siis, kui sõber seda paluks."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Isegi, kui kuutasu kaoks, ei kasutaks ma seda rakendust.",
                "Isegi kui kuutasu kaoks, ei kasutaks ma seda rakendust.",
                "Siin algab möönev kõrvallause tervikuga isegi kui ja lõpeb sõna kaoks järel.",
            ),
        ],
        related=["et-factual-concession-b2", "et-mixed-conditions-b2"],
    ),
    GrammarTopic(
        "et-kull-kuid-b2",
        "Mugav küll, kuid kõigile ei sobi",
        "B2",
        "Mööndus ja vastuväide",
        "Tunnustame üht eelist ja lisame oma hinnangu jaoks olulise piirangu.",
        "Lauses „Rakendus on küll kiire, kuid kirja ei saa suurendada“ nõustub kõneleja "
        "väitega kiiruse kohta. Teises pooles selgitab ta, mis kasutamist ikkagi takistab. "
        "Vestluses sobib sõna „kuid“ asemele ka „aga“.",
        structure="… küll …, kuid … · … küll …, aga …",
        rules=[
            "Paigutame sõna küll selle väite juurde, millega nõustume.",
            "Kui „kuid“ või „aga“ alustab vastandavat osalauset, käib selle ees koma.",
        ],
        examples=[
            GrammarExample("Digileht on küll odavam, kuid paberlehte saab terve pere lugeda."),
            GrammarExample("Sisse ma küll sain, aga eilset numbrit ei leia ma kusagilt."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Tekst on küll selge kuid pildid on udused.",
                "Tekst on küll selge, kuid pildid on udused.",
                "Kaks vastandatud osalauset eraldame sõna kuid ees komaga.",
            ),
        ],
        related=["et-factual-concession-b2", "et-corrective-contrast-b2"],
    ),
    GrammarTopic(
        "et-clause-reference-b2",
        "Mis, mida ja millele terve väite järel",
        "B2",
        "Teksti sidusus",
        "Viitame eelmises osalauses kirjeldatud sündmusele tervikuna.",
        "„Arve vähenes, mis üllatas meid“ tähendab, et üllatav oli arve vähenemine. "
        "Lauses „Arve, mille eile saime, oli väiksem“ täpsustab kõrvallause seevastu, "
        "millisest arvest jutt käib.",
        structure="…, mis meid üllatas · …, mida me ei oodanud · …, millele me lootsime",
        rules=[
            "Asesõna kääne sõltub selle ülesandest järgnevas osalauses.",
            "Võime mõtte kaheks lauseks jagada: „Seda me ei oodanud“ vastab kujule "
            "„mida me ei oodanud“.",
        ],
        examples=[
            GrammarExample("Elektri hind langes, millele olime juba mitu kuud lootnud."),
            GrammarExample("Kulu suurenes ka suvel, mida juhatus ei osanud ette näha."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Arve vähenes poole võrra, millest me ei osanud oodata.",
                "Arve vähenes poole võrra, mida me ei osanud oodata.",
                "Mida me ei osanud oodata? Eitavas lauses on ootama sihitis osastavas.",
            ),
        ],
        related=["et-parallel-contrast-b2", "et-modal-inference-b2"],
    ),
    GrammarTopic(
        "et-parallel-contrast-b2",
        "Samal ajal kui: ajasuhe või vastandus?",
        "B2",
        "Teksti sidusus",
        "Võrdleme kaht näitajat või kirjeldame samal ajal toimuvat.",
        "„Samal ajal kui tehnik töötas, ootasin mina väljas“ kirjeldab sama ajavahemikku. "
        "Kui võrdleme kahe maja tarbimist, võib samal ajal kui tõsta esile hoopis erinevuse. "
        "Sel juhul sobib selle asemele sageli aga.",
        structure="samal ajal kui …, … · ühes …, teises aga …",
        rules=[
            "Tervikliku sidendi samal ajal kui sisse me koma ei pane.",
            "Võrdluses võib korduva öeldise ära jätta, kui see on esimesest osast selge.",
        ],
        examples=[
            GrammarExample("Samal ajal kui mina näitu üles kirjutasin, tegi naaber pilti."),
            GrammarExample("Ühes trepikojas põleb öösel üks lamp, teises aga kolm."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Ühes majas tarbimine vähenes teises aga kasvas.",
                "Ühes majas tarbimine vähenes, teises aga kasvas.",
                "Osalausete piir on sõna teises ees. Sõna aga jääb teise osalause sisse.",
            ),
        ],
        related=["et-clause-reference-b2", "et-kull-kuid-b2"],
    ),
    GrammarTopic(
        "et-modal-inference-b2",
        "Võib-olla, ilmselt või peab olema?",
        "B2",
        "Oletus ja järeldus",
        "Valime väljendi selle järgi, kui veenvaks peame oma seletust.",
        "„Võib-olla jäi tuli põlema“ pakub ühe võimaluse. „Tuli pidi öö läbi põlema“ "
        "võib kirjeldada ka nõuet. Kui öine elektrikulu on tavalisest palju suurem, "
        "võib keegi järeldada: „Tuli peab olema ööseks põlema jäänud.“",
        structure="võib-olla … · ilmselt … · peab olema + nud-kesksõna",
        rules=[
            "Sõna ilmselt esitab seletuse tõenäolisena, kuid jätab ruumi eksimisvõimalusele.",
            "Ühend peab olema teinud võib väljendada praegust järeldust varasema tegevuse kohta.",
        ],
        examples=[
            GrammarExample("Võib-olla on uus arvesti vanast täpsem."),
            GrammarExample("Keldris on põrand märg. Keegi peab olema akna lahti jätnud."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Võib olla jäi tuli ööseks põlema.",
                "Võib-olla jäi tuli ööseks põlema.",
                "Tähenduses „ehk“ kirjutame võib-olla sidekriipsuga. Lauses „Põhjus võib olla "
                "mujal“ on kaks tegusõna.",
            ),
        ],
        related=["et-clause-reference-b2", "et-source-attribution-b2"],
    ),
    GrammarTopic(
        "et-quotative-b2",
        "Vana veski töötavat jälle",
        "B2",
        "Kaudne kõneviis",
        "Anname vat-vormiga edasi kelleltki teiselt saadud teate.",
        "Kui ütlen „Veski töötavat jälle“, annan edasi kuuldut. Ma ei pea ütlema, "
        "kes mulle seda rääkis, aga võin allika lisada. Vorm ise ei tähenda, et ma "
        "teadet valeks peaksin.",
        structure="töötab → töötavat · on → olevat · käib → käivat",
        rules=[
            "Kaudse kõneviisi oleviku tunnus on -vat. Vorm ei muutu isiku ega arvu järgi.",
            "Lähtuda saab ma-tegevusnimest: töötama → töötavat, käima → käivat.",
        ],
        examples=[
            GrammarExample("Naabri sõnul elavat möldri tütar praegu Tartus."),
            GrammarExample("Veski uksed olevat pühapäeviti kõigile lahti."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Möldri pojad elavad kõrvalmajas.",
                "Möldri pojad elavat kõrvalmajas.",
                "Esimene lause on kindlas kõneviisis. Kui tahad kuuldut märkida just "
                "kõneviisiga, kasuta ka mitmuses vormi elavat.",
            ),
        ],
        related=["et-negative-quotative-b2", "et-source-attribution-b2"],
    ),
    GrammarTopic(
        "et-negative-quotative-b2",
        "Ratas ei pöörlevat ja vett polevat piisavalt",
        "B2",
        "Kaudne kõneviis",
        "Anname edasi eitava teate nii, et kuulaja saab aru, mida täpselt eitatakse.",
        "„Veski ei töötavat pühapäeviti“ vahendab teadet veski tööaja kohta. "
        "„Veskis polevat enam möldrit“ annab edasi teate inimese puudumise kohta. "
        "Sõna polevat võib asendada ühendiga ei olevat.",
        structure="ei tööta → ei töötavat · ei ole → ei olevat / polevat",
        rules=[
            "Sõna ei järel säilib kaudse kõneviisi tunnus -vat: ei käivat, ei nägevat.",
            "Puudumist väljendades kasutame osastavat: veskis polevat elektrit.",
        ],
        examples=[
            GrammarExample("Möldri sõnul ei jätkuvat suvel ratta jaoks vett."),
            GrammarExample("Vana silla juures polevat enam ühtegi teeviita."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Giidi sõnul ei polevat siin enam veskit.",
                "Giidi sõnul polevat siin enam veskit.",
                "Polevat sisaldab juba eitust. Selle asemel sobib ka ei olevat.",
            ),
        ],
        related=["et-quotative-b2", "et-source-attribution-b2"],
    ),
    GrammarTopic(
        "et-source-attribution-b2",
        "Oma silmaga nähtud ja teistelt kuuldud",
        "B2",
        "Teabe vahendamine",
        "Märgime jutustades, kust üks või teine teadmine pärineb.",
        "„Nägin ise, et ratas pöörles“ kirjeldab minu tähelepanekut. „Giidi sõnul "
        "jahvatatakse siin kord kuus vilja“ annab edasi giidi seletuse. Kui allikas "
        "on nimetatud, võib kasutada nii kindlat kui ka kaudset kõneviisi.",
        structure="kelle sõnul? · mille järgi? · nägin ise, et … · kuulsin, et …",
        rules=[
            "Sõnade sõnul ja järgi ees on allika nimetus omastavas: möldri sõnul, kaardi järgi.",
            "Kui allikas muutub, märgime uue allika enne järgmise väite esitamist.",
        ],
        examples=[
            GrammarExample("Veskit olen ise näinud, kuid põlengust tean ainult onu jutu järgi."),
            GrammarExample("Külavanema sõnul olevat vana veskikivi endiselt jõe põhjas."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Vana mölder sõnul oli siin kaks silda.",
                "Vana möldri sõnul oli siin kaks silda.",
                "Kelle sõnul? Sõna mölder omastav on möldri.",
            ),
        ],
        related=["et-quotative-b2", "et-modal-inference-b2"],
    ),
]
