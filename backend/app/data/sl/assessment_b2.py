"""Slovenian B2 placement questions on form, meaning and inference."""

from app.data._types import AssessmentQuestion

B2_QUESTIONS: list[AssessmentQuestion] = [
    AssessmentQuestion(
        "sl-g-b2-001",
        "grammar",
        "B2",
        "»Če bi bili včeraj pravočasno opazili napako, bi bili obiskovalcem prihranili "
        "dolgo čakanje.« Kaj s tem sporoča organizatorka?",
        [
            "Napako so odkrili dovolj zgodaj, a je niso znali odpraviti.",
            "Obiskovalci so jih na napako opozorili, še preden se je naredila vrsta.",
            "Ker so napako opazili prepozno, so obiskovalci dolgo čakali.",
            "Med čakanjem so obiskovalci odkrili napako, ki je osebje ni opazilo.",
        ],
        "Ker so napako opazili prepozno, so obiskovalci dolgo čakali.",
        "sl-past-counterfactual-b2",
    ),
    AssessmentQuestion(
        "sl-g-b2-002",
        "grammar",
        "B2",
        "Lani smo zavrnili ponudbo za najem dvorišča. Letos nimamo prostora za letni kino. "
        "Kako si zamislimo današnje razmere ob drugačni takratni odločitvi?",
        [
            "Če bi lani sprejeli ponudbo, bi zdaj imeli kje vrteti filme.",
            "Če bi zdaj sprejeli ponudbo, bi prihodnje leto že vrteli filme.",
            "Če bi lani imeli kje vrteti filme, bi takrat ponudbo zavrnili.",
            "Če bi letos dobili enako ponudbo kot lani, bi jo sprejeli.",
        ],
        "Če bi lani sprejeli ponudbo, bi zdaj imeli kje vrteti filme.",
        "sl-mixed-conditions-b2",
    ),
    AssessmentQuestion(
        "sl-g-b2-003",
        "grammar",
        "B2",
        "V dnevniku piše: »Od osmih do devetih smo iskali mesto izpusta.« "
        "Kaj lahko povemo, če nimamo nobenega drugega podatka?",
        [
            "Mesto izpusta so našli uro po začetku iskanja.",
            "Mesto izpusta so našli že pred deveto in ga nato opazovali.",
            "Do devetih jim mesta izpusta še ni uspelo najti.",
            "Iskanju so namenili eno uro, izid pa ni naveden.",
        ],
        "Iskanju so namenili eno uro, izid pa ni naveden.",
        "sl-aspect-result-b2",
    ),
    AssessmentQuestion(
        "sl-g-b2-004",
        "grammar",
        "B2",
        "»Mentorica je sporočila, da sta bili odobreni obe prošnji.« "
        "Katera poved ohrani pomen, ne da bi dodala podatek o tem, kdo je odločil?",
        [
            "Mentorica je povedala, da je odobrila obe prošnji.",
            "Od mentorice smo izvedeli, da so odobrili obe prošnji.",
            "Mentorici so sporočili, da sta bili obe prošnji odobreni.",
            "Mentorica je potrdila, da bo komisija odobrila obe prošnji.",
        ],
        "Od mentorice smo izvedeli, da so odobrili obe prošnji.",
        "sl-passive-agent-b2",
    ),
    AssessmentQuestion(
        "sl-g-b2-005",
        "grammar",
        "B2",
        "»Preglejte opore jablan, posajenih po zadnji pozebi.« "
        "Na katere opore se nanaša navodilo?",
        [
            "Na tiste, ki so jih k jablanam postavili pred zadnjo pozebo.",
            "Na tiste, ki jih je bilo treba po zadnji pozebi zamenjati.",
            "Na tiste, ki podpirajo jablane, poškodovane ob zadnji pozebi.",
            "Na tiste, ki podpirajo jablane, zasajene po zadnji pozebi.",
        ],
        "Na tiste, ki podpirajo jablane, zasajene po zadnji pozebi.",
        "sl-participial-modifiers-b2",
    ),
    AssessmentQuestion(
        "sl-g-b2-006",
        "grammar",
        "B2",
        "»Zbirno mesto smo prestavili, da bi se ob izhodu izognili gneči.« Katera "
        "sprememba bi pomenila, da poročamo tudi o uspehu ukrepa?",
        [
            "Zbirno mesto smo prestavili, tako da ob izhodu ni bilo več gneče.",
            "Zbirno mesto smo prestavili, saj smo ob izhodu pričakovali gnečo.",
            "Zbirno mesto smo prestavili zaradi gneče ob izhodu.",
            "Zbirno mesto smo prestavili v upanju, da bo ob izhodu manj gneče.",
        ],
        "Zbirno mesto smo prestavili, tako da ob izhodu ni bilo več gneče.",
        "sl-purpose-result-b2",
    ),
    AssessmentQuestion(
        "sl-g-b2-007",
        "grammar",
        "B2",
        "Knjižnica šele razmišlja o nakupu novih bralnikov. Nina pravi, da bi v vsakem "
        "primeru ostala pri svojem. Kako to pove?",
        [
            "Čeprav so kupili nove bralnike, še vedno uporabljam svojega.",
            "Tudi če bi kupili nove bralnike, bi še naprej uporabljala svojega.",
            "Svoj bralnik bi uporabljala le, če ne bi kupili novih.",
            "Dokler ne kupijo novih bralnikov, bom uporabljala svojega.",
        ],
        "Tudi če bi kupili nove bralnike, bi še naprej uporabljala svojega.",
        "sl-hypothetical-concession-b2",
    ),
    AssessmentQuestion(
        "sl-g-b2-008",
        "grammar",
        "B2",
        "Prebivalci podpirajo selitev postaje. Kako to izrazimo z navezavo na celoten "
        "predlog? »Občina bi postajo prestavila k tržnici, ___ se prebivalci strinjajo.«",
        ["o kateri", "kar", "s čimer", "s katero"],
        "s čimer",
        "sl-clause-reference-b2",
    ),
    AssessmentQuestion(
        "sl-v-b2-001",
        "vocabulary",
        "B2",
        "Slepa obiskovalka želi med filmom izvedeti tudi, kaj liki počnejo v prizorih "
        "brez dialoga. Kaj naj vpraša pri blagajni?",
        [
            "Ali bodo pred filmom predstavili glavne igralce?",
            "Ali je za to projekcijo na voljo zvočni opis?",
            "Ali boste predvajali sinhronizirano različico?",
            "Ali po projekciji sledi pogovor z režiserko?",
        ],
        "Ali je za to projekcijo na voljo zvočni opis?",
    ),
    AssessmentQuestion(
        "sl-v-b2-002",
        "vocabulary",
        "B2",
        "Potok teče od mlina mimo mostu do vasi. Dogovorili ste se za odvzem vzorca "
        "dolvodno od mlina, a še gorvodno od mostu. Kam greš?",
        [
            "Na odsek med izvirom in mlinom.",
            "Na odsek med mostom in vasjo.",
            "Na odsek takoj za zadnjimi hišami v vasi.",
            "Na odsek med mlinom in mostom.",
        ],
        "Na odsek med mlinom in mostom.",
    ),
    AssessmentQuestion(
        "sl-v-b2-003",
        "vocabulary",
        "B2",
        "Na izobraževanju zahtevajo zbirno mapo, s katero bo mogoče presoditi tvoje "
        "dosedanje delo. Kaj boš pripravil?",
        [
            "Izbor svojih izdelkov z opisi in potrdili o opravljenem delu.",
            "Seznam učbenikov z zapiski s prvih predavanj.",
            "Razpored praktičnih vaj z imeni mentorjev in številkami učilnic.",
            "Predlog prihodnjih nalog s časovnim načrtom izvedbe.",
        ],
        "Izbor svojih izdelkov z opisi in potrdili o opravljenem delu.",
    ),
    AssessmentQuestion(
        "sl-v-b2-004",
        "vocabulary",
        "B2",
        "Sadjar bi rad ohranil sorto stare hruške. Prosi te, da mu z nje prineseš "
        "nekaj cepičev. Kaj potrebuje?",
        [
            "Pečke iz najbolj zrelih plodov za setev.",
            "Kose lubja z debla za pregled bolezni.",
            "Dele mladih poganjkov za prenos na drugo drevo.",
            "Drobne korenine iz zemlje pod krošnjo.",
        ],
        "Dele mladih poganjkov za prenos na drugo drevo.",
    ),
    AssessmentQuestion(
        "sl-v-b2-005",
        "vocabulary",
        "B2",
        "Po vračilu steklenic na listku piše: »Bon lahko unovčite samo v tej poslovalnici.« "
        "Kaj ti svetuje prijatelj, če želiš znižati znesek današnjega nakupa?",
        [
            "Pokaži listek pri blagajni, preden plačaš.",
            "Odnesi listek skupaj s steklenicami v drugo trgovino.",
            "Vnesi številko listka ob naslednjem spletnem naročilu.",
            "Shrani listek kot dokazilo o nakupu novih steklenic.",
        ],
        "Pokaži listek pri blagajni, preden plačaš.",
    ),
    AssessmentQuestion(
        "sl-v-b2-006",
        "vocabulary",
        "B2",
        "Prodajalka pojasni, da je aplikacija nezdružljiva s starejšim bralnikom. "
        "Kako naj to razume kupec?",
        [
            "Za namestitev mora najprej sprostiti prostor v pomnilniku.",
            "Pred uporabo mora pri knjižnici obnoviti članstvo.",
            "Program zaradi tehničnih razlik na tej napravi ne bo deloval.",
            "Program bo deloval le ob stalni povezavi z internetom.",
        ],
        "Program zaradi tehničnih razlik na tej napravi ne bo deloval.",
    ),
    AssessmentQuestion(
        "sl-v-b2-007",
        "vocabulary",
        "B2",
        "Po jutranji konici naj ekipa prerazporedi kolesa. Katero nalogo ji je dal vodja?",
        [
            "Na vsaki postaji naj kolesa razvrsti po velikosti okvirja.",
            "Pri tržnici naj namesti več stojal za vračanje koles.",
            "Za vsako postajo naj določi nov čas začetka izposoje.",
            "S polnih postaj naj del koles prepelje na skoraj prazne.",
        ],
        "S polnih postaj naj del koles prepelje na skoraj prazne.",
    ),
    AssessmentQuestion(
        "sl-v-b2-008",
        "vocabulary",
        "B2",
        "Vsako pomlad se število izposoj poveča, pozno jeseni pa se spet zmanjša. "
        "Kako bi v poročilu poimenovali ta vzorec?",
        [
            "Odstopanje ene meritve od povprečja.",
            "Sezonsko nihanje povpraševanja.",
            "Postopno širjenje mreže postaj.",
            "Dolgoročno upadanje zanimanja.",
        ],
        "Sezonsko nihanje povpraševanja.",
    ),
    AssessmentQuestion(
        "sl-r-b2-001",
        "reading",
        "B2",
        "»Ob lanski selitvi v dvorano smo morali zavrniti še nekaj imetnikov vstopnic. "
        "Letos bomo zato do petkove vremenske napovedi prodali le toliko vstopnic, "
        "kolikor je sedežev v dvorani. Na dvorišču je prostora še za sto ljudi.« "
        "Na kaj lahko računa nekdo, ki v četrtek ni več dobil vstopnice?",
        [
            "V petek bodo v dvorani pripravili še eno predstavo.",
            "Prednost pri nakupu bo imel pred lanskimi obiskovalci.",
            "Če bo deževalo, bodo v dvorano dodali sto sedežev.",
            "Ob ugodni napovedi bi lahko sprostili dodatne vstopnice.",
        ],
        "Ob ugodni napovedi bi lahko sprostili dodatne vstopnice.",
    ),
    AssessmentQuestion(
        "sl-r-b2-002",
        "reading",
        "B2",
        "Skupina je želela ugotoviti, ali gradbišče vpliva na motnost potoka. "
        "Gorvodno so vzeli vzorec ob devetih, pod gradbiščem pa ob enajstih. "
        "Vmes je močno deževalo. Drugi vzorec je bil bolj moten. "
        "Zakaj vodja predlaga, da meritvi ponovijo hkrati?",
        [
            "Da bi ugotovili, koliko dežja je padlo med prvima odvzemoma.",
            "Da bi lažje ločili vpliv kraja odvzema od vpliva spremembe vremena.",
            "Da bi izmerili čas, ki ga voda potrebuje za pot med točkama.",
            "Da bi primerjali količino vode pred nalivom in po njem.",
        ],
        "Da bi lažje ločili vpliv kraja odvzema od vpliva spremembe vremena.",
    ),
    AssessmentQuestion(
        "sl-r-b2-003",
        "reading",
        "B2",
        "»Kdor je v zadnjih dveh letih opravil tečaj varnega dela, lahko ob predložitvi "
        "potrdila izpusti uvodno predavanje. Pri delu s stroji mora vsak udeleženec "
        "najprej pokazati, kako se stroj ustavi v sili.« Maja ima potrdilo izpred "
        "osmih mesecev. Kaj ji omogoča to dokazilo?",
        [
            "Stroj lahko začne uporabljati takoj po uvodnem predavanju.",
            "Izogne se prikazu ustavitve, če posluša uvodno predavanje.",
            "Predavanje lahko preskoči, prikaz ustavitve pa mora opraviti.",
            "Prikaz ustavitve lahko nadomesti z opisom prejšnjega tečaja.",
        ],
        "Predavanje lahko preskoči, prikaz ustavitve pa mora opraviti.",
    ),
    AssessmentQuestion(
        "sl-r-b2-004",
        "reading",
        "B2",
        "»Na prvi pogled se zdi, da so v sadovnjaku pozabili pokositi nekaj pasov "
        "trave. Ko pa na pokošenem delu znova zacvetijo travniške rože, se kosci vrnejo "
        "po preostanek. Tako med drevesi ves čas nekaj cveti.« "
        "Kaj je najverjetnejši namen takšne košnje?",
        [
            "Žuželkam želijo tudi med košnjo zagotoviti vir hrane.",
            "Obiskovalcem želijo označiti pot do najbolj rodnih jablan.",
            "Preveriti želijo, na katerem delu bo trava hitreje zrasla.",
            "S košnjo želijo počakati, da na vseh drevesih dozori sadje.",
        ],
        "Žuželkam želijo tudi med košnjo zagotoviti vir hrane.",
    ),
    AssessmentQuestion(
        "sl-r-b2-005",
        "reading",
        "B2",
        "Prodajalec pravi: »Letos smo dobili nazaj več lončkov kot lani, torej kavcija "
        "deluje bolje.« Sodelavka odvrne: »Ste videli, koliko več pijače smo prodali? "
        "Jaz bi najprej pogledala še podatke o izdanih lončkih.« Kaj želi preveriti?",
        [
            "Ali so kupci letos v povprečju plačali več za posamezno pijačo.",
            "Ali so letos za nakup novih lončkov porabili več denarja.",
            "Ali se je glede na število izdanih lončkov vrnil večji delež.",
            "Ali so se letos kupci večkrat vrnili po dodatno pijačo.",
        ],
        "Ali se je glede na število izdanih lončkov vrnil večji delež.",
    ),
    AssessmentQuestion(
        "sl-r-b2-006",
        "reading",
        "B2",
        "Bralka piše knjižnici: »Od zadnje posodobitve lahko končno povečam črke v "
        "meniju. Ko pa odprem roman, se spet počutim, kot da bi morala s seboj nositi "
        "povečevalno steklo.« Katera sprememba bi ji najbolj pomagala?",
        [
            "Navodilo, kako na začetnem zaslonu povečati ikone.",
            "Možnost spreminjanja velikosti črk v sami knjigi.",
            "Ponudba uvodnega tečaja iskanja po katalogu.",
            "Možnost shranjevanja več knjig na isti napravi.",
        ],
        "Možnost spreminjanja velikosti črk v sami knjigi.",
    ),
    AssessmentQuestion(
        "sl-r-b2-007",
        "reading",
        "B2",
        "»Na postaji ob bazenu smo julija zabeležili polovico manj izposoj kot junija. "
        "Vendar je bila zaradi prenove dostopna le prva dva tedna julija. "
        "Ob dnevih, ko je delovala, so bila kolesa enako iskana kot junija.« "
        "Kateri naslov najnatančneje povzame poročilo?",
        [
            "Krajši čas obratovanja, podobno dnevno povpraševanje",
            "Po prenovi bazena se je zanimanje za kolesa prepolovilo",
            "Julija manj izposoj zaradi pomanjkanja prostih koles",
            "Kljub zaprtju postaje enako število mesečnih izposoj",
        ],
        "Krajši čas obratovanja, podobno dnevno povpraševanje",
    ),
    AssessmentQuestion(
        "sl-r-b2-008",
        "reading",
        "B2",
        "Po filmskem večeru v sadovnjaku so obiskovalcem ob stojalih za kolesa razdelili "
        "anketo o prihodu na prireditev. Večina sodelujočih je prišla s kolesom. "
        "»Prihodnjič bi vprašalnike delil pri vhodu,« je pripomnil organizator. "
        "Kaj ga najverjetneje skrbi?",
        [
            "Anketiranci so morda navedli način odhoda namesto prihoda.",
            "Kolesarji so morda stali predaleč od vhoda na prizorišče.",
            "Anketiranci so morda ocenjevali kakovost stojal namesto poti.",
            "Med vprašanimi je bilo morda nesorazmerno veliko kolesarjev.",
        ],
        "Med vprašanimi je bilo morda nesorazmerno veliko kolesarjev.",
    ),
]
