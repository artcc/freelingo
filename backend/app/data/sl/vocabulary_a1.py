"""Slovenian A1 vocabulary for the seven guided units."""

from app.data._types import VocabularyEntry, VocabularySet

A1_SETS: list[VocabularySet] = [
    VocabularySet(
        "sl_first_words_a1",
        "A1",
        "Pozdravi, imena in prve besede",
        "a1-unit-1",
        [
            VocabularyEntry("živjo", "phrase", "Pozdrav med prijatelji.", "Živjo, Špela!"),
            VocabularyEntry(
                "dobro jutro", "phrase", "Pozdrav na začetku dneva.", "Dobro jutro, Ana!"
            ),
            VocabularyEntry(
                "dober dan", "phrase", "Vljuden pozdrav čez dan.", "Dober dan, gospa Kos!"
            ),
            VocabularyEntry(
                "dober večer", "phrase", "Pozdrav ob koncu dneva.", "Dober večer, gospod Žagar!"
            ),
            VocabularyEntry(
                "lahko noč", "phrase", "Želja pred spanjem.", "Lahko noč in lepe sanje!"
            ),
            VocabularyEntry("nasvidenje", "phrase", "Pozdrav ob odhodu.", "Nasvidenje, Pia!"),
            VocabularyEntry(
                "me veseli", "phrase", "Odgovor ob predstavitvi.", "Me veseli, jaz sem Rok."
            ),
            VocabularyEntry("ja", "phrase", "Beseda za pritrditev.", "Ja, to sem jaz."),
            VocabularyEntry("ne", "phrase", "Beseda za zanikanje ali zavrnitev.", "Ne, hvala."),
            VocabularyEntry("prosim", "phrase", "Vljudna beseda ob prošnji.", "Počasi, prosim."),
            VocabularyEntry("hvala", "phrase", "Tako se zahvalimo.", "Hvala za pomoč!"),
            VocabularyEntry(
                "oprostite", "phrase", "Vljudno opravičilo.", "Oprostite, malo zamujam."
            ),
            VocabularyEntry("še enkrat", "phrase", "Ponovno, znova.", "Še enkrat, prosim."),
            VocabularyEntry("počasi", "adverb", "Z majhno hitrostjo.", "Govorim počasi."),
            VocabularyEntry("ime", "noun", "Beseda, s katero te kličejo.", "Ime mi je Živa."),
            VocabularyEntry(
                "priimek", "noun", "Družinsko ime, na primer Novak.", "Moj priimek je Čeh."
            ),
            VocabularyEntry("črka", "noun", "Znak v abecedi.", "Prva črka imena Špela je Š."),
            VocabularyEntry("beseda", "noun", "Del povedi s pomenom.", "Kaj pomeni ta beseda?"),
            VocabularyEntry(
                "jezik", "noun", "Besede in pravila za sporazumevanje.", "Kateri jezik govoriš?"
            ),
            VocabularyEntry(
                "Slovenija", "noun", "Država z glavnim mestom Ljubljana.", "Slovenija je v Evropi."
            ),
            VocabularyEntry(
                "slovenščina", "noun", "Jezik, ki ga govorijo Slovenci.", "Učim se slovenščino."
            ),
            VocabularyEntry(
                "biti", "verb", "S tem glagolom poveš, kdo si ali kje si.", "Sem Žan. Kdo si ti?"
            ),
            VocabularyEntry("jaz", "pronoun", "Tako govorim o sebi.", "Jaz sem Mojca."),
            VocabularyEntry("ti", "pronoun", "Tako nagovorim prijatelja.", "Si ti Jaka?"),
            VocabularyEntry(
                "midva",
                "pronoun",
                "Jaz in še ena oseba. Vsaj eden od naju je moški.",
                "Midva sva Jan in Eva.",
            ),
            VocabularyEntry(
                "mi", "pronoun", "Govorec in vsaj še dve osebi.", "Mi smo Ana, Erik in Tim."
            ),
            VocabularyEntry(
                "črkovati", "verb", "Povedati besedo po črkah.", "Črkujem ime: M, a, j, a."
            ),
            VocabularyEntry(
                "razumeti", "verb", "Vedeti, kaj kdo pove.", "Razumem samo nekaj besed."
            ),
        ],
    ),
    VocabularySet(
        "sl_family_a1",
        "A1",
        "Družina, prijatelji in ljudje okoli mene",
        "a1-unit-2",
        [
            VocabularyEntry(
                "družina", "noun", "Na primer starši in njihovi otroci.", "To je moja družina."
            ),
            VocabularyEntry("mama", "noun", "Ženska, ki ima otroka.", "Mama je doma."),
            VocabularyEntry("oče", "noun", "Moški, ki ima otroka.", "Oče je učitelj."),
            VocabularyEntry(
                "starši", "noun", "Ljudje, ki imajo otroke.", "Starši čakajo pred šolo."
            ),
            VocabularyEntry(
                "sestra",
                "noun",
                "Dekle ali ženska, s katero imaš skupnega starša.",
                "To je moja sestra Ana.",
            ),
            VocabularyEntry(
                "brat",
                "noun",
                "Fant ali moški, s katerim imaš skupnega starša.",
                "Brata sta doma.",
            ),
            VocabularyEntry("otrok", "noun", "Človek, ki še ni odrasel.", "Otroci so v šoli."),
            VocabularyEntry("sin", "noun", "Moški otrok svojih staršev.", "To je njen sin Tine."),
            VocabularyEntry(
                "hči", "noun", "Ženski otrok svojih staršev.", "Njuna hči je učiteljica."
            ),
            VocabularyEntry("babica", "noun", "Mama tvoje mame ali očeta.", "Babica je na vrtu."),
            VocabularyEntry("dedek", "noun", "Oče tvoje mame ali očeta.", "Dedek je že tu."),
            VocabularyEntry("teta", "noun", "Sestra tvoje mame ali očeta.", "Teta živi v Celju."),
            VocabularyEntry("stric", "noun", "Brat tvoje mame ali očeta.", "Stric je na obisku."),
            VocabularyEntry(
                "prijatelj",
                "noun",
                "Fant ali moški, s katerim se rad družiš.",
                "Luka je moj prijatelj.",
            ),
            VocabularyEntry(
                "prijateljica",
                "noun",
                "Dekle ali ženska, s katero se rada družiš.",
                "Maja in Pia sta prijateljici.",
            ),
            VocabularyEntry("sosed", "noun", "Moški, ki živi blizu tebe.", "Bine je naš sosed."),
            VocabularyEntry("soseda", "noun", "Ženska, ki živi blizu tebe.", "Soseda je doma."),
            VocabularyEntry("moški", "noun", "Odrasel človek moškega spola.", "Kdo je ta moški?"),
            VocabularyEntry(
                "ženska", "noun", "Odrasla oseba ženskega spola.", "Ženski sta sestri."
            ),
            VocabularyEntry("fant", "noun", "Mlad moški.", "Tisti fant je moj brat."),
            VocabularyEntry("dekle", "noun", "Mlada ženska.", "Kdo je to dekle?"),
            VocabularyEntry("učitelj", "noun", "Moški, ki poučuje.", "Naš učitelj je iz Kopra."),
            VocabularyEntry(
                "učiteljica", "noun", "Ženska, ki poučuje.", "Učiteljica je v razredu."
            ),
            VocabularyEntry("učenec", "noun", "Fant, ki hodi v šolo.", "Jan je nov učenec."),
            VocabularyEntry("šola", "noun", "Kraj, kjer poteka pouk.", "To je naša šola."),
            VocabularyEntry(
                "fotografija", "noun", "Slika, posneta s fotoaparatom.", "To je stara fotografija."
            ),
            VocabularyEntry("kdo", "pronoun", "S to besedo vprašamo po osebi.", "Kdo sta vidva?"),
            VocabularyEntry("tukaj", "adverb", "Na tem mestu.", "Tukaj sta obe sestri."),
        ],
    ),
    VocabularySet(
        "sl_home_a1",
        "A1",
        "Prostori, stvari in življenje doma",
        "a1-unit-3",
        [
            VocabularyEntry("dom", "noun", "Kraj, kjer živimo.", "Tu je najin dom."),
            VocabularyEntry("hiša", "noun", "Stavba, v kateri živijo ljudje.", "Hiša je velika."),
            VocabularyEntry(
                "stanovanje", "noun", "Prostori za bivanje v stavbi.", "Stanovanje ima dve sobi."
            ),
            VocabularyEntry("soba", "noun", "Prostor v stanovanju.", "Čigava je ta soba?"),
            VocabularyEntry("kuhinja", "noun", "Prostor za pripravo hrane.", "Kuhinja je na levi."),
            VocabularyEntry("kopalnica", "noun", "Prostor, kjer se umivamo.", "Kje je kopalnica?"),
            VocabularyEntry("spalnica", "noun", "Soba, v kateri spimo.", "To je najina spalnica."),
            VocabularyEntry("okno", "noun", "Skozenj vidimo iz hiše.", "Obe okni sta odprti."),
            VocabularyEntry("vrata", "noun", "Skoznje pridemo v sobo.", "Vrata so zaprta."),
            VocabularyEntry("miza", "noun", "Kos pohištva, za katerim jemo.", "Miza je velika."),
            VocabularyEntry("stol", "noun", "Kos pohištva za sedenje.", "Ta stol je moj."),
            VocabularyEntry("postelja", "noun", "Kos pohištva za spanje.", "Postelja je mehka."),
            VocabularyEntry("omara", "noun", "Pohištvo za shranjevanje stvari.", "Omara je polna."),
            VocabularyEntry("luč", "noun", "Z njo osvetlimo prostor.", "Luč še gori."),
            VocabularyEntry("ključ", "noun", "Z njim odklenemo vrata.", "Je to tvoj ključ?"),
            VocabularyEntry("torba", "noun", "V njej nosimo stvari.", "Moja torba je tu."),
            VocabularyEntry("knjiga", "noun", "Vezani listi z besedilom.", "Knjiga je tvoja."),
            VocabularyEntry("telefon", "noun", "Naprava za klice.", "Tvoj telefon zvoni."),
            VocabularyEntry("moj", "pronoun", "Pripada meni.", "To je moj stol."),
            VocabularyEntry("tvoj", "pronoun", "Pripada tebi.", "Je to tvoj dom?"),
            VocabularyEntry("najin", "pronoun", "Pripada nama dvema.", "To je najina hiša."),
            VocabularyEntry("kje", "adverb", "Tako vprašamo po kraju.", "Kje sta ključa?"),
            VocabularyEntry(
                "doma", "adverb", "V hiši ali stanovanju, kjer živiš.", "Danes sva doma."
            ),
            VocabularyEntry("tam", "adverb", "Na mestu, ki je malo dlje.", "Tam je tvoja soba."),
            VocabularyEntry("živeti", "verb", "Imeti nekje svoj dom.", "Živimo v Mariboru."),
            VocabularyEntry("kuhati", "verb", "Pripravljati toplo hrano.", "Danes kuhava skupaj."),
            VocabularyEntry("brati", "verb", "Spremljati napisane besede.", "Zvečer rada berem."),
            VocabularyEntry("delati", "verb", "Opravljati naloge v službi ali doma.", "Kje delaš?"),
        ],
    ),
    VocabularySet(
        "sl_week_a1",
        "A1",
        "Števila, dnevi in urnik",
        "a1-unit-4",
        [
            VocabularyEntry("nič", "numeral", "Število 0.", "Koda je nič, šest, nič."),
            VocabularyEntry("ena", "numeral", "Število 1 pri štetju.", "Ena, dve, tri, zdaj!"),
            VocabularyEntry("dve", "numeral", "Število 2 pri štetju.", "Tu sta dve okni."),
            VocabularyEntry("tri", "numeral", "Število 3.", "Ura je tri."),
            VocabularyEntry("štiri", "numeral", "Število 4.", "Koda je štiri, ena, dve."),
            VocabularyEntry("pet", "numeral", "Število 5.", "To je soba številka pet."),
            VocabularyEntry("šest", "numeral", "Število 6.", "Ura je šest zjutraj."),
            VocabularyEntry("sedem", "numeral", "Število 7.", "Teden ima sedem dni."),
            VocabularyEntry("osem", "numeral", "Število 8.", "Ura je že osem."),
            VocabularyEntry("devet", "numeral", "Število 9.", "Na vratih piše devet."),
            VocabularyEntry("deset", "numeral", "Število 10.", "Odmor traja deset minut."),
            VocabularyEntry("dan", "noun", "Čas od polnoči do polnoči.", "Kateri dan je danes?"),
            VocabularyEntry("teden", "noun", "Čas sedmih dni.", "Ta teden ne delam."),
            VocabularyEntry("ura", "noun", "Čas šestdesetih minut.", "Tečaj traja eno uro."),
            VocabularyEntry("ponedeljek", "noun", "Prvi dan v tednu.", "V ponedeljek sem doma."),
            VocabularyEntry("torek", "noun", "Dan po ponedeljku.", "V torek delava."),
            VocabularyEntry("sreda", "noun", "Dan med torkom in četrtkom.", "V sredo imam čas."),
            VocabularyEntry("četrtek", "noun", "Dan pred petkom.", "Danes je četrtek."),
            VocabularyEntry("petek", "noun", "Dan med četrtkom in soboto.", "V petek je tečaj."),
            VocabularyEntry("sobota", "noun", "Dan po petku.", "V soboto ne delamo."),
            VocabularyEntry("nedelja", "noun", "Zadnji dan v tednu.", "V nedeljo smo doma."),
            VocabularyEntry("zjutraj", "adverb", "Na začetku dneva.", "Zjutraj berem."),
            VocabularyEntry("zvečer", "adverb", "Ob koncu dneva.", "Zvečer kuhava."),
            VocabularyEntry("danes", "adverb", "Na dan, ko govorimo.", "Danes je sreda."),
            VocabularyEntry("jutri", "adverb", "Naslednji dan po današnjem.", "Jutri imam tečaj."),
            VocabularyEntry("čas", "noun", "Kar merimo z uro.", "Kdaj imaš čas?"),
            VocabularyEntry("tečaj", "noun", "Več ur pouka o isti temi.", "Tečaj je ob šestih."),
            VocabularyEntry(
                "urnik", "noun", "Razpored dejavnosti po urah.", "Na urniku sta dve uri pouka."
            ),
        ],
    ),
    VocabularySet(
        "sl_snacks_a1",
        "A1",
        "Hrana, pijača in plačilo",
        "a1-unit-5",
        [
            VocabularyEntry("kruh", "noun", "Pečena hrana iz moke in vode.", "Kupim svež kruh."),
            VocabularyEntry(
                "sendvič", "noun", "Dve rezini kruha z nadevom.", "En sendvič s sirom, prosim."
            ),
            VocabularyEntry("sir", "noun", "Mlečni izdelek v kosih ali rezinah.", "Jem sir."),
            VocabularyEntry(
                "juha", "noun", "Tekoča jed, navadno topla.", "Naročim zelenjavno juho."
            ),
            VocabularyEntry("solata", "noun", "Jed iz sveže zelenjave.", "Želim še solato."),
            VocabularyEntry("jabolko", "noun", "Okrogel sadež z jablane.", "Jem rdeče jabolko."),
            VocabularyEntry(
                "hruška", "noun", "Sladek sadež, ki je pri peclju ožji.", "Kupim dve hruški."
            ),
            VocabularyEntry(
                "banana", "noun", "Ukrivljen sadež z rumeno lupino.", "Banana je zrela."
            ),
            VocabularyEntry("voda", "noun", "Bistra tekočina, ki jo pijemo.", "Pijem mrzlo vodo."),
            VocabularyEntry("mleko", "noun", "Bela tekočina, ki jo daje krava.", "Mleko je toplo."),
            VocabularyEntry("sok", "noun", "Pijača iz sadja ali zelenjave.", "Dva soka, prosim."),
            VocabularyEntry(
                "čaj", "noun", "Napitek iz listov, cvetov ali sadja.", "Pijem topel čaj."
            ),
            VocabularyEntry("kava", "noun", "Temen napitek iz praženih zrn.", "Eno kavo, prosim."),
            VocabularyEntry("malica", "noun", "Manjši obrok med delom.", "Čas je za malico."),
            VocabularyEntry("topel", "adjective", "Nekaj med hladnim in vročim.", "Juha je topla."),
            VocabularyEntry("hladen", "adjective", "Z nizko temperaturo.", "Sok je hladen."),
            VocabularyEntry(
                "velik", "adjective", "Tak, ki zavzame precej prostora.", "To je velik sendvič."
            ),
            VocabularyEntry(
                "majhen", "adjective", "Tak, ki zavzame malo prostora.", "Jem majhno jabolko."
            ),
            VocabularyEntry(
                "svež", "adjective", "Pravkar pripravljen ali nabran.", "Kruh je svež."
            ),
            VocabularyEntry("jesti", "verb", "Žvečiti in požirati hrano.", "Kaj ješ za malico?"),
            VocabularyEntry("piti", "verb", "Požirati tekočino.", "Pijeva čaj."),
            VocabularyEntry("kupiti", "verb", "Dobiti kaj za denar.", "Na tržnici kupim sadje."),
            VocabularyEntry(
                "naročiti", "verb", "Povedati, kaj naj prinesejo.", "Naročiva dve kavi."
            ),
            VocabularyEntry("cena", "noun", "Znesek, ki ga je treba plačati.", "Kakšna je cena?"),
            VocabularyEntry("evro", "noun", "Denarna enota v Sloveniji.", "Čaj stane dva evra."),
            VocabularyEntry("stati", "verb", "Imeti določeno ceno.", "Koliko stane sendvič?"),
            VocabularyEntry("plačati", "verb", "Dati denar za nakup.", "Plačam s kartico."),
            VocabularyEntry("račun", "noun", "Zapis nakupa in cene.", "Prosim za račun."),
        ],
    ),
    VocabularySet(
        "sl_town_a1",
        "A1",
        "Mesto, prevoz in pot",
        "a1-unit-6",
        [
            VocabularyEntry("mesto", "noun", "Večje naselje z ulicami.", "Gremo v mesto."),
            VocabularyEntry("cesta", "noun", "Pot za vozila.", "Cesta je zaprta."),
            VocabularyEntry(
                "ulica", "noun", "Pot med hišami v naselju.", "Kako se imenuje ta ulica?"
            ),
            VocabularyEntry("trg", "noun", "Odprt prostor med stavbami.", "Greva na glavni trg."),
            VocabularyEntry("park", "noun", "Zelen prostor za sprehode.", "Otroci gredo v park."),
            VocabularyEntry("most", "noun", "Po njem pridemo čez reko.", "Tu je most čez Dravo."),
            VocabularyEntry(
                "križišče", "noun", "Kraj, kjer se srečajo ceste.", "Križišče je blizu."
            ),
            VocabularyEntry(
                "semafor", "noun", "Luč, ki ureja promet.", "Na semaforju je zelena luč."
            ),
            VocabularyEntry(
                "postaja",
                "noun",
                "Kraj, od koder vozijo vlaki ali avtobusi.",
                "Kje je železniška postaja?",
            ),
            VocabularyEntry(
                "postajališče",
                "noun",
                "Mesto, kjer avtobus pobere potnike.",
                "To je naše postajališče.",
            ),
            VocabularyEntry("vlak", "noun", "Vozilo, ki vozi po tirih.", "Ta vlak gre v Maribor."),
            VocabularyEntry(
                "avtobus", "noun", "Veliko cestno vozilo za potnike.", "Čakam avtobus."
            ),
            VocabularyEntry(
                "vozovnica", "noun", "Dokazilo o plačani vožnji.", "Imam dve vozovnici."
            ),
            VocabularyEntry("kolo", "noun", "Vozilo na pedale.", "Kje je moje kolo?"),
            VocabularyEntry(
                "avto", "noun", "Manjše motorno vozilo za osebni prevoz.", "Avto je doma."
            ),
            VocabularyEntry("pošta", "noun", "Tam oddamo pismo ali paket.", "Grem na pošto."),
            VocabularyEntry(
                "trgovina", "noun", "Prostor, kjer kupujemo stvari.", "Trgovina je odprta."
            ),
            VocabularyEntry(
                "tržnica", "noun", "Prostor s stojnicami za hrano.", "Greva na tržnico."
            ),
            VocabularyEntry("zemljevid", "noun", "Risba krajev in poti.", "Imate zemljevid mesta?"),
            VocabularyEntry("iti", "verb", "Premikati se proti cilju.", "Kam gresta?"),
            VocabularyEntry("zaviti", "verb", "Spremeniti smer poti.", "Pri mostu zaviješ levo."),
            VocabularyEntry("kam", "adverb", "Tako vprašamo po cilju poti.", "Kam gre ta avtobus?"),
            VocabularyEntry("domov", "adverb", "Proti kraju, kjer živiš.", "Po tečaju grem domov."),
            VocabularyEntry("peš", "adverb", "S hojo, brez vozila.", "Na trg greva peš."),
            VocabularyEntry("naravnost", "adverb", "Naprej brez zavijanja.", "Greš naravnost."),
            VocabularyEntry("levo", "adverb", "V smeri leve roke.", "Pri parku zavijem levo."),
            VocabularyEntry(
                "desno", "adverb", "V smeri desne roke.", "Najprej desno, potem naravnost."
            ),
            VocabularyEntry("blizu", "adverb", "Na majhni razdalji.", "Ali je postaja blizu?"),
        ],
    ),
    VocabularySet(
        "sl_basic_needs_a1",
        "A1",
        "Telo, počutje in pomoč",
        "a1-unit-7",
        [
            VocabularyEntry(
                "pomoč", "noun", "Kar naredimo za koga v težavah.", "Potrebujem pomoč."
            ),
            VocabularyEntry("zdravnik", "noun", "Moški, ki zdravi ljudi.", "Pokličite zdravnika."),
            VocabularyEntry("zdravnica", "noun", "Ženska, ki zdravi ljudi.", "Zdravnica je že tu."),
            VocabularyEntry("lekarna", "noun", "Kraj, kjer dobimo zdravila.", "Kje je lekarna?"),
            VocabularyEntry("zdravilo", "noun", "Sredstvo proti bolezni.", "To je moje zdravilo."),
            VocabularyEntry(
                "bolnišnica",
                "noun",
                "Ustanova, kjer bolniki ostanejo na zdravljenju.",
                "Grem v bolnišnico.",
            ),
            VocabularyEntry(
                "reševalec", "noun", "Človek, ki nudi nujno pomoč.", "Reševalec je tu."
            ),
            VocabularyEntry(
                "glava", "noun", "Del telesa z obrazom in možgani.", "Zelo me boli glava."
            ),
            VocabularyEntry(
                "grlo", "noun", "Del vratu, kjer nastaja glas.", "Ko govorim, me boli grlo."
            ),
            VocabularyEntry("zob", "noun", "Trd del v ustih za grizenje.", "Boli me en zob."),
            VocabularyEntry(
                "trebuh", "noun", "Del telesa med prsmi in nogami.", "Ali te boli trebuh?"
            ),
            VocabularyEntry("roka", "noun", "Del telesa od rame do prstov.", "Desna roka me boli."),
            VocabularyEntry("noga", "noun", "Del telesa, s katerim hodimo.", "Bolita me obe nogi."),
            VocabularyEntry("hrbet", "noun", "Zadnji del trupa.", "Ko sedim, me boli hrbet."),
            VocabularyEntry("bolan", "adjective", "Tak, ki ni zdrav.", "Danes sem bolna."),
            VocabularyEntry("utrujen", "adjective", "Tak, ki potrebuje počitek.", "Utrujena sva."),
            VocabularyEntry("lačen", "adjective", "Tak, ki čuti potrebo po hrani.", "Lačna sem."),
            VocabularyEntry("žejen", "adjective", "Tak, ki potrebuje pijačo.", "Žejen sem."),
            VocabularyEntry("slabo", "adverb", "Tako, da se ne počutiš prijetno.", "Slabo mi je."),
            VocabularyEntry("dobro", "adverb", "Tako, da je vse v redu.", "Zdaj se počutim dobro."),
            VocabularyEntry("vročina", "noun", "Povišana telesna temperatura.", "Imam vročino."),
            VocabularyEntry("boleti", "verb", "Povzročati bolečino.", "Kaj vas boli?"),
            VocabularyEntry("počivati", "verb", "Nabirati si moči brez napora.", "Zdaj počivam."),
            VocabularyEntry("spati", "verb", "Počivati in ne biti buden.", "Otrok že spi."),
            VocabularyEntry("pomagati", "verb", "Olajšati komu delo ali težavo.", "Lahko pomagam?"),
            VocabularyEntry(
                "potrebovati", "verb", "Nekaj je zate nujno.", "Za pot potrebujem zemljevid."
            ),
            VocabularyEntry("želeti", "verb", "Hoteti kaj imeti ali narediti.", "Želim iti domov."),
            VocabularyEntry("morati", "verb", "Imeti obveznost.", "Morava na pregled."),
        ],
    ),
]
