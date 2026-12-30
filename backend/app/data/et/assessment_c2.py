"""C2-taseme eesti keele paigutustesti küsimused."""

from app.data._types import AssessmentQuestion

C2_QUESTIONS: list[AssessmentQuestion] = [
    AssessmentQuestion(
        "et-g-c2-001",
        "grammar",
        "C2",
        "„Katus laseb läbi ja pliit ajab suitsu sisse. See veel puuduks, et ainus kuiv "
        "tekk ka märjaks saaks!“ Milline ümberjutustus säilitab viimase lause mõtte?",
        [
            "Kõneleja on pahane, sest viimanegi kuiv tekk sai katuse all märjaks.",
            "Kõneleja leiab, et olukord oleks talutav, kui tal oleks veel üks kuiv tekk.",
            "Kõneleja imestab, et ainus kuiv tekk ei saanudki teistega koos märjaks.",
            "Kõnelejat pahandab mõte, et senistele hädadele võiks lisanduda teki märgumine.",
        ],
        "Kõnelejat pahandab mõte, et senistele hädadele võiks lisanduda teki märgumine.",
        "et-missing-only-c2",
    ),
    AssessmentQuestion(
        "et-g-c2-002",
        "grammar",
        "C2",
        "„Sina ju kardad kõrgust,“ ütleb vend. Millise vastusega kordad hämmeldunult "
        "just tema hinnangut sinu kohta ja tood sellele vastunäite?",
        [
            "Sina ja kõrgusekartus? Ise ronisid eile esimesena torni!",
            "Mina ja kõrgusekartus? Kes siis eile esimesena torni ronis, kui mitte mina?",
            "Mina ja kõrgusekartus? Sellepärast ma eile torni ei tulnudki.",
            "Sina ja mina kardame kõrgust? Sellepärast jäigi meil eile torni minemata.",
        ],
        "Mina ja kõrgusekartus? Kes siis eile esimesena torni ronis, kui mitte mina?",
        "et-echo-question-c2",
    ),
    AssessmentQuestion(
        "et-g-c2-003",
        "grammar",
        "C2",
        "„Liis jäi ukse taha seisma. Kas nad tõesti ootasid, et ta neile veel täna "
        "oma otsusest teataks?“ Kuidas kõlaks Liisi mõte tema enda suust samal hetkel?",
        [
            "Kas nad tõesti ootavad, et ma neile veel täna oma otsusest teataksin?",
            "Kas ma tõesti ootan, et nad mulle veel täna oma otsusest teataksid?",
            "Kas nad tõesti ootavad, et ma neile alles homme oma otsusest teataksin?",
            "Kas nad tõesti arvavad, et ma olen neile juba oma otsusest teatanud?",
        ],
        "Kas nad tõesti ootavad, et ma neile veel täna oma otsusest teataksin?",
        "et-free-indirect-voice-c2",
    ),
    AssessmentQuestion(
        "et-g-c2-004",
        "grammar",
        "C2",
        "„Esialgu saadeti kutse vaid mandri koolidele. Hiljem saadeti see saarte "
        "koolidelegi.“ Milline lisandus annab teise lause rõhuliite mõtte kõige täpsemalt edasi?",
        [
            "Saarte koolid saatsid ka ise teistele koolidele kutse.",
            "Saarte koolid said kutse kõrval veel teisigi materjale.",
            "Kutse saajate hulka lisandusid ka saartel asuvad koolid.",
            "Saarte koolidele saadeti sama kutse veel teistki korda.",
        ],
        "Kutse saajate hulka lisandusid ka saartel asuvad koolid.",
        "et-focus-liide-c2",
    ),
    AssessmentQuestion(
        "et-g-c2-005",
        "grammar",
        "C2",
        "„Mitte kõik, kes pileti broneerisid, ei maksnud selle eest tähtajaks.“ "
        "Milline järeldus on põhjendatud ka siis, kui muid andmeid pole?",
        [
            "Vähemalt üks õigel ajal maksnu oli pileti jätnud broneerimata.",
            "Vähemalt üks broneerija ei olnud tähtaja saabudes pileti eest tasunud.",
            "Enamik broneerijaid tasus pileti eest alles pärast tähtaja möödumist.",
            "Ükski broneerija ei jõudnud pileti eest enne tähtaega maksta.",
        ],
        "Vähemalt üks broneerija ei olnud tähtaja saabudes pileti eest tasunud.",
        "et-negation-scope-c2",
    ),
    AssessmentQuestion(
        "et-g-c2-006",
        "grammar",
        "C2",
        "„Vedurijuhi saabudes olid reisijad juba perroonilt lahkunud.“ Milline "
        "ümberjutustus säilitab nii tegijad kui ka sündmuste järjekorra?",
        [
            "Kui reisijad saabusid, oli vedurijuht juba perroonilt lahkunud.",
            "Kui vedurijuht lahkus, olid reisijad juba perroonile jõudnud.",
            "Reisijad lahkusid perroonilt kohe pärast vedurijuhi saabumist.",
            "Reisijad olid perroonilt ära läinud enne, kui vedurijuht kohale jõudis.",
        ],
        "Reisijad olid perroonilt ära läinud enne, kui vedurijuht kohale jõudis.",
        "et-des-agent-c2",
    ),
    AssessmentQuestion(
        "et-g-c2-007",
        "grammar",
        "C2",
        "„Seltsil lubati korraldada laada ajal rannas kontsert. Helitehnika pidi tooma "
        "naaberküla bänd.“ Milline sõnastus säilitab ülesanded ega lisa oletust loa andja kohta?",
        [
            "Selts andis naaberküla bändile loa rannas esineda ja lubas tuua helitehnika.",
            "Naaberküla bänd lubas seltsil rannas kontserdi korraldada ja pidi tooma helitehnika.",
            "Selts sai loa rannas kontserdi korraldada, helitehnika jäi naaberküla bändi tuua.",
            "Laadakorraldajad andsid seltsile loa ning palusid naaberküla bändil esineda.",
        ],
        "Selts sai loa rannas kontserdi korraldada, helitehnika jäi naaberküla bändi tuua.",
        "et-impersonal-recasting-c2",
    ),
    AssessmentQuestion(
        "et-g-c2-008",
        "grammar",
        "C2",
        "„Olgu remont kui tahes odav, enne eksperdi hinnangut me töid ei telli.“ "
        "Milline variant säilitab nii hinna rolli kui ka eksperdi hinnangu tähenduse?",
        [
            "Isegi väga odava pakkumise korral tuleb enne tellimist ära oodata eksperdi hinnang.",
            "Kui eksperdi arvates on remont odav, oleme kohustatud tööd kohe tellima.",
            "Eksperdi hinnangut on vaja ainult siis, kui remont osutub oodatust kallimaks.",
            "Remont on osutunud odavaks ja eksperdilt ootame vaid sellele kinnitust.",
        ],
        "Isegi väga odava pakkumise korral tuleb enne tellimist ära oodata eksperdi hinnang.",
        "et-concessive-tahes-c2",
    ),
    AssessmentQuestion(
        "et-v-c2-001",
        "vocabulary",
        "C2",
        "Pärast lühikest kõnet märkab esineja, et mikrofon oli välja lülitatud. Ta ütleb: "
        "„Vähemalt ei saa keegi väita, et ma liiga palju rääkisin.“ Mida ta teeb?",
        [
            "Heidab oma äparduse üle nalja.",
            "Teeb helitehnikule õela märkuse.",
            "Võtab tagasi kõnes esitatud väite.",
            "Aasib kuulajaid nende jutukuse pärast.",
        ],
        "Heidab oma äparduse üle nalja.",
    ),
    AssessmentQuestion(
        "et-v-c2-002",
        "vocabulary",
        "C2",
        "Esimeses peatükis ootab laps väraval isa. Teises jõuame samasse hetke tagasi, "
        "ent nüüd näeme väravat isa autoaknast ja kuuleme tema mõtteid. Mis võte neid "
        "kaht kirjeldust eristab?",
        [
            "Üleminek kummagi tegelase jaoks tundmatusse tulevikku.",
            "Jutustaja kõrvalepõige värava ehitusloo selgitamiseks.",
            "Vaatepunkti vahetus ühe ja sama sündmuse kujutamisel.",
            "Lapse sisekõne põimimine isa hilisemasse kirja.",
        ],
        "Vaatepunkti vahetus ühe ja sama sündmuse kujutamisel.",
    ),
    AssessmentQuestion(
        "et-v-c2-003",
        "vocabulary",
        "C2",
        "Intervjuus öeldi: „Ilma lisarahata pole mõtet jätkata.“ Pealkirjaks sai "
        "„Pole mõtet jätkata“. Milline etteheide tabab tehtud muudatust kõige täpsemalt?",
        [
            "Toimetaja pani vastajale suhu lubaduse lisaraha hankida.",
            "Toimetaja omistas vastaja seisukoha teisele kõnelejale.",
            "Toimetaja asendas vastaja sõnad kujundliku hüüdnimega.",
            "Toimetaja rebis väite kontekstist välja ja jättis tingimuse kõrvale.",
        ],
        "Toimetaja rebis väite kontekstist välja ja jättis tingimuse kõrvale.",
    ),
    AssessmentQuestion(
        "et-v-c2-004",
        "vocabulary",
        "C2",
        "Regati juhend näeb ette viie kilomeetri pikkuse raja. Tuuleolude tõttu võib "
        "rada olla kavandatust kuni sada meetrit pikem või lühem. Mida tähistab sada meetrit?",
        [
            "Pikima ja lühima lubatud raja pikkuste vahet.",
            "Suurimat lubatavat kõrvalekallet etteantud pikkusest.",
            "Kõigi seniste võistlusradade keskmist pikkuse erinevust.",
            "Igale rajale lisatavat kohustuslikku lõpusirget.",
        ],
        "Suurimat lubatavat kõrvalekallet etteantud pikkusest.",
    ),
    AssessmentQuestion(
        "et-v-c2-005",
        "vocabulary",
        "C2",
        "„Kolm korda seletasin talle, miks ei tohi ust lahti jätta. Iga kord noogutas, "
        "aga järgmisel hommikul oli uks jälle pärani.“ Kuidas kõneleja kirjeldaks oma "
        "manitsuste mõju?",
        [
            "Eks ma tegin talle asja puust ja punaseks.",
            "Küllap ta sai seda nüüd oma nahal tunda.",
            "See kõik oli talle nagu hane selga vesi.",
            "Ta hakkas lõpuks selle üle pead murdma.",
        ],
        "See kõik oli talle nagu hane selga vesi.",
    ),
    AssessmentQuestion(
        "et-v-c2-006",
        "vocabulary",
        "C2",
        "Kuraatoril on näituse jaoks sobiv foto olemas. Ta palub lisada fondi, nimistu "
        "ja säiliku numbri, et järgmine uurija leiaks originaali üles. Mida ta vajab?",
        [
            "Pildistatud sündmuse ajastutruud kirjeldust.",
            "Foto kui arhiivis säilitatava dokumendi leidandmeid.",
            "Fotograafi kaasaegse suulist mälestust.",
            "Pildistamise ajal tehtud päevikusissekannet.",
        ],
        "Foto kui arhiivis säilitatava dokumendi leidandmeid.",
    ),
    AssessmentQuestion(
        "et-v-c2-007",
        "vocabulary",
        "C2",
        "„Ma ei tahtnud otse küsida, kas tal on öömaja vaja. Tegin kõigepealt juttu "
        "viimase bussi ajast ja mainisin siis, et külalistetuba on vaba.“ Kuidas "
        "kõneleja kaaslase plaane teada püüdis saada?",
        [
            "Ta kuulas ettevaatlikult maad.",
            "Ta otsustas kaaslase eest ära.",
            "Ta haaras kaaslase sõnasabast kinni.",
            "Ta pani hilise lahkumise kaaslasele pahaks.",
        ],
        "Ta kuulas ettevaatlikult maad.",
    ),
    AssessmentQuestion(
        "et-v-c2-008",
        "vocabulary",
        "C2",
        "Koosoleku algul nõudis juhataja kõigi müügilettide eemaldamist. Pärast "
        "kauplejate ärakuulamist pidas ta piisavaks kahe leti ümbertõstmist. "
        "Kuidas tema hoiak muutus?",
        [
            "Ta jättis oma esialgse nõudmise täies ulatuses jõusse.",
            "Ta loobus lettide asukoha kohta seisukohta võtmast.",
            "Ta võttis tagasi väite, et müügilette üldse leidub.",
            "Ta pehmendas oma seisukohta ja piiras nõude ulatust.",
        ],
        "Ta pehmendas oma seisukohta ja piiras nõude ulatust.",
    ),
    AssessmentQuestion(
        "et-r-c2-001",
        "reading",
        "C2",
        "„Majutuskuulutus lubas, et meri on lausa käeulatuses. Peremees ei olnud "
        "liialdanud. Hommikul voodist tõustes pistsin jala otse lainesse.“ Millel "
        "põhineb külalise naljatlev hinnang?",
        [
            "Ta imetleb peremehe oskust ennustada hommikust merevaadet.",
            "Ta käsitab reklaamis kiidetud lähedust sõna-sõnalt ja osutab ebamugavusele.",
            "Ta kahtleb, kas peremees on üldse ise mererannas ööbinud.",
            "Ta leiab, et kuulutus hindas jalutuskäiku rannani tegelikust lühemaks.",
        ],
        "Ta käsitab reklaamis kiidetud lähedust sõna-sõnalt ja osutab ebamugavusele.",
    ),
    AssessmentQuestion(
        "et-r-c2-002",
        "reading",
        "C2",
        "„Isa nimetas jääteed meie talviseks otseteeks. Ema sõnul viis see otsetee teda ennast "
        "igal hommikul suure ringiga läbi kolme talu, sest naabritegi lapsed tuli kooli "
        "viia. Mina sain autos lõpuks kõik kodused ülesanded valmis.“ Mida ema sõnad "
        "isa hinnangule lisavad?",
        [
            "Ema näitab isa sõna korrates, miks tema enda sõit kujunes hoopis pikaks.",
            "Ema peab isa pakutud teed ohtlikuks ja eelistab lastega sõita mööda maad.",
            "Ema selgitab, miks ta valis pikema tee just lapse koolitööde pärast.",
            "Ema kinnitab isa hinnangut ja soovitab naabritelgi kasutada sama otseteed.",
        ],
        "Ema näitab isa sõna korrates, miks tema enda sõit kujunes hoopis pikaks.",
    ),
    AssessmentQuestion(
        "et-r-c2-003",
        "reading",
        "C2",
        "„Ühe paadiga võib sõita kuni kaheksa inimest, paadijuht kaasa arvatud. "
        "Alla kümneaastasele on sõit tasuta, kuid koht tuleb broneerida ka talle.“ "
        "Kuus täiskasvanud reisijat tahavad kaasa võtta üheksa- ja kümneaastase lapse. "
        "Mida tuleb neil arvestada, kui paadijuht ootab neid juba sadamas?",
        [
            "Kõik mahuvad korraga peale, sest tasuta sõitev laps ei lähe reisijana arvesse.",
            "Üks peab sõitma hiljem, kuid mõlemad lapsed pääsevad pardale tasuta.",
            "Kõik korraga peale ei mahu ja tasuta saab sõita üksnes noorem laps.",
            "Kõik mahuvad peale, kuid mõlemale lapsele tuleb osta pilet.",
        ],
        "Kõik korraga peale ei mahu ja tasuta saab sõita üksnes noorem laps.",
    ),
    AssessmentQuestion(
        "et-r-c2-004",
        "reading",
        "C2",
        "„Vanaema ei löönud kunagi käega, kinnitas tädi. Onu arvas, et küllap oleks "
        "löönud ka, aga mõlemad käed olid tal kogu aeg tööd täis.“ Kuidas onu tädi "
        "iseloomustust täiendab?",
        [
            "Ta väidab, et vanaema ei saanud käevigastuse tõttu enam töötada.",
            "Ta vaidleb tädile vastu ja toob näite, kuidas vanaema tööst loobus.",
            "Ta seletab, miks vanaema eelistas teha kõiki töid ühe käega.",
            "Ta mängib väljendi otsese tähendusega ja kiidab ühtlasi vanaema töökust.",
        ],
        "Ta mängib väljendi otsese tähendusega ja kiidab ühtlasi vanaema töökust.",
    ),
    AssessmentQuestion(
        "et-r-c2-005",
        "reading",
        "C2",
        "„Aida seinal on aastaarv 1911. Selle aasta arveraamatust leiame kulu uue ukse "
        "jaoks. Vanim säilinud foto, millel sama ait selgesti paistab, on tehtud 1904. "
        "aastal.“ Milline tekst sobib nende andmete põhjal näitusele?",
        [
            "Ait oli olemas hiljemalt 1904. aastal. 1911. aastal tehti kulutusi uue ukse jaoks.",
            "Ait valmis 1904. aastal ja sai seitse aastat hiljem oma esimese ukse.",
            "Aida ehitusaasta on seinal kirjas, varasem foto kujutab sama koha eelmist hoonet.",
            "Ait valmis enne 1904. aastat ja 1911. aastal ehitati see tervikuna ümber.",
        ],
        "Ait oli olemas hiljemalt 1904. aastal. 1911. aastal tehti kulutusi uue ukse jaoks.",
    ),
    AssessmentQuestion(
        "et-r-c2-006",
        "reading",
        "C2",
        "„Teeks sel aastal kokkutuleku sinu kodukandis?“ – „Mul poleks selle vastu "
        "midagi.“ Järgmisel päeval palutakse sul saali võtmed ära tuua. Kuidas kinnitad "
        "oma poolehoidu kohavalikule ja parandad mulje, et lubasid korralduse üle võtta?",
        [
            "Koha suhtes ma veel kahtlen, aga nagu kokku leppisime, toon võtmed ise ära.",
            "Hea küll, toon võtmed ära, kuigi oleksin meelsamini mujal kokku saanud.",
            "Me ei rääkinud eile kokkutuleku kohast, nii et küsige võtmeid kelleltki teiselt.",
            "Siin võiks kokku saada küll. Kes võtmed toob, jäi meil eile veel kokku leppimata.",
        ],
        "Siin võiks kokku saada küll. Kes võtmed toob, jäi meil eile veel kokku leppimata.",
    ),
    AssessmentQuestion(
        "et-r-c2-007",
        "reading",
        "C2",
        "„Kas sadam on tõesti nii kehvas seisus, et tuleks sulgeda?“ – „Kai vajab küll "
        "remonti, aga enne sulgemisest rääkimist vaataksin teise kai üle.“ Lehes ilmus "
        "pealkiri „Sadamajuht möönab sulgemisvajadust“. Mille vastu saab vastaja põhjendatult "
        "vaielda?",
        [
            "Talle on omistatud arvamus, et teine kai on juba üle vaadatud.",
            "Ühe kai remondivajaduse tunnistamist on käsitatud toetusena sadama sulgemisele.",
            "Tema nõue sulgeda mõlemad kaid on taandatud vaid ühe kai remondiks.",
            "Tema hinnangut teise kai seisukorrale on peetud esimese kai ekspertiisiks.",
        ],
        "Ühe kai remondivajaduse tunnistamist on käsitatud toetusena sadama sulgemisele.",
    ),
    AssessmentQuestion(
        "et-r-c2-008",
        "reading",
        "C2",
        "„Teatasime hommikul, et reedene postipaat jääb ära. Täpsustame: ära jääb "
        "üksnes lahe idakaldal tehtav peatus. Läänesadamasse jõuab paat tavalisel ajal. "
        "Sealt edasi viib soovijad külla buss, milles tuleb koht neljapäevaks kinni panna.“ "
        "Milline juhis sobib reisijale, kes tahab reedel paadilt bussile ümber istuda?",
        [
            "Broneeri neljapäevaks koht idakalda bussis, sest paat sõidab ainult idakaldani.",
            "Oota reedese sõidu kinnitust, sest hommikune teade kogu reisi ärajäämisest kehtib.",
            "Pane bussikoht neljapäevaks kinni ja arvesta tavapärase saabumisajaga Läänesadamas.",
            "Sõida reedel Läänesadamasse ja broneeri bussikoht pärast paadilt lahkumist.",
        ],
        "Pane bussikoht neljapäevaks kinni ja arvesta tavapärase saabumisajaga Läänesadamas.",
    ),
]
