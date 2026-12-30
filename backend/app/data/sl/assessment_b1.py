"""Slovenian B1 placement questions for grammar, vocabulary and reading."""

from app.data._types import AssessmentQuestion

B1_QUESTIONS: list[AssessmentQuestion] = [
    AssessmentQuestion(
        "sl-g-b1-001",
        "grammar",
        "B1",
        "Maja ima službo daleč od doma. Kako opiše, kaj bi naredila v drugačnih okoliščinah? "
        "»Če ___ bliže službi, bi hodila na delo peš.«",
        ["bom živela", "sem živela", "bi živela", "bi živeli"],
        "bi živela",
        "sl-conditions-b1",
    ),
    AssessmentQuestion(
        "sl-g-b1-002",
        "grammar",
        "B1",
        "Nina je zjutraj poslala vstopnice očetu. "
        "Kako to pove njena sestra? »Nina ___ poslala že zjutraj.«",
        ["mu jih je", "ji jih je", "mu jo je", "jim jo je"],
        "mu jih je",
        "sl-clitic-clusters-b1",
    ),
    AssessmentQuestion(
        "sl-g-b1-003",
        "grammar",
        "B1",
        "Na poti iz vasi smo prišli do zaprtega predora. Po stranski cesti smo se peljali "
        "okoli hriba in se za predorom vrnili na glavno cesto. Kaj smo naredili?",
        [
            "Zapeljali smo v predor.",
            "Prevozili smo predor.",
            "Pripeljali smo se iz predora.",
            "Obvozili smo predor.",
        ],
        "Obvozili smo predor.",
        "sl-route-prefixes-b1",
    ),
    AssessmentQuestion(
        "sl-g-b1-004",
        "grammar",
        "B1",
        "»Ravno sem nastavljal ostrino, ko je čoln izginil za ovinkom.« "
        "Kaj govorec pove o dogajanju?",
        [
            "Čoln je izginil, preden je začel nastavljati ostrino.",
            "Čoln je izginil med nastavljanjem ostrine.",
            "Čoln je izginil takoj po koncu nastavljanja ostrine.",
            "Čoln je bil za ovinkom ves čas nastavljanja ostrine.",
        ],
        "Čoln je izginil med nastavljanjem ostrine.",
        "sl-narrative-aspect-b1",
    ),
    AssessmentQuestion(
        "sl-g-b1-005",
        "grammar",
        "B1",
        "Eva organizatorju govori o sebi in prijateljici Ivi. "
        "»Z Ivo ___ včeraj že ___ obe mizi.«",
        ["sta … plačali", "sva … plačali", "sva … plačala", "sta … plačala"],
        "sva … plačali",
        "sl-dual-agreement-b1",
    ),
    AssessmentQuestion(
        "sl-g-b1-006",
        "grammar",
        "B1",
        "Na sejmu sem srečal dva znanca. Kako povem, da sem oba prepoznal in obema pomahal? "
        "»Takoj sem ___ prepoznal in ___ pomahal.«",
        ["jima … ju", "jih … jim", "ju … ji", "ju … jima"],
        "ju … jima",
        "sl-dual-pronouns-b1",
    ),
    AssessmentQuestion(
        "sl-g-b1-007",
        "grammar",
        "B1",
        "Mojstrica je prišla z novim orodjem. Z njim je privila matico. "
        "»Orodje, ___ je privila matico, je bilo novo.«",
        ["s katerim", "s katero", "s katerimi", "s katerima"],
        "s katerim",
        "sl-relative-prepositions-b1",
    ),
    AssessmentQuestion(
        "sl-g-b1-008",
        "grammar",
        "B1",
        "V ponedeljek mi je sosed rekel: »Jutri ti bom vrnil lestev.« "
        "Kako lahko v torek zjutraj to povem sodelavki?",
        [
            "Sosed je včeraj rekel, da ti bo danes vrnil lestev.",
            "Sosed je včeraj rekel, da mu bom danes vrnila lestev.",
            "Sosed je včeraj rekel, da mi bo danes vrnil lestev.",
            "Sosed je včeraj rekel, da mi bo jutri vrnil lestev.",
        ],
        "Sosed je včeraj rekel, da mi bo danes vrnil lestev.",
        "sl-reported-speech-b1",
    ),
    AssessmentQuestion(
        "sl-v-b1-001",
        "vocabulary",
        "B1",
        "»Vsak dan lahko začnete med sedmo in deveto. Če pridete pozneje, boste tudi "
        "odšli pozneje.« Kaj ponuja delodajalec?",
        [
            "Krajši delovni čas.",
            "Gibljiv delovni čas.",
            "Delo v nočni izmeni.",
            "Delo ob koncu tedna.",
        ],
        "Gibljiv delovni čas.",
    ),
    AssessmentQuestion(
        "sl-v-b1-002",
        "vocabulary",
        "B1",
        "Ob življenjepisu želi delodajalec še nekaj odstavkov o tem, zakaj želiš delati "
        "prav v njegovem podjetju. Kaj boš pripravil?",
        [
            "Dokazilo o izobrazbi.",
            "Opis delovnega mesta.",
            "Priporočilo nekdanjega vodje.",
            "Spremno pismo.",
        ],
        "Spremno pismo.",
    ),
    AssessmentQuestion(
        "sl-v-b1-003",
        "vocabulary",
        "B1",
        "Pri blagajni gledališča ti povedo, da so za petek prodali vse vstopnice. Želiš, "
        "da te obvestijo, če kdo vrne svojo. Kaj vprašaš?",
        [
            "Ali lahko podaljšam svoj abonma?",
            "Ali lahko sprostite mojo rezervacijo?",
            "Ali se lahko vpišem na čakalni seznam?",
            "Ali lahko že prevzamem petkove vstopnice?",
        ],
        "Ali se lahko vpišem na čakalni seznam?",
    ),
    AssessmentQuestion(
        "sl-v-b1-004",
        "vocabulary",
        "B1",
        "»Za nekaj minut sem se ustavila pri vodnjaku. Drugi kolesarji so peljali naprej, a sem jih "
        "pri mostu že dohitela.« Kaj se je zgodilo pri mostu?",
        [
            "Spet sem bila pri drugih kolesarjih.",
            "Od tam sem se vrnila do vodnjaka.",
            "Tam sem se ločila od drugih kolesarjev.",
            "Od tam sem skupino vodila po obvozu.",
        ],
        "Spet sem bila pri drugih kolesarjih.",
    ),
    AssessmentQuestion(
        "sl-v-b1-005",
        "vocabulary",
        "B1",
        "Na desnem robu fotografije je polovica prometnega znaka. Želiš odstraniti ozek "
        "pas slike, da znaka ne bo več videti. Kaj moraš narediti?",
        [
            "Zamegliti ozadje.",
            "Nastaviti ostrino.",
            "Osvetliti ospredje.",
            "Obrezati fotografijo.",
        ],
        "Obrezati fotografijo.",
    ),
    AssessmentQuestion(
        "sl-v-b1-006",
        "vocabulary",
        "B1",
        "»Za uro sem želela dvajset evrov. Kupec je ponudil dvanajst, na koncu pa sva "
        "se dogovorila za petnajst.« Kako imenujemo tak pogovor na sejmu?",
        ["Barantanje.", "Vračilo kupnine.", "Menjava blaga.", "Plačilo na obroke."],
        "Barantanje.",
    ),
    AssessmentQuestion(
        "sl-v-b1-007",
        "vocabulary",
        "B1",
        "Voda iz pipe teče kot običajno, vendar po umivanju še dolgo stoji v umivalniku. "
        "Katera težava najbolje pojasni to stanje?",
        [
            "Zaprt glavni ventil.",
            "Počena dovodna cev.",
            "Zamašen odtok.",
            "Obrabljeno tesnilo v pipi.",
        ],
        "Zamašen odtok.",
    ),
    AssessmentQuestion(
        "sl-v-b1-008",
        "vocabulary",
        "B1",
        "Po selitvi nam je ostala stara sedežna garnitura. Nihče je ne želi in v zabojnik "
        "ne gre. Za katero storitev naj vprašamo komunalno podjetje?",
        [
            "Za redno čiščenje stopnišča.",
            "Za odvoz kosovnih odpadkov.",
            "Za vzdrževanje dvigala.",
            "Za dostavo zabojnika za steklo.",
        ],
        "Za odvoz kosovnih odpadkov.",
    ),
    AssessmentQuestion(
        "sl-r-b1-001",
        "reading",
        "B1",
        "»Prve tri tedne boste delali z mentorico, ki je v poslovalnici le dopoldne. "
        "Po uvajanju se boste s sodelavcem vsak teden izmenjevali v jutranji in popoldanski "
        "izmeni.« Kaj naj novi zaposleni upošteva pri načrtovanju prevoza?",
        [
            "Že drugi teden bo moral prihajati popoldne.",
            "Prve tri tedne bo moral prihajati dvakrat na dan.",
            "Po treh tednih bo prihajal samo še popoldne.",
            "Po treh tednih ura prihoda ne bo vsak teden enaka.",
        ],
        "Po treh tednih ura prihoda ne bo vsak teden enaka.",
    ),
    AssessmentQuestion(
        "sl-r-b1-002",
        "reading",
        "B1",
        "»Rezervirane vstopnice, ki še niso plačane, hranimo do pol ure pred začetkom. "
        "Plačane vstopnice lahko prevzamete vse do začetka predstave.« Rok je svojo "
        "vstopnico plačal po spletu, Eva jo je samo rezervirala. Predstava se začne ob "
        "osmih, do blagajne prideta ob 19.45. Za koga vstopnica zagotovo še čaka?",
        ["Za oba.", "Samo za Roka.", "Samo za Evo.", "Za nobenega od njiju."],
        "Samo za Roka.",
    ),
    AssessmentQuestion(
        "sl-r-b1-003",
        "reading",
        "B1",
        "»Zaradi del je most do petka odprt samo za pešce. Kolesarji lahko uporabite "
        "obvoz skozi vas ali pa pred mostom sestopite in kolo potiskate ob sebi.« "
        "Luka bi rad ostal na kolesu vso pot. Kako naj v sredo pride na drugo stran?",
        [
            "Sledi naj tablam, ki vodijo skozi vas.",
            "Čez most naj se pelje s hitrostjo pešca.",
            "Na mostu naj vozi za skupino pešcev.",
            "Čez most naj gre peš ob kolesu.",
        ],
        "Sledi naj tablam, ki vodijo skozi vas.",
    ),
    AssessmentQuestion(
        "sl-r-b1-004",
        "reading",
        "B1",
        "»Za razstavo sem nameravala izbrati posnetek polnega trga. Potem pa sem med "
        "jutranjimi fotografijami našla eno, na kateri po praznem trgu hodi samo poštar. "
        "Ob njej sem skoraj slišala njegove korake. Zdaj visi pri vhodu v galerijo.« "
        "Zakaj se je fotografinja premislila?",
        [
            "Na prvi sliki se obrazi ljudi niso dobro videli.",
            "Poštar jo je prosil, naj razstavi njegov portret.",
            "Pritegnilo jo je mirno vzdušje jutranjega prizora.",
            "Za sliko polnega trga pri vhodu ni bilo prostora.",
        ],
        "Pritegnilo jo je mirno vzdušje jutranjega prizora.",
    ),
    AssessmentQuestion(
        "sl-r-b1-005",
        "reading",
        "B1",
        "»Nika, modra škatla je že plačana. Kupec pride ponjo s kombijem po kosilu. "
        "Za zeleno me je neka gospa vprašala, koliko stane, a se ni več oglasila. "
        "Ničesar ji nisem obljubil.« Nekdo želi takoj kupiti obe škatli. Kaj lahko "
        "Nika naredi, ne da bi prekršila dogovor?",
        [
            "Ponudi mu samo zeleno škatlo.",
            "Ponudi mu samo modro škatlo.",
            "Proda mu obe, če plača takoj.",
            "Proda mu obe, če pride s kombijem.",
        ],
        "Ponudi mu samo zeleno škatlo.",
    ),
    AssessmentQuestion(
        "sl-r-b1-006",
        "reading",
        "B1",
        "»Pregled stane 25 evrov. Če nam v enem tednu po pregledu potrdite naročilo "
        "popravila, vam ta znesek odštejemo od končnega računa. Datum izvedbe popravila "
        "je odvisen od dobave delov.« Ana je naročilo potrdila dan po pregledu. Del bo "
        "prispel čez tri tedne. Kaj to pomeni za Ano?",
        [
            "Pregled bo plačala dvakrat, ker del zamuja.",
            "Celotno popravilo mora plačati v enem tednu.",
            "Popust izgubi, ker popravilo ne bo končano v enem tednu.",
            "Plačilo pregleda bodo upoštevali pri končnem računu.",
        ],
        "Plačilo pregleda bodo upoštevali pri končnem računu.",
    ),
    AssessmentQuestion(
        "sl-r-b1-007",
        "reading",
        "B1",
        "»V torek bodo prepleskali kolesarnico. Prosimo, da jo do ponedeljka zvečer "
        "izpraznite. Za čas del nam je sosednja šola odstopila prostor za ograjo. "
        "Ključ lahko prevzamete pri hišniku našega bloka.« Kje lahko stanovalci po "
        "dogovoru v torek pustijo kolesa?",
        [
            "Na hodniku pred hišnikovim stanovanjem.",
            "Na ograjenem delu šolskega zemljišča.",
            "V kolesarnici ob še nepobarvani steni.",
            "Pred vhodom v šolo na zunanji strani ograje.",
        ],
        "Na ograjenem delu šolskega zemljišča.",
    ),
    AssessmentQuestion(
        "sl-r-b1-008",
        "reading",
        "B1",
        "»Maja, na zboru sem predlagal, da bi sejem prestavili na dvorišče. Večini je "
        "bila zamisel všeč, vendar moramo prej dobiti dovoljenje lastnika. Na letak za zdaj "
        "napiši samo datum. Ko dobim odgovor, ti sporočim, kaj moraš še dodati.« Zakaj naj Maja "
        "počaka z delom besedila?",
        [
            "Stanovalci še izbirajo med dvema datumoma.",
            "Lastnik je že zavrnil uporabo dvorišča.",
            "Kraj sejma še ni dokončno potrjen.",
            "Na zboru so sklenili, da letakov ne potrebujejo.",
        ],
        "Kraj sejma še ni dokončno potrjen.",
    ),
]
