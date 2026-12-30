"""Standard Estonian C1 phrases for community life and public discussion."""

from app.data._types import PhrasebookCategory, PhrasebookEntry

C1_CATEGORIES: list[PhrasebookCategory] = [
    PhrasebookCategory(
        "et-wildlife-report-c1",
        "C1",
        "Loodusvaatluse kontrollimine enne leheloo ilmumist",
        "🐾",
        [
            PhrasebookEntry(
                "Kas sa nägid looma ennast või järeldasid jälgede järgi, et see oli ilves?",
                "Sõber on saatnud aiarühma sõnumi ja tahad teada, mida ta täpselt märkas.",
                "informal",
                "c1-unit-1",
            ),
            PhrasebookEntry(
                "Kas Teil on alles algne pildifail, millelt saaks pildistamise aega kontrollida?",
                "Toimetajana küsid foto autorilt abi kuupäeva tuvastamiseks.",
                "formal",
                "c1-unit-1",
            ),
            PhrasebookEntry(
                "Jõe ääres olevat teda varemgi nähtud, aga selle kohta mul pilte pole.",
                "Vahendad varasemat teadet ja nimetad, mis tõendid sul puuduvad.",
                "neutral",
                "c1-unit-1",
            ),
            PhrasebookEntry(
                "Kui ma nüüd õigesti aru sain, siis jäljed leidsite Teie, aga pildi tegi naaber?",
                "Enne intervjuu lõpetamist kontrollid, kellele kummagi tähelepaneku eest viidata.",
                "formal",
                "c1-unit-1",
            ),
            PhrasebookEntry(
                "Ärme liigi määramisega veel kiirusta. Las asjatundja vaatab pildi üle.",
                "Kaaslane tahab foto kohe koos looma nimega üles panna.",
                "informal",
                "c1-unit-1",
            ),
        ],
    ),
    PhrasebookCategory(
        "et-land-application-c1",
        "C1",
        "Kogukonnaaia taotluse täpsustamine",
        "📄",
        [
            PhrasebookEntry(
                "Pöördun Teie poole meie seltsi nimel seoses koolimaja taga asuva maatükiga.",
                "Ametliku kirja alguses tutvustad, keda esindad ja millest kirjutad.",
                "formal",
                "c1-unit-2",
            ),
            PhrasebookEntry(
                "Kas Te täpsustaksite, millises mõõtkavas peab asendiplaan olema?",
                "Taotlusjuhendis on plaan küll nõutud, ent selle vormistus jääb ebaselgeks.",
                "formal",
                "c1-unit-2",
            ),
            PhrasebookEntry(
                "Palun andke teada, kas tähtaega arvestatakse kirja saatmisest või kättesaamisest.",
                "Kontrollid enne lisade esitamist, millal hakkab tähtaeg kulgema.",
                "formal",
                "c1-unit-2",
            ),
            PhrasebookEntry(
                "Kas sa viskaksid plaanile pilgu peale, enne kui ma selle linnale saadan?",
                "Palud tuttaval maastikuarhitektil joonise üle vaadata.",
                "informal",
                "c1-unit-2",
            ),
            PhrasebookEntry(
                "Ehk läheksime nüüd sina peale, kui see teile sobib?",
                "Pärast mitut ühist tööpäeva pakud välja vabama suhtlusviisi.",
                "neutral",
                "c1-unit-2",
            ),
        ],
    ),
    PhrasebookCategory(
        "et-press-rental-c1",
        "C1",
        "Mahlapressi renditingimuste läbirääkimine",
        "🍎",
        [
            PhrasebookEntry(
                "Kui tuleme pressile ise järele, siis kui palju see hinda alla tooks?",
                "Uurid enne pakkumise kinnitamist, kui suur on veo osa hinnas.",
                "neutral",
                "c1-unit-3",
            ),
            PhrasebookEntry(
                "Oleksime valmis maksma veidi rohkem, kui saaksime seadme juba eelmisel õhtul kätte.",
                "Pakud varasema üleandmise eest suuremat tasu.",
                "formal",
                "c1-unit-3",
            ),
            PhrasebookEntry(
                "Kas kuupäeva kinnitamiseks piisab ettemaksust või tuleb ka leping allkirjastada?",
                "Kontrollid, millal on sul kindel õigus pressi kasutada.",
                "neutral",
                "c1-unit-3",
            ),
            PhrasebookEntry(
                "Kas saaksime lepingus täpsustada, mida loetakse tavapäraseks kulumiseks?",
                "Soovid enne allkirjastamist vältida hilisemat vaidlust remondikulude üle.",
                "formal",
                "c1-unit-3",
            ),
            PhrasebookEntry(
                "Lepime siis nii, et jätame reede varuks, kui just öökülm saaki ära ei võta.",
                "Pakud saagist sõltuvaks tööks teise võimaliku kuupäeva.",
                "neutral",
                "c1-unit-3",
            ),
        ],
    ),
    PhrasebookCategory(
        "et-work-bee-c1",
        "C1",
        "Töö jagamine õunakoristustalgutel",
        "🧺",
        [
            PhrasebookEntry(
                "Ega sul selle vastu midagi ole, kui me lõuna ajal kohad vahetame?",
                "Oled väsinud kastide tõstmisest ja uurid, kas kaaslane oleks nõus vahetama.",
                "informal",
                "c1-unit-4",
            ),
            PhrasebookEntry(
                "Meil on ju veel terve homne päev, ära hakka pimedas redeliga turnima.",
                "Rahustad sõpra, kes tahab enne õhtut viimasegi puu tühjaks korjata.",
                "informal",
                "c1-unit-4",
            ),
            PhrasebookEntry(
                "Just neid kaste ma mõtlesingi, mis kuuri taha jäid.",
                "Kinnitad, et kaaslane leidis pärast väikest segadust õiged kastid üles.",
                "neutral",
                "c1-unit-4",
            ),
            PhrasebookEntry(
                "Ära võta seda enda pihta, ma rääkisin tööjaotusest üldiselt.",
                "Kaaslane pidas märkust töökorralduse kohta talle suunatud etteheiteks.",
                "informal",
                "c1-unit-4",
            ),
            PhrasebookEntry(
                "Tundub, et rääkisime üksteisest mööda. Kust sina pidid käru võtma?",
                "Tahad segaseks jäänud juhise üle küsida, kedagi süüdistamata.",
                "neutral",
                "c1-unit-4",
            ),
        ],
    ),
    PhrasebookCategory(
        "et-fair-rules-c1",
        "C1",
        "Sügislaada müüjatele reeglite selgitamine",
        "🍯",
        [
            PhrasebookEntry(
                "Oma telki ei pea kaasa võtma, küll aga tuleb endal laud muretseda.",
                "Uus müüja uurib, millise varustuse ta korraldajalt saab.",
                "neutral",
                "c1-unit-5",
            ),
            PhrasebookEntry(
                "Kas see piirang käib ainult sooja toidu või ka pakendatud küpsetiste kohta?",
                "Enne kaubavaliku kinnitamist uurid nõude ulatust.",
                "neutral",
                "c1-unit-5",
            ),
            PhrasebookEntry(
                "Palun arvestage, et tasuta pääse kehtib üksnes kauba mahalaadimise ajal.",
                "Juhid autojuhi tähelepanu sissesõiduloa ajalisele piirangule.",
                "formal",
                "c1-unit-5",
            ),
            PhrasebookEntry(
                "Ükski meie küsitletud müüja ei olnud pikema laupäeva vastu.",
                "Esitad küsitluse tulemuse ega üldista seda kõigile kauplejatele.",
                "neutral",
                "c1-unit-5",
            ),
            PhrasebookEntry(
                "Kuule, soodustus hakkab kehtima alles kolmandast müügipäevast.",
                "Sõber arvestas teise päeva kohatasu ekslikult soodushinnaga.",
                "informal",
                "c1-unit-5",
            ),
        ],
    ),
    PhrasebookCategory(
        "et-orchard-memories-c1",
        "C1",
        "Pere õunaaia lugu suguvõsa kokkutulekul",
        "🌳",
        [
            PhrasebookEntry(
                "Mul on siiani silme ees, kuidas vanaema laotas õunad ükshaaval aknalauale.",
                "Alustad lugu lapsepõlvest meelde jäänud stseeniga.",
                "neutral",
                "c1-unit-6",
            ),
            PhrasebookEntry(
                "Selleks ajaks, kui mina sinna jõudsin, oli kuurist alles ainult vundament.",
                "Seod enda saabumise sellega, mis oli juba varem juhtunud.",
                "neutral",
                "c1-unit-6",
            ),
            PhrasebookEntry(
                "Olin just albumit kinni panemas, kui märkasin viimasel pildil meie õunapuud.",
                "Jutustad sugulasele, mis pani sind ootamatult vana albumit edasi uurima.",
                "informal",
                "c1-unit-6",
            ),
            PhrasebookEntry(
                "Vähe puudus, et oleksime selle oksa koos risuga lõkkesse visanud.",
                "Tood välja, kui napilt õnnestus haruldase sordi pookoks päästa.",
                "neutral",
                "c1-unit-6",
            ),
            PhrasebookEntry(
                "Kuhu ma enne oma jutuga jäingi? Ah jaa, tädi oli just praamilt maha tulnud.",
                "Pärast kuulaja küsimust jätkad pooleli jäänud lugu.",
                "informal",
                "c1-unit-6",
            ),
        ],
    ),
    PhrasebookCategory(
        "et-beehive-meeting-c1",
        "C1",
        "Naabrite ja mesinike arutelu juhtimine",
        "🐝",
        [
            PhrasebookEntry(
                "Kõrvalmaja elanikud palusid mul teile edasi öelda, et nad ootavad uut asendiplaani.",
                "Annad koosolekul edasi nende soovi, kes ise kohale tulla ei saanud.",
                "neutral",
                "c1-unit-7",
            ),
            PhrasebookEntry(
                "Kas ma sain Teist õigesti aru, et muret teeb eelkõige lennuavade suund?",
                "Enne lahenduse pakkumist kontrollid, milles seisneb naabri vastuväide.",
                "formal",
                "c1-unit-7",
            ),
            PhrasebookEntry(
                "Mis puutub tarude arvu, siis selles oleme vist juba ühel meelel.",
                "Võtad ühe arutelupunkti kokku ja jätad ruumi täpsustuseks.",
                "neutral",
                "c1-unit-7",
            ),
            PhrasebookEntry(
                "Kuidas teile sobiks, kui vaataksime mõlemad kohad enne hääletust koos üle?",
                "Kutsud eri meelt osalisi olukorda kohapeal hindama.",
                "neutral",
                "c1-unit-7",
            ),
            PhrasebookEntry(
                "Palun kandke protokolli, et kokku lepiti üksnes prooviajas.",
                "Täpsustad enne koosoleku lõppu, et püsivat luba pole veel antud.",
                "formal",
                "c1-unit-7",
            ),
        ],
    ),
]
