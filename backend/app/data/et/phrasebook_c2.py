"""C2-taseme väljendid ja vestlusolukorrad."""

from app.data._types import PhrasebookCategory, PhrasebookEntry

C2_CATEGORIES: list[PhrasebookCategory] = [
    PhrasebookCategory(
        "et-ferry-banter-c2",
        "C2",
        "Sõpradega praamijärjekorras",
        "⛴️",
        [
            PhrasebookEntry(
                "No on alles kiirliin! Jõuame enne ärasõitu veel ühe puhkuse välja võtta.",
                "Pärast pikka ootamist teed sõprade tuju tõstmiseks hilinemise üle nalja.",
                "informal",
                "c2-unit-1",
            ),
            PhrasebookEntry(
                "Kah mul reisijuht! Tõin teid õigesse sadamasse, aga valel päeval.",
                "Märkad enda tehtud broneeringus viga ja naerad esimesena oma eksimuse üle.",
                "informal",
                "c2-unit-1",
            ),
            PhrasebookEntry(
                "Puudub veel, et kajakas meie viimase võileiva ära viiks!",
                "Pärast äparduste jada märkad auto kõrval varitsevat lindu.",
                "informal",
                "c2-unit-1",
            ),
            PhrasebookEntry(
                "Kas see sinu „suurepärane“ käis ilma või minu sõiduoskuse kohta?",
                "Pärast vihmasajus parkimist uurid muiates, mida sõber silmas pidas.",
                "informal",
                "c2-unit-1",
            ),
            PhrasebookEntry(
                "Nali naljaks, aga kui sul hakkab külm, lähme kohe sisse.",
                "Pärast väikest tögamist annad kaaslasele märku, et hoolid tema enesetundest.",
                "informal",
                "c2-unit-1",
            ),
        ],
    ),
    PhrasebookCategory(
        "et-collecting-memories-c2",
        "C2",
        "Mälestusi talletades",
        "🎙️",
        [
            PhrasebookEntry(
                "Kas „sunniviisiline kolimine“ oli teie ema väljend või sõnastate seda nii teie?",
                "Enne intervjuu avaldamist kontrollid, kelle hinnanguga on tegu.",
                "formal",
                "c2-unit-2",
            ),
            PhrasebookEntry(
                "See oli, nagu vanaisa armastas öelda, meie pere ainus ookeanilaev.",
                "Näidates vana sõudepaadi pilti, põimid juttu vanaisa naljatleva nimetuse.",
                "neutral",
                "c2-unit-2",
            ),
            PhrasebookEntry(
                "Mina ja merekaru? Ma kartsin tookord isegi paadisilda mööda käia.",
                "Vastad lapsepõlvesõbrale, kes mäletab sind erakordselt julge meresõitjana.",
                "informal",
                "c2-unit-2",
            ),
            PhrasebookEntry(
                "Siit alates saan toetuda üksnes venna jutule. Ise olin siis juba mandril.",
                "Eristad enda nähtut hiljem kuuldud sündmustest.",
                "neutral",
                "c2-unit-2",
            ),
            PhrasebookEntry(
                "Kuulame selle koha uuesti üle. Mulle tundub, et siin matkib ta juba õpetajat.",
                "Salvestist kuulates märkad, et jutustaja hääletoon muutub.",
                "neutral",
                "c2-unit-2",
            ),
        ],
    ),
    PhrasebookCategory(
        "et-booking-limits-c2",
        "C2",
        "Retke tingimusi täpsustades",
        "🗺️",
        [
            PhrasebookEntry(
                "Kas kümne inimese hulka on arvatud ka retkejuht?",
                "Enne rühma kirjapanekut täpsustad, mitu kohta jääb osalejatele.",
                "neutral",
                "c2-unit-3",
            ),
            PhrasebookEntry(
                "Kas varustuse eest küsitakse nii palju igaühelt või kogu rühma peale kokku?",
                "Hinnakirjas pole öeldud, kuidas ühise varustuse renti arvestatakse.",
                "neutral",
                "c2-unit-3",
            ),
            PhrasebookEntry(
                "Kui registreeruda saab reedeni, kas siis ka reede õhtul jõuab veel?",
                "Kontrollid, mis ajal osalejate nimekiri suletakse.",
                "neutral",
                "c2-unit-3",
            ),
            PhrasebookEntry(
                "Kõik ei jää ööseks. Paneme kirja ainult need, kes voodikohta vajavad.",
                "Parandad muljet, nagu oleks majutust vaja tervele seltskonnale.",
                "neutral",
                "c2-unit-3",
            ),
            PhrasebookEntry(
                "Palun täpsustage, kas kümneaastasele kehtib veel lapse hind.",
                "Küsid piirvanuses lapse pileti kohta kirjalikku kinnitust.",
                "formal",
                "c2-unit-3",
            ),
        ],
    ),
    PhrasebookCategory(
        "et-volunteer-idioms-c2",
        "C2",
        "Talgupäeval töö ja naljaga pooleks",
        "🔨",
        [
            PhrasebookEntry(
                "Ma olen tükk aega pead murdnud, kuidas see pink siit sisse saadi.",
                "Püüad koos talgulistega leida viisi, kuidas suur pink kuurist välja viia.",
                "informal",
                "c2-unit-4",
            ),
            PhrasebookEntry(
                "Kas sulle jäi kuskil silma üks sinise varrega haamer?",
                "Uurid kaaslaselt, kas ta on töö käigus kadunud tööriista märganud.",
                "informal",
                "c2-unit-4",
            ),
            PhrasebookEntry(
                "Hoia palun lõkkel silma peal, ma toon kaevust vett juurde.",
                "Palud teisel talgulisel seni tule juures valvata, kuni ise eemal oled.",
                "informal",
                "c2-unit-4",
            ),
            PhrasebookEntry(
                "Ärme veel käega löö. Proovime korra teistpidi ka.",
                "Julgustad kaaslasi pärast mitut tulutut katset uuesti proovima.",
                "informal",
                "c2-unit-4",
            ),
            PhrasebookEntry(
                "Plaan läks meil küll vett vedama, aga vähemalt on nüüd saunaks vesi olemas.",
                "Kaevupumba rikke järel teed käsitsi vee tassimise üle sõnamängu.",
                "informal",
                "c2-unit-4",
            ),
        ],
    ),
    PhrasebookCategory(
        "et-harbour-walk-c2",
        "C2",
        "Jalutuskäik mööda vana sadamat",
        "⚓",
        [
            PhrasebookEntry(
                "Pange tähele sõna „lubati“. Siit me veel ei näe, kes loa andis.",
                "Juhid ringkäigul tähelepanu vana dokumendi sõnastusele.",
                "formal",
                "c2-unit-5",
            ),
            PhrasebookEntry(
                "Laeva saabudes oli rahvas juba kail. Mõni oli tulnud lausa eelmisel õhtul.",
                "Vana sadamafotot näidates selgitad, kes keda kail ootas.",
                "neutral",
                "c2-unit-5",
            ),
            PhrasebookEntry(
                "Kujutage nüüd ette: on südaöö, udu tiheneb ja korraga kostab kolm vilet.",
                "Muudad kuiva laevapäeviku teate kuulajatele elavaks.",
                "formal",
                "c2-unit-5",
            ),
            PhrasebookEntry(
                "Kas see ka päriselt nii oli, ei oska ma öelda. Meie peres räägiti seda lugu nii.",
                "Eristad suulist pärimust arhiivis kinnitust leidnud sündmustest.",
                "neutral",
                "c2-unit-5",
            ),
            PhrasebookEntry(
                "Tuleme nüüd tänapäeva tagasi. Vana muuli ots paistab veel sealt pilliroo vahelt.",
                "Pärast ajaloolist kõrvalepõiget suunad rühma pilgu praegusele rannajoonele.",
                "neutral",
                "c2-unit-5",
            ),
        ],
    ),
    PhrasebookCategory(
        "et-tactful-host-c2",
        "C2",
        "Külla kutsudes ja kokkuleppeid täpsustades",
        "💬",
        [
            PhrasebookEntry(
                "Helistasin talle küll, aga külaliste nimekirjast ei rääkinud ma sõnagi.",
                "Vastad murelikule küsimusele, kas avaldasid üllatuspeo plaani.",
                "informal",
                "c2-unit-6",
            ),
            PhrasebookEntry(
                "See kõlas nüüd etteheitena. Tahtsin lihtsalt teada, kas jõuan sulle veel vastu tulla.",
                "Parandad oma liiga järsult esitatud küsimuse järel tekkinud muljet.",
                "informal",
                "c2-unit-6",
            ),
            PhrasebookEntry(
                "Kui sul teinekord buss käest läheb, anna kohe märku, eks?",
                "Lepid sõbraga kokku, kuidas järgmisel korral pikka ootamist vältida.",
                "informal",
                "c2-unit-6",
            ),
            PhrasebookEntry(
                "Mul poleks ühise õhtusöögi vastu midagi, aga enda juurde ma teid seekord võtta ei saa.",
                "Kiidad mõtte heaks ja selgitad, et sul pole võimalik võõrustajaks olla.",
                "neutral",
                "c2-unit-6",
            ),
            PhrasebookEntry(
                "Kas võin teie tulekuga arvestada või jätame selle esialgu lahtiseks?",
                "Kontrollid enne kohtade broneerimist, kui kindel on külalise nõusolek.",
                "formal",
                "c2-unit-6",
            ),
        ],
    ),
    PhrasebookCategory(
        "et-village-forum-c2",
        "C2",
        "Külaelanike kohtumine laevafirma esindajaga",
        "🎤",
        [
            PhrasebookEntry(
                "Olgu pilet kui tahes odav, pärast viimase bussi väljumist ei pääse ma sadamast koju.",
                "Selgitad, miks hinnalangus üksi ei lahenda ühenduse probleemi.",
                "neutral",
                "c2-unit-7",
            ),
            PhrasebookEntry(
                "Sõit on küll lühem, aga mida võidab see, kes peab tund aega järgmist bussi ootama?",
                "Möönad kiirema laeva eelist ja tõstatad küsimuse kogu teekonna pikkusest.",
                "neutral",
                "c2-unit-7",
            ),
            PhrasebookEntry(
                "Palun korraks sõna, sest minu ettepanekust jäi praegu eksitav mulje.",
                "Soovid enne hääletamist oma algset mõtet selgitada.",
                "formal",
                "c2-unit-7",
            ),
            PhrasebookEntry(
                "Ütlesin ennist „iga päev“. Parandan: lisareis toimub ainult tööpäeviti.",
                "Parandad suulises ettekandes väljumiste sageduse kohta öeldut.",
                "formal",
                "c2-unit-7",
            ),
            PhrasebookEntry(
                "Kas võiksime enne lõpetamist üle korrata, mis on otsustatud ja mis alles kaalumisel?",
                "Palud arutelu juhil eristada kokkulepped lahtistest ettepanekutest.",
                "formal",
                "c2-unit-7",
            ),
        ],
    ),
]
