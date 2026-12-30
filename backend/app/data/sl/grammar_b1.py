"""Slovenian B1 grammar for independent interaction and narration."""

from app.data._types import GrammarExample, GrammarMistake, GrammarTopic

B1_GRAMMAR_TOPICS: list[GrammarTopic] = [
    GrammarTopic(
        "sl-conditional-b1",
        "Pogojnik: delal bi, delala bi",
        "B1",
        "Glagolski naklon",
        "S pogojnikom izrazimo željo ali možnost, o kateri še razmišljamo.",
        "V povedi »Rada bi delala v knjigarni« govorka opisuje svojo željo. Čeprav obliko "
        "»delala« poznamo iz preteklika, tu lahko govori o prihodnosti. Namesto »sem«, "
        "»si« ali »je« uporabimo »bi«.",
        structure="jaz bi delal / ti bi delala / mi bi delali / one bi delale",
        rules=[
            "Beseda »bi« je enaka za vse osebe in števila.",
            "Obliko na -l prilagodi spolu in številu oseb: sprejel bi, sprejela bi, sprejeli bi.",
        ],
        examples=[
            GrammarExample("Na začetku bi delal pod vodstvom mentorja."),
            GrammarExample("Sodelavke bi rade spoznale novo vodjo."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Jaz bi sem sprejela ponudbo.",
                "Jaz bi sprejela ponudbo.",
                "Za izražanje te želje ob »bi« ne potrebujemo še »sem«.",
            ),
        ],
        related=["sl-polite-requests-b1", "sl-conditions-b1"],
    ),
    GrammarTopic(
        "sl-polite-requests-b1",
        "Vljudno vprašanje z »bi lahko«",
        "B1",
        "Glagolski naklon",
        "Z vprašanjem v pogojniku lahko prosimo za uslugo ali dovoljenje.",
        "Ko rečem »Ali bi lahko prišla pozneje?«, sprašujem zase. Z »Ali bi lahko prišli "
        "pozneje?« lahko nagovorim več ljudi ali eno osebo, ki jo vikam. Pri vikanju v "
        "knjižnem jeziku uporabimo množinsko obliko tudi za eno sogovornico.",
        structure="Ali bi lahko + prišel / prišla / prišli …?",
        rules=[
            "Če prosiš drugo osebo za uslugo, izberi obliko glede na to, koga nagovarjaš.",
            "Če prosiš zase, izberi obliko glede na svoj spol: Bi lahko prišel? Bi lahko prišla?",
        ],
        examples=[
            GrammarExample("Gospa Kos, ali bi lahko opisali potek uvajanja?"),
            GrammarExample("Bi lahko začela šele septembra?", note="Kandidatka sprašuje zase."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Ali bi lahko poslati vzorec pogodbe?",
                "Ali bi lahko poslali vzorec pogodbe?",
                "Ko nekoga vikaš, za »bi lahko« uporabi »poslali«, ne nedoločnika.",
            ),
        ],
        related=["sl-conditional-b1", "sl-clitic-position-b1"],
    ),
    GrammarTopic(
        "sl-conditions-b1",
        "Odprti in zamišljeni pogoj s »če«",
        "B1",
        "Pogojni odvisnik",
        "Ločimo načrt za določen primer od razmišljanja o drugačnih okoliščinah.",
        "»Če dobim službo, se bom preselil« je načrt za primer, da me izberejo. "
        "»Če bi imel službo v mestu, bi se preselil« predstavlja eno od možnosti. "
        "V drugem primeru govorec ne sporoča končne odločitve o selitvi.",
        structure="če dobim …, bom … / če bi imel …, bi …",
        rules=[
            "Pri odprtem pogoju se lahko sedanjik nanaša na prihodnost: če me jutri pokličejo.",
            "Za zamišljeni pogoj in njegovo možno posledico lahko v obeh delih uporabiš pogojnik.",
        ],
        examples=[
            GrammarExample("Če bo razgovor v petek, bom vzel dopust."),
            GrammarExample("Če bi živela bliže, bi se v službo vozila s kolesom."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Če bi dobim ponudbo, bi premislil.",
                "Če bi dobil ponudbo, bi premislil.",
                "V pogojniku ob »bi« stoji oblika »dobil«, sedanjik pa je mogoč brez »bi«.",
            ),
        ],
        related=["sl-conditional-b1", "sl-polite-requests-b1"],
    ),
    GrammarTopic(
        "sl-clitic-position-b1",
        "Naslonke za prvim stavčnim členom",
        "B1",
        "Besedni red",
        "Kratke nepoudarjene besede, kot so »mi«, »jih« in »sem«, postavimo za uvodni del.",
        "Prvi del stavka je lahko ena beseda ali cela besedna zveza. Primerjaj »Včeraj "
        "sem kupil vstopnice« in »Po koncu službe sem kupil vstopnice«. V drugem primeru "
        "tvorijo prve tri besede celoto, ki pove, kdaj se je to zgodilo.",
        structure="po koncu službe + sem + kupil … / vstopnice + sem + kupil …",
        rules=[
            "V običajni pripovedni povedi naslonko postavi za ves uvodni stavčni člen.",
            "V odvisniku z »da« naslonka navadno stoji takoj za veznikom: vem, da jih ima.",
        ],
        examples=[
            GrammarExample("Pred glavnim vhodom nas čaka vodička."),
            GrammarExample("Upam, da mi bodo pri blagajni zamenjali vstopnico."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Po sem predstavi ostal v dvorani.",
                "Po predstavi sem ostal v dvorani.",
                "Predlog »po« in samostalnik »predstavi« sodita skupaj.",
            ),
        ],
        related=["sl-reflexive-clitics-b1", "sl-clitic-clusters-b1"],
    ),
    GrammarTopic(
        "sl-reflexive-clitics-b1",
        "Povratni obliki »se« in »si«",
        "B1",
        "Naslonke",
        "Primerjamo dogovor z drugimi in dejanje, ki ga kdo opravi zase.",
        "Pri »dogovoriti se« je »se« del glagola. V zvezi »rezervirati si sedež« pa "
        "»si« pomeni »sebi«. Namesto »si« lahko navedemo drugega prejemnika: »Rezerviram "
        "sedež prijatelju.«",
        structure="dogovoriti se za termin / rezervirati si sedež",
        rules=[
            "Glagole, kot sta »dogovoriti se« in »veseliti se«, se nauči skupaj s »se«.",
            "Kadar »si« pomeni »sebi«, se nanaša na osebo, ki opravlja dejanje.",
        ],
        examples=[
            GrammarExample("Za ogled predstave se dogovarjamo že ves teden."),
            GrammarExample("Tokrat si bom kupila vstopnico za prvo vrsto."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Z Nino si dogovarjam za obisk gledališča.",
                "Z Nino se dogovarjam za obisk gledališča.",
                "Za skupno načrtovanje s kom uporabimo »dogovarjati se s kom«.",
            ),
        ],
        related=["sl-clitic-position-b1", "sl-clitic-clusters-b1"],
    ),
    GrammarTopic(
        "sl-clitic-clusters-b1",
        "Več naslonk skupaj: sem mu jih, mu jih je",
        "B1",
        "Besedni red",
        "S kratkimi zaimki povemo, kdo je komu kaj izročil, brez ponavljanja imen.",
        "V povedi »Marku sem poslala vstopnice« lahko »Marku« zamenjamo z »mu«, "
        "»vstopnice« pa z »jih«. Dobimo »Včeraj sem mu jih poslala«. Če je vstopnice "
        "poslala Ana, stoji pomožni »je« za zaimkoma: »Ana mu jih je poslala.«",
        structure="sem / bi + mu + jih / mu + jih + je",
        rules=[
            "V teh zvezah najprej povej, komu je kaj namenjeno (mu, ji), nato kaj (ga, jih).",
            "Pomožni »sem« in pogojni »bi« stojita pred tema zaimkoma, pomožni »je« pa za njima.",
        ],
        examples=[
            GrammarExample("Ali ima Ana spored? Včeraj sem ji ga poslal."),
            GrammarExample("Vstopnice so pri Nini. Kdo ji jih je prinesel?"),
        ],
        common_mistakes=[
            GrammarMistake(
                "Včeraj sem jih mu izročila.",
                "Včeraj sem mu jih izročila.",
                "Kratki dajalnik »mu« postavi pred tožilnik »jih«.",
            ),
        ],
        related=["sl-clitic-position-b1", "sl-dual-pronouns-b1"],
    ),
    GrammarTopic(
        "sl-motion-prefixes-b1",
        "Prihod in odhod: pripeljati se, odpeljati se",
        "B1",
        "Glagolske predpone",
        "S predponama pri- in od- usmerimo pozornost na cilj ali izhodišče poti.",
        "Isto vožnjo lahko opišemo z dveh strani. Vprašanje »Od kod ste se odpeljali?« "
        "se nanaša na začetek poti. Vprašanje »Kam ste se pripeljali?« se nanaša na cilj. "
        "Če sami potujemo s kolesom, lahko uporabimo »peljati se« s predpono.",
        structure="odpeljati se iz kraja / pripeljati se v kraj",
        rules=[
            "Za izhodišče uporabi na primer »iz« ali »od« z rodilnikom: iz Maribora, od mostu.",
            "Za cilj uporabi na primer »v« s tožilnikom ali »do« z rodilnikom: v Ptuj, do reke.",
        ],
        examples=[
            GrammarExample("S parkirišča smo se odpeljali malo pred osmo."),
            GrammarExample("Do starega mostu smo se pripeljali v pol ure."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Odpeljali smo se iz Maribor.",
                "Odpeljali smo se iz Maribora.",
                "Za predlogom »iz« potrebuješ rodilnik imena kraja.",
            ),
        ],
        related=["sl-route-prefixes-b1", "sl-prefixed-aspect-b1"],
    ),
    GrammarTopic(
        "sl-route-prefixes-b1",
        "Čez most ali okrog ovire: prečkati, prevoziti, obvoziti",
        "B1",
        "Glagolske predpone",
        "Razlikujemo pot čez nekaj, pot po celotnem odseku in pot okoli ovire.",
        "»Prečkali smo cesto« pomeni, da smo prišli na drugo stran. S »prevozili smo "
        "deset kilometrov« povemo, kolikšno razdaljo smo opravili. »Obvozili smo gradbišče« "
        "pa pomeni, da smo se mu izognili po drugi poti.",
        structure="prečkati cesto / prevoziti odsek / obvoziti oviro",
        rules=[
            "Pri »prevoziti« lahko v tožilniku navedeš del poti ali razdaljo.",
            "Za »obvoziti« neposredno povej, čemu se izogneš: obvoziti zaporo.",
        ],
        examples=[
            GrammarExample("Preden smo prečkali most, smo obvozili veliko lužo."),
            GrammarExample("Zadnji odsek ob reki smo prevozili brez postanka."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Obvozili smo tej zapori pri mostu.",
                "Obvozili smo to zaporo pri mostu.",
                "Izognemo se tej zapori, obvozimo pa to zaporo. Glagola zahtevata različna sklona.",
            ),
        ],
        related=["sl-motion-prefixes-b1", "sl-prefixed-aspect-b1"],
    ),
    GrammarTopic(
        "sl-prefixed-aspect-b1",
        "Dovršni in nedovršni pari s predpono",
        "B1",
        "Glagolski vid",
        "Glagola s podobnim pomenom in isto predpono lahko kažeta različen pogled na dejanje.",
        "»Avtobus je prehiteval kolesarja« opisuje vožnjo mimo kolesarja, ko je še trajala. "
        "»Avtobus je prehitel kolesarja« pove, da je prišel predenj. Obe obliki imata "
        "predpono pre-, razlikujeta pa se v nadaljevanju besede.",
        structure="zaviti – zavijati / prehiteti – prehitevati",
        rules=[
            "Za en zaključen zavoj uporabi »zaviti«, za potek ali navado pa »zavijati«.",
            "Pri teh parih se nauči obeh oblik, saj samo po predponi ne moreš določiti vida.",
        ],
        examples=[
            GrammarExample("Pri mlinu navadno zavijamo levo."),
            GrammarExample("Včeraj smo zaradi zapore zavili desno."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Pri mostu smo zavijili levo.",
                "Pri mostu smo zavili levo.",
                "Dovršnik »zaviti« ima v pretekliku obliko »zavili«, nedovršnik pa »zavijali«.",
            ),
        ],
        related=["sl-route-prefixes-b1", "sl-narrative-aspect-b1"],
    ),
    GrammarTopic(
        "sl-narrative-aspect-b1",
        "Ozadje in dogodek v pripovedi",
        "B1",
        "Glagolski vid",
        "Z izbiro vida pokažemo, kaj je že potekalo in kaj se je v tistem trenutku zgodilo.",
        "»Ko sem fotografirala trg, je na vodnjak priletel golob.« Fotografiranje je že "
        "potekalo. Prihod goloba je nov dogodek v pripovedi. Iz povedi ne izvemo, ali je "
        "fotografinja potem še naprej fotografirala trg.",
        structure="medtem ko + nedovršnik, … + dovršnik",
        rules=[
            "Za dogajanje v ozadju je pogosto primeren nedovršnik: čakal sem, opazoval sem.",
            "Za spremembo, ki premakne zgodbo naprej, uporabi na primer »priletel je«.",
        ],
        examples=[
            GrammarExample("Medtem ko smo čakali na sončni vzhod, je začelo snežiti."),
            GrammarExample("Ravno sem menjala objektiv, ko je mimo stekla srna."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Medtem ko sem nastavljal ostrino je ptica odletela.",
                "Medtem ko sem nastavljal ostrino, je ptica odletela.",
                "Za odvisnikom, ki opisuje dogajanje v ozadju, napišemo vejico.",
            ),
        ],
        related=["sl-prefixed-aspect-b1", "sl-aspect-result-b1", "sl-time-links-b1"],
    ),
    GrammarTopic(
        "sl-aspect-result-b1",
        "Izbirati ali izbrati: postopek in rezultat",
        "B1",
        "Glagolski vid",
        "Povemo, koliko časa smo se s čim ukvarjali in ali smo dosegli cilj.",
        "»Ves večer sem izbiral posnetke« opisuje delo. Morda sem izbor dokončal, morda "
        "ne. »Izbral sem šest posnetkov« pove, kakšen je bil rezultat. V pripovedi lahko "
        "oba podatka povežemo.",
        structure="eno uro sem izbiral / v eni uri sem izbral",
        rules=[
            "Za trajanje dela vprašaj »Kako dolgo?«: eno uro, vse dopoldne.",
            "Za čas do rezultata vprašaj »V kolikšnem času?«: v eni uri, v enem dnevu.",
        ],
        examples=[
            GrammarExample("Fotografije sem urejala ves konec tedna, pa še nisem končala."),
            GrammarExample("V desetih minutah sem uredila vse portrete."),
        ],
        common_mistakes=[
            GrammarMistake(
                "V eno uro sem izbrala fotografije za razstavo.",
                "V eni uri sem izbrala fotografije za razstavo.",
                "Čas do rezultata tu izrazimo z »v« in mestnikom: v eni uri.",
            ),
        ],
        related=["sl-narrative-aspect-b1", "sl-time-links-b1"],
    ),
    GrammarTopic(
        "sl-time-links-b1",
        "Preden, potem ko in medtem ko",
        "B1",
        "Časovni odvisnik",
        "Z vezniki uredimo dogodke po času, tudi kadar jih pripovedujemo v drugačnem vrstnem redu.",
        "»Preden sem odšla, sem ugasnila luč« in »Potem ko sem ugasnila luč, sem odšla« "
        "opisujeta isto zaporedje. Pri »Medtem ko sem ugašala luč, je zazvonil telefon« "
        "se dejanji časovno prekrivata.",
        structure="preden …, … / potem ko …, … / medtem ko …, …",
        rules=[
            "»Preden« uvaja poznejši dogodek, »potem ko« pa zgodnejšega.",
            "Kadar je »medtem ko« en veznik za sočasnost, med besedama ne piši vejice.",
        ],
        examples=[
            GrammarExample("Preden sem izbrisal posnetke, sem naredil varnostno kopijo."),
            GrammarExample("Potem ko smo obesili slike, smo odprli vrata obiskovalcem."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Medtem, ko je Eva brala napise, sem fotografiral dvorano.",
                "Medtem ko je Eva brala napise, sem fotografiral dvorano.",
                "Na začetku tega časovnega odvisnika sta besedi »medtem ko« povezani.",
            ),
        ],
        related=["sl-narrative-aspect-b1", "sl-aspect-result-b1"],
    ),
    GrammarTopic(
        "sl-dual-agreement-b1",
        "Dvojina v paru: s sestro sva pripravili",
        "B1",
        "Ujemanje",
        "Pri skupnem dejanju dveh oseb uskladimo pomožni glagol in obliko na -l.",
        "Če Ana govori o sebi in sestri, lahko reče »S sestro sva prodali omaro«. "
        "Če govori o sebi in bratu, reče »Z bratom sva prodala omaro«. V obeh primerih "
        "sta pri prodaji sodelovali dve osebi, med njima tudi govorka.",
        structure="midva sva prodala / medve sva prodali / onadva sta prodala / onidve sta prodali",
        rules=[
            "Če si del para, uporabi »sva«. Za drugi dve osebi uporabi »sta«.",
            "Za dve ženski uporabi »prodali«, za dva moška ali mešani par pa »prodala«.",
        ],
        examples=[
            GrammarExample("S prijateljico sva sami postavili stojnico.", note="Govori ženska."),
            GrammarExample("Tina in Jaka sta prinesla vsak svojo škatlo."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Maja in Iva sta razložila knjige.",
                "Maja in Iva sta razložili knjige.",
                "Za dve ženski imeni potrebujemo žensko dvojinsko obliko »razložili«.",
            ),
        ],
        related=["sl-dual-cases-b1", "sl-dual-pronouns-b1"],
    ),
    GrammarTopic(
        "sl-dual-cases-b1",
        "Dva izdelka, brez dveh izdelkov, z dvema izdelkoma",
        "B1",
        "Sklanjanje",
        "Števnik, pridevnik in samostalnik prilagodimo vlogi besedne zveze v stavku.",
        "Primerjaj »dva stara stola« in »dve stari mizi«. Po predlogu »brez« dobimo "
        "»brez dveh starih stolov« in »brez dveh starih miz«. Po predlogu »z« za družbo "
        "ali opremo pa se končnice spet razlikujejo: »z dvema stoloma«, »z dvema mizama«.",
        structure="dve stari mizi → brez dveh starih miz → z dvema starima mizama",
        rules=[
            "V rodilniku in mestniku je števnik »dveh«: brez dveh miz, na dveh mizah.",
            "V dajalniku in orodniku uporabi »dvema«: dvema kupcema, z dvema kupcema.",
        ],
        examples=[
            GrammarExample("Na dveh nizkih policah so stale igrače."),
            GrammarExample("Prišla sva z dvema velikima kovčkoma."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Prišel je z dvema starimi slikami.",
                "Prišel je z dvema starima slikama.",
                "Ob »dvema« sta tudi pridevnik in samostalnik v dvojini.",
            ),
        ],
        related=["sl-dual-agreement-b1", "sl-dual-pronouns-b1"],
    ),
    GrammarTopic(
        "sl-dual-pronouns-b1",
        "Dvojinski zaimki: naju, nama, vama, ju in jima",
        "B1",
        "Osebni zaimki",
        "Pri dogovoru ločimo, ali govorimo o svojem paru, nagovarjamo par ali omenjamo druga dva.",
        "Na vprašanje »Koga so povabili?« odgovorimo »Naju«. Na vprašanje »Komu so dali "
        "stojnico?« odgovorimo »Nama«. O drugih dveh lahko rečemo »Vidim ju« in »Pomagam "
        "jima«. Po predlogu uporabimo daljšo obliko: »Grem z njima.«",
        structure="koga? naju, vaju, ju / komu? nama, vama, jima / s kom? z nama, z vama, z njima",
        rules=[
            "Za svoj par izberi »naju« ali »nama«, za sogovornika pa »vaju« ali »vama«.",
            "Kratki obliki »ju« in »jima« uporabi za dve drugi osebi ali stvari.",
        ],
        examples=[
            GrammarExample("Če naju boste potrebovali, nama pošljite sporočilo."),
            GrammarExample("Kupca še čakata. Ju vidiš? Odnesi jima račun, prosim."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Prodajalki sta nama pomagali, zato sva se ju zahvalila.",
                "Prodajalki sta nama pomagali, zato sva se jima zahvalila.",
                "Zahvalimo se komu, zato za dve prodajalki izberemo dajalnik »jima«.",
            ),
        ],
        related=["sl-dual-cases-b1", "sl-clitic-clusters-b1"],
    ),
    GrammarTopic(
        "sl-relative-ki-b1",
        "Opis z »ki«: cev, ki pušča",
        "B1",
        "Prilastkov odvisnik",
        "Z odvisnikom natančneje določimo osebo ali stvar, o kateri govorimo.",
        "»Cev je pod umivalnikom. Cev pušča.« Povedi povežemo: »Cev, ki pušča, je pod "
        "umivalnikom.« V odvisniku je cev osebek. »Ki« ostane enak, glagol pa se ravna "
        "po številu: »cevi, ki puščajo«.",
        structure="samostalnik + , ki + glagol + , …",
        rules=[
            "Kadar opisana stvar sama opravlja dejanje, ob »ki« ne ponovi osebka.",
            "Če se glavna poved po odvisniku nadaljuje, ga na obeh straneh loči z vejico.",
        ],
        examples=[
            GrammarExample("Ventil, ki zapira dotok vode, je za omarico."),
            GrammarExample("Iščem mojstra, ki popravlja stare pipe."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Cevi, ki vodi v kuhinjo, so stare.",
                "Cevi, ki vodijo v kuhinjo, so stare.",
                "Množinski osebek »cevi« zahteva množino tudi v odvisniku.",
            ),
        ],
        related=["sl-relative-pronouns-b1", "sl-relative-prepositions-b1"],
    ),
    GrammarTopic(
        "sl-relative-pronouns-b1",
        "Ki ga, ki jo, ki mu: predmet v odvisniku",
        "B1",
        "Prilastkov odvisnik",
        "Ko je opisana oseba ali stvar predmet v odvisniku, njen sklon pokažemo z zaimkom.",
        "»Mojster je zamenjal pipo« lahko skrajšamo v »Mojster jo je zamenjal«. "
        "Isti »jo« potrebujemo v zvezi »pipa, ki jo je mojster zamenjal«. V glavnem "
        "stavku je lahko pipa osebek, v odvisniku pa je predmet.",
        structure="ventil, ki ga … / pipa, ki jo … / mojster, ki mu …",
        rules=[
            "Vprašaj se po vlogi v odvisniku: zamenjati kaj? Pipo → ki jo …",
            "Če glagol zahteva dajalnik, uporabi dajalniško obliko: pisati komu? Mojstru → ki mu …",
        ],
        examples=[
            GrammarExample("Tesnilo, ki sem ga kupil včeraj, je premajhno."),
            GrammarExample("Vodovodarka, ki sem ji poslala slike, pride popoldne."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Pipa, ki smo kupili, še vedno kaplja.",
                "Pipa, ki smo jo kupili, še vedno kaplja.",
                "Pipo smo kupili mi. Predmet ženskega spola v odvisniku izrazi z »jo«.",
            ),
        ],
        related=["sl-relative-ki-b1", "sl-clitic-clusters-b1", "sl-relative-prepositions-b1"],
    ),
    GrammarTopic(
        "sl-relative-prepositions-b1",
        "S katerim, iz katere, na katero",
        "B1",
        "Prilastkov odvisnik",
        "Za predlogom uporabimo ustrezno obliko zaimka »kateri«.",
        "Iz »Govorila sem z mojstrom« nastane »mojster, s katerim sem govorila«. "
        "Predlog ostane po pomenu enak, njegovo obliko s ali z pa izberemo glede na "
        "naslednji glas. Pri »Voda teče iz cevi« dobimo »cev, iz katere teče voda«.",
        structure="s kom? s katerim / iz česa? iz katere / na kaj? na katero",
        rules=[
            "Spol in število določi opisani samostalnik, sklon pa zveza s predlogom v odvisniku.",
            "Za »iz« uporabi rodilnik, za »s« ali »z« v pomenu družbe pa orodnik.",
        ],
        examples=[
            GrammarExample("Pokazal sem mu spoj, iz katerega kaplja voda."),
            GrammarExample("To je številka, na katero lahko pokličete ob okvari."),
        ],
        common_mistakes=[
            GrammarMistake(
                "To je mojstrica, s kateri sem se dogovoril za popravilo.",
                "To je mojstrica, s katero sem se dogovoril za popravilo.",
                "Vprašamo se »s kom?« in za eno mojstrico uporabimo »s katero«.",
            ),
        ],
        related=["sl-relative-ki-b1", "sl-relative-pronouns-b1"],
    ),
    GrammarTopic(
        "sl-reported-speech-b1",
        "Premi in odvisni govor: povedala je, da …",
        "B1",
        "Poročanje",
        "Izjavo druge osebe povzamemo iz svojega zornega kota.",
        "V ponedeljek mi je Sara rekla: »Jutri ti bom odprla kolesarnico.« V torek zjutraj "
        "lahko povem: »Sara je rekla, da mi bo danes odprla kolesarnico.« Oseba, ki bo "
        "odprla vrata, in dan obiska ostaneta ista, čeprav uporabim druge besede.",
        structure="povedal je / sporočila je + , da + vsebina izjave",
        rules=[
            "Preveri, kdo je govoril in koga je nagovarjal. Temu prilagodi zaimke in glagol.",
            "Če se je dan spremenil, preveri izraze »danes«, »včeraj« in »jutri« ali navedi datum.",
        ],
        examples=[
            GrammarExample("Sosed je rekel, da bo sam odpeljal stare stole."),
            GrammarExample("Sosedi sta mi povedali, da sta že poklicali upravnika."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Eva je povedala, da bo jutri pride na sestanek.",
                "Eva je povedala, da bo jutri prišla na sestanek.",
                "Za prihodnjik v odvisniku ob »bo« uporabi »prišla«.",
            ),
        ],
        related=["sl-indirect-questions-b1", "sl-reported-requests-b1"],
    ),
    GrammarTopic(
        "sl-indirect-questions-b1",
        "Posredna vprašanja: ali, kdo, kdaj",
        "B1",
        "Poročanje",
        "Sogovorniku povemo, kaj je želel izvedeti nekdo drug.",
        "Iz »Je klet odklenjena?« dobimo »Vprašal je, ali je klet odklenjena«. Če je v "
        "vprašanju že vprašalnica, jo ohranimo: »Kdaj pride čistilka?« postane »Vprašal "
        "je, kdaj pride čistilka.«",
        structure="vprašala je, ali … / zanima ga, kdo … / ali veš, kdaj …?",
        rules=[
            "Če je pričakovan odgovor »da« ali »ne«, lahko vprašanje uvedeš z »ali«.",
            "Končno ločilo izberi po glavni povedi: »Veš, kdo pride?« in »Vem, kdo pride.«",
        ],
        examples=[
            GrammarExample("Soseda je vprašala, ali lahko na hodniku pusti voziček."),
            GrammarExample("Ali veste, kdo ima ključ od sušilnice?"),
        ],
        common_mistakes=[
            GrammarMistake(
                "Sosed je vprašal, da kdaj bodo odpeljali omare.",
                "Sosed je vprašal, kdaj bodo odpeljali omare.",
                "Pri poročanju o tem vprašanju zadošča vprašalnica »kdaj«.",
            ),
        ],
        related=["sl-reported-speech-b1", "sl-reported-requests-b1"],
    ),
    GrammarTopic(
        "sl-reported-requests-b1",
        "Kako prenesemo prošnjo z »naj«",
        "B1",
        "Poročanje",
        "Pri prenosu prošnje pojasnimo, kdo naj kaj naredi.",
        "Upravnik je rekel stanovalcem: »Umaknite kolesa.« Če sem med stanovalci, lahko "
        "povem »Upravnik nas je prosil, naj umaknemo kolesa«. Če govorim o stanovalcih "
        "drugega bloka, rečem »Prosil jih je, naj umaknejo kolesa«.",
        structure="prosil me je, naj zaprem / prosil nas je, naj zapremo",
        rules=[
            "Pri »prositi koga« z zaimkom pokaži, komu je bila prošnja namenjena.",
            "Za »naj« prilagodi glagol osebi, ki naj dejanje opravi: naj počakam, naj počakajo.",
        ],
        examples=[
            GrammarExample("Soseda me je prosila, naj ji pridržim vrata."),
            GrammarExample("Prosili smo ju, naj po sestanku pospravita stole."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Prosili so nas, naj zakleniti kolesarnico.",
                "Prosili so nas, naj zaklenemo kolesarnico.",
                "Ker moramo zakleniti mi, za »naj« uporabimo obliko »zaklenemo«.",
            ),
        ],
        related=["sl-reported-speech-b1", "sl-indirect-questions-b1", "sl-dual-pronouns-b1"],
    ),
]
