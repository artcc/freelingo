"""Estonian A1 vocabulary for the seven guided units."""

from app.data._types import VocabularyEntry, VocabularySet

A1_SETS: list[VocabularySet] = [
    VocabularySet(
        "et_first_words_a1",
        "A1",
        "Tervitused, nimed ja esimesed sõnad",
        "a1-unit-1",
        [
            VocabularyEntry("tere", "phrase", "Tavaline tervitus.", "Tere, Ülle!"),
            VocabularyEntry(
                "tere hommikust", "phrase", "Tervitus päeva alguses.", "Tere hommikust, õpetaja!"
            ),
            VocabularyEntry("tere päevast", "phrase", "Viisakas tervitus päeval.", "Tere päevast!"),
            VocabularyEntry("tere õhtust", "phrase", "Tervitus päeva lõpus.", "Tere õhtust, Mari!"),
            VocabularyEntry("head aega", "phrase", "Soov lahkumisel.", "Head aega, Jüri!"),
            VocabularyEntry("head ööd", "phrase", "Soov enne magamaminekut.", "Head ööd, ema!"),
            VocabularyEntry("nägemist", "phrase", "Nii jätame hüvasti.", "Aitäh ja nägemist!"),
            VocabularyEntry("jah", "phrase", "Jaatav vastus.", "Jah, see on õige."),
            VocabularyEntry("ei", "phrase", "Eitav vastus.", "Ei, aitäh."),
            VocabularyEntry("aitäh", "phrase", "Sõna, millega tänan.", "Suur aitäh abi eest!"),
            VocabularyEntry("palun", "phrase", "Viisakas sõna soovi juures.", "Üks hetk, palun."),
            VocabularyEntry("vabandust", "phrase", "Nii palun andeks.", "Vabandust, ma hilinen."),
            VocabularyEntry("veel kord", "phrase", "Uuesti, üks kord lisaks.", "Veel kord, palun."),
            VocabularyEntry("aeglaselt", "adverb", "Rahulikus tempos.", "Ma loen aeglaselt."),
            VocabularyEntry("nimi", "noun", "Sõna, millega kedagi kutsume.", "Minu nimi on Õnne."),
            VocabularyEntry(
                "eesnimi", "noun", "Isiklik nimi, näiteks Katrin.", "Mu eesnimi on Eve."
            ),
            VocabularyEntry(
                "perekonnanimi",
                "noun",
                "Nimi, mis on tihti pereliikmetel ühine.",
                "Mu perekonnanimi on Kask.",
            ),
            VocabularyEntry("täht", "noun", "Kirjamärk tähestikus.", "Sõnas öö on kaks tähte."),
            VocabularyEntry("sõna", "noun", "Tähendusega keeleüksus.", "Mis sõna see on?"),
            VocabularyEntry("keel", "noun", "Sõnad ja reeglid suhtlemiseks.", "Mis keel see on?"),
            VocabularyEntry("Eesti", "noun", "Riik, mille pealinn on Tallinn.", "Eesti on siin."),
            VocabularyEntry("eesti keel", "phrase", "Eesti riigikeel.", "Ma õpin eesti keelt."),
            VocabularyEntry("õppima", "verb", "Uusi teadmisi või oskusi saama.", "Õpin uusi sõnu."),
            VocabularyEntry("kuulama", "verb", "Helidele tähelepanu pöörama.", "Kuulan õpetajat."),
            VocabularyEntry("ütlema", "verb", "Midagi sõnadega väljendama.", "Ütlen oma nime."),
            VocabularyEntry("lugema", "verb", "Kirjutatud sõnu jälgima.", "Loen teksti valjusti."),
            VocabularyEntry(
                "kirjutama", "verb", "Tähti ja sõnu kirja panema.", "Kirjutan oma nime."
            ),
            VocabularyEntry("kordama", "verb", "Midagi uuesti tegema.", "Kordan seda sõna."),
        ],
    ),
    VocabularySet(
        "et_people_a1",
        "A1",
        "Mina ja inimesed minu ümber",
        "a1-unit-2",
        [
            VocabularyEntry("mina", "pronoun", "Nii räägin endast.", "Mina olen Kadri."),
            VocabularyEntry(
                "sina", "pronoun", "Nii pöördun ühe sõbra poole.", "Kas sina oled Märt?"
            ),
            VocabularyEntry("tema", "pronoun", "Üks inimene, kellest räägin.", "Tema on õpetaja."),
            VocabularyEntry("meie", "pronoun", "Mina ja veel keegi.", "Meie oleme õed."),
            VocabularyEntry("teie", "pronoun", "Nii pöördun rühma poole.", "Kas teie olete õed?"),
            VocabularyEntry(
                "nemad", "pronoun", "Mitu inimest, kellest räägin.", "Nemad on sõbrad."
            ),
            VocabularyEntry("olema", "verb", "Näitab, kes või kus keegi on.", "Ma olen siin."),
            VocabularyEntry(
                "pere",
                "noun",
                "Lähedased inimesed, näiteks vanemad ja lapsed.",
                "See on meie pere.",
            ),
            VocabularyEntry("ema", "noun", "Lapse naissoost vanem.", "See on Mari ema."),
            VocabularyEntry("isa", "noun", "Lapse meessoost vanem.", "Jaan on Karli isa."),
            VocabularyEntry(
                "laps", "noun", "Inimene, kes ei ole veel täiskasvanu.", "Laps on siin."
            ),
            VocabularyEntry("poeg", "noun", "Vanemate meessoost laps.", "See on minu poeg Tõnu."),
            VocabularyEntry("tütar", "noun", "Vanemate naissoost laps.", "Ene on Anne tütar."),
            VocabularyEntry(
                "vend", "noun", "Poiss või mees, kellega mul on ühine vanem.", "Mu vend on Oskar."
            ),
            VocabularyEntry(
                "õde", "noun", "Tüdruk või naine, kellega mul on ühine vanem.", "Liis on mu õde."
            ),
            VocabularyEntry("vanaema", "noun", "Ema või isa ema.", "Vanaema nimi on Helmi."),
            VocabularyEntry("vanaisa", "noun", "Ema või isa isa.", "Vanaisa on Tartust."),
            VocabularyEntry(
                "sõber", "noun", "Lähedane inimene, keda usaldan.", "Riin on hea sõber."
            ),
            VocabularyEntry(
                "naaber", "noun", "Inimene, kes elab minu kõrval.", "See on mu naaber."
            ),
            VocabularyEntry(
                "õpetaja", "noun", "Inimene, kes annab tunde.", "Õpetaja nimi on Aino."
            ),
            VocabularyEntry(
                "õpilane", "noun", "Laps või noor, kes käib koolis.", "Ma olen õpilane."
            ),
            VocabularyEntry("mees", "noun", "Meessoost täiskasvanu.", "Kes see mees on?"),
            VocabularyEntry("naine", "noun", "Naissoost täiskasvanu.", "See naine on õpetaja."),
            VocabularyEntry("poiss", "noun", "Meessoost laps.", "Poiss on mu naabri poeg."),
            VocabularyEntry("tüdruk", "noun", "Naissoost laps.", "See tüdruk on mu õde."),
            VocabularyEntry("pilt", "noun", "Foto või joonistus.", "See on meie pere pilt."),
            VocabularyEntry("kes", "pronoun", "Küsisõna inimese kohta.", "Kes on pildil?"),
            VocabularyEntry("mis", "pronoun", "Küsisõna asja kohta.", "Mis see on?"),
        ],
    ),
    VocabularySet(
        "et_home_a1",
        "A1",
        "Kodu, asjad ja tegevused",
        "a1-unit-3",
        [
            VocabularyEntry("kodu", "noun", "Koht, kus ma elan.", "Meie kodu on Pärnus."),
            VocabularyEntry("maja", "noun", "Hoone, kus saab elada või töötada.", "Maja on suur."),
            VocabularyEntry("korter", "noun", "Eraldi eluruum majas.", "Meie korter on väike."),
            VocabularyEntry("tuba", "noun", "Üks ruum kodus.", "Need on laste toad."),
            VocabularyEntry("köök", "noun", "Ruum, kus tehakse süüa.", "Köögis on suur laud."),
            VocabularyEntry("vannituba", "noun", "Ruum, kus saab pesta.", "Vannitoa uks on lahti."),
            VocabularyEntry(
                "magamistuba", "noun", "Ruum öiseks puhkuseks.", "Siin on magamistuba."
            ),
            VocabularyEntry("laud", "noun", "Mööbliese, mille ääres sööme.", "Laud on akna all."),
            VocabularyEntry("tool", "noun", "Seljatoega iste ühele inimesele.", "Toolid on uued."),
            VocabularyEntry("voodi", "noun", "Mööbliese magamiseks.", "Voodi on seina ääres."),
            VocabularyEntry("uks", "noun", "Selle kaudu pääseme tuppa.", "Uks on kinni."),
            VocabularyEntry("aken", "noun", "Klaasiga ava seinas.", "Aknad on lahti."),
            VocabularyEntry("kapp", "noun", "Mööbliese asjade hoidmiseks.", "Kapis on riided."),
            VocabularyEntry("võti", "noun", "Sellega saab lukku avada.", "Need on minu võtmed."),
            VocabularyEntry(
                "raamat", "noun", "Kaaned ja nende vahel leheküljed.", "Loen raamatut."
            ),
            VocabularyEntry("kott", "noun", "Selles kannan oma asju.", "Kus mu kott on?"),
            VocabularyEntry("telefon", "noun", "Seade, millega helistame.", "Telefon on laual."),
            VocabularyEntry("uus", "adjective", "Alles hiljuti saadud või tehtud.", "Kapp on uus."),
            VocabularyEntry(
                "suur", "adjective", "Selline, mis võtab palju ruumi.", "Tuba on suur."
            ),
            VocabularyEntry(
                "väike", "adjective", "Selline, mis võtab vähe ruumi.", "Köök on väike."
            ),
            VocabularyEntry("kodus", "adverb", "Oma elukohas.", "Täna töötan kodus."),
            VocabularyEntry("elama", "verb", "Kindlas kohas püsivalt asuma.", "Me elame Tartus."),
            VocabularyEntry("töötama", "verb", "Oma ameti ülesandeid täitma.", "Isa töötab kodus."),
            VocabularyEntry("tegema", "verb", "Millegagi tegelema.", "Mida sa praegu teed?"),
            VocabularyEntry("magama", "verb", "Unes olema.", "Lapsed juba magavad."),
            VocabularyEntry(
                "koristama", "verb", "Ruumi puhtaks ja korda tegema.", "Koristan tuba."
            ),
            VocabularyEntry("mängima", "verb", "Lõbu pärast midagi tegema.", "Me mängime kaarte."),
            VocabularyEntry("vaatama", "verb", "Pilku millelegi suunama.", "Õhtul vaatame filmi."),
        ],
    ),
    VocabularySet(
        "et_calendar_a1",
        "A1",
        "Arvud, nädalapäevad ja kellaajad",
        "a1-unit-4",
        [
            VocabularyEntry("null", "numeral", "Arv 0.", "Kood on null, viis, üks."),
            VocabularyEntry("üks", "numeral", "Arv 1.", "Kell on üks."),
            VocabularyEntry("kaks", "numeral", "Arv 2.", "Alustame kell kaks."),
            VocabularyEntry("kolm", "numeral", "Arv 3.", "Kell on pool kolm."),
            VocabularyEntry("neli", "numeral", "Arv 4.", "Kell neli olen vaba."),
            VocabularyEntry("viis", "numeral", "Arv 5.", "Tund lõpeb kell viis."),
            VocabularyEntry("kuus", "numeral", "Arv 6.", "Kohtume kell kuus."),
            VocabularyEntry("seitse", "numeral", "Arv 7.", "Nädalas on seitse päeva."),
            VocabularyEntry("kaheksa", "numeral", "Arv 8.", "Ärkan kell kaheksa."),
            VocabularyEntry("üheksa", "numeral", "Arv 9.", "See on ruum number üheksa."),
            VocabularyEntry("kümme", "numeral", "Arv 10.", "Kell on juba kümme."),
            VocabularyEntry("päev", "noun", "Aeg ühest keskööst teiseni.", "Mis päev täna on?"),
            VocabularyEntry("kell", "noun", "Ese, mis näitab aega.", "Seinal on kell."),
            VocabularyEntry("minut", "noun", "Kuuskümmend sekundit.", "Alguseni on üks minut."),
            VocabularyEntry("esmaspäev", "noun", "Nädala esimene päev.", "Täna on esmaspäev."),
            VocabularyEntry("teisipäev", "noun", "Päev pärast esmaspäeva.", "Teisipäeval on tund."),
            VocabularyEntry("kolmapäev", "noun", "Päev enne neljapäeva.", "Kas kolmapäev sobib?"),
            VocabularyEntry("neljapäev", "noun", "Päev enne reedet.", "Neljapäeval ma töötan."),
            VocabularyEntry("reede", "noun", "Päev pärast neljapäeva.", "Reedel saame kokku."),
            VocabularyEntry(
                "laupäev", "noun", "Päev reede ja pühapäeva vahel.", "Laupäev on vaba."
            ),
            VocabularyEntry("pühapäev", "noun", "Nädala viimane päev.", "Pühapäeval olen kodus."),
            VocabularyEntry(
                "täna", "adverb", "Sellel päeval, kui me räägime.", "Täna ma ei tööta."
            ),
            VocabularyEntry(
                "homme", "adverb", "Järgmisel päeval pärast tänast.", "Homme on reede."
            ),
            VocabularyEntry("hommik", "noun", "Päeva esimene osa.", "Hommikul ma õpin."),
            VocabularyEntry("õhtu", "noun", "Päeva lõpp enne ööd.", "Õhtul loen raamatut."),
            VocabularyEntry("tund", "noun", "Kuuskümmend minutit.", "Kohtumine kestab ühe tunni."),
            VocabularyEntry("kohtuma", "verb", "Kellegagi kokku saama.", "Kohtume kooli ees."),
            VocabularyEntry("millal", "adverb", "Selle sõnaga küsime aega.", "Millal tund algab?"),
        ],
    ),
    VocabularySet(
        "et_lunch_a1",
        "A1",
        "Söök ja jook kohvikus",
        "a1-unit-5",
        [
            VocabularyEntry("kohvik", "noun", "Väike söögikoht.", "Kohvik on lahti."),
            VocabularyEntry("lõuna", "noun", "Söögikord keset päeva.", "Söön lõunat kell üks."),
            VocabularyEntry("leib", "noun", "Tavaliselt rukkijahust küpsetis.", "Söön leiba."),
            VocabularyEntry("sai", "noun", "Hele nisujahust küpsetis.", "Kas sa soovid saia?"),
            VocabularyEntry("pirukas", "noun", "Täidisega küpsetis.", "Palun kaks pirukat."),
            VocabularyEntry("võileib", "noun", "Leiva- või saiaviil kattega.", "Soovin võileiba."),
            VocabularyEntry("supp", "noun", "Vedel toit, mida süüakse lusikaga.", "Söön suppi."),
            VocabularyEntry("salat", "noun", "Näiteks värske köögivilja segu.", "Soovin salatit."),
            VocabularyEntry("kala", "noun", "Vees elav loom, kellel on uimed.", "Täna sööme kala."),
            VocabularyEntry("kartul", "noun", "Mullas kasvav söödav mugul.", "Supis on kartulid."),
            VocabularyEntry("õun", "noun", "Ümmargune vili õunapuul.", "Siin on kolm õuna."),
            VocabularyEntry("vesi", "noun", "Selge värvitu jook.", "Palun klaas vett."),
            VocabularyEntry("piim", "noun", "Valge jook, mida saame lehmalt.", "Joon piima."),
            VocabularyEntry("mahl", "noun", "Puuviljadest pressitud jook.", "Soovin mahla."),
            VocabularyEntry("tee", "noun", "Kuum jook lehtedest või ürtidest.", "Joon teed."),
            VocabularyEntry("kohv", "noun", "Tume jook röstitud ubadest.", "Üks kohv, palun."),
            VocabularyEntry("tass", "noun", "Sangaga jooginõu.", "Tass kohvi maksab kolm eurot."),
            VocabularyEntry("klaas", "noun", "Läbipaistev jooginõu.", "Palun kaks klaasi mahla."),
            VocabularyEntry("euro", "noun", "Eestis kasutatav rahaühik.", "Hind on kaks eurot."),
            VocabularyEntry("hind", "noun", "Summa, mida ostja maksab.", "Mis on supi hind?"),
            VocabularyEntry("arve", "noun", "Nimekiri ostudest ja hindadest.", "Palun arvet."),
            VocabularyEntry("sööma", "verb", "Toitu suhu panema ja neelama.", "Mida sa sööd?"),
            VocabularyEntry("jooma", "verb", "Vedelikku suhu võtma ja neelama.", "Joon vett."),
            VocabularyEntry(
                "soovima", "verb", "Viisakalt oma tahtmist väljendama.", "Soovin teed."
            ),
            VocabularyEntry("tahtma", "verb", "Midagi soovima.", "Tahan süüa."),
            VocabularyEntry("maksma", "verb", "Ostu eest raha andma.", "Kas saan kaardiga maksta?"),
            VocabularyEntry(
                "maitsev", "adjective", "Selline, mida on hea süüa.", "Supp on maitsev."
            ),
            VocabularyEntry("soe", "adjective", "Ei ole külm ega kuum.", "Tee on veel soe."),
        ],
    ),
    VocabularySet(
        "et_routes_a1",
        "A1",
        "Linnas jala ja sõidukiga",
        "a1-unit-6",
        [
            VocabularyEntry("linn", "noun", "Suur asula tänavate ja majadega.", "Tartu on linn."),
            VocabularyEntry("tänav", "noun", "Tee linnas majade vahel.", "Mis tänav see on?"),
            VocabularyEntry("väljak", "noun", "Avatud plats linnas.", "Kohtume Vabaduse väljakul."),
            VocabularyEntry("park", "noun", "Puudega ala jalutamiseks.", "Park on siin lähedal."),
            VocabularyEntry("pood", "noun", "Koht, kust saab kaupa osta.", "Buss peatub poe ees."),
            VocabularyEntry("turg", "noun", "Müügilettidega kauplemiskoht.", "Lähen turule jala."),
            VocabularyEntry("sadam", "noun", "Koht, kus laevad peatuvad.", "Kus on sadam?"),
            VocabularyEntry("jaam", "noun", "Koht, kust rongid väljuvad.", "Ootan jaama ees."),
            VocabularyEntry("peatus", "noun", "Koht, kus saab bussi minna.", "Peatus on vasakul."),
            VocabularyEntry(
                "buss", "noun", "Suur sõiduk paljudele inimestele.", "Buss tuleb kohe."
            ),
            VocabularyEntry("tramm", "noun", "Rööbastel liikuv linnasõiduk.", "Sõidame trammiga."),
            VocabularyEntry("rong", "noun", "Vagunitega sõiduk raudteel.", "Rong läheb Tartusse."),
            VocabularyEntry("pilet", "noun", "Tõend, mis annab õiguse sõita.", "Palun üks pilet."),
            VocabularyEntry("kaart", "noun", "Joonis, mis näitab kohti ja teid.", "Vaatan kaarti."),
            VocabularyEntry("siin", "adverb", "Selles kohas, kus ma olen.", "Siin on peatus."),
            VocabularyEntry("seal", "adverb", "Kõnelejast kaugemal.", "Seal on jaam."),
            VocabularyEntry("kuhu", "adverb", "Küsisõna sihtkoha kohta.", "Kuhu sa lähed?"),
            VocabularyEntry("kust", "adverb", "Küsisõna teekonna alguse kohta.", "Kust sa tuled?"),
            VocabularyEntry("otse", "adverb", "Edasi ilma pööramata.", "Kõnnin otse."),
            VocabularyEntry("paremale", "adverb", "Parema käe poole.", "Siin pöörad paremale."),
            VocabularyEntry("vasakule", "adverb", "Vasaku käe poole.", "Keeran vasakule."),
            VocabularyEntry("jala", "adverb", "Jalgsi, ilma sõidukita.", "Lähen koju jala."),
            VocabularyEntry("minema", "verb", "Kuskile teele asuma.", "Me läheme sadamasse."),
            VocabularyEntry("tulema", "verb", "Kellegi poole liikuma.", "Tulen sinu juurde."),
            VocabularyEntry("sõitma", "verb", "Sõidukiga liikuma.", "Sõidan bussiga linna."),
            VocabularyEntry("kõndima", "verb", "Jalgsi liikuma.", "Kõnnime mööda tänavat."),
            VocabularyEntry("pöörama", "verb", "Liikumissuunda muutma.", "Nüüd pöörame paremale."),
            VocabularyEntry("kus", "adverb", "Küsisõna asukoha kohta.", "Kus te olete?"),
        ],
    ),
    VocabularySet(
        "et_help_a1",
        "A1",
        "Keha, enesetunne ja abi",
        "a1-unit-7",
        [
            VocabularyEntry("abi", "noun", "Tugi, kui üksi hakkama ei saa.", "Mul on abi vaja."),
            VocabularyEntry("arst", "noun", "Inimene, kes ravib haigeid.", "Ootan arsti."),
            VocabularyEntry("apteek", "noun", "Koht, kus müüakse ravimeid.", "Kus on apteek?"),
            VocabularyEntry("haigla", "noun", "Koht, kus haigeid ravitakse.", "Haigla on lähedal."),
            VocabularyEntry("ravim", "noun", "Aine haiguse või valu vastu.", "Vajan seda ravimit."),
            VocabularyEntry(
                "kiirabi", "noun", "Meedikud, kes sõidavad häda korral kohale.", "Kutsun kiirabi."
            ),
            VocabularyEntry("valu", "noun", "Ebameeldiv tunne kehas.", "Valu on väga tugev."),
            VocabularyEntry("pea", "noun", "Kehaosa, kus on silmad ja suu.", "Mul valutab pea."),
            VocabularyEntry(
                "hammas", "noun", "Kõva osa suus, millega hammustame.", "Hammas valutab."
            ),
            VocabularyEntry(
                "kurk", "noun", "Koht suu taga, kust toit läheb alla.", "Kurk on valus."
            ),
            VocabularyEntry("kõht", "noun", "Kehaosa rinna all.", "Mul on kõht tühi."),
            VocabularyEntry("jalg", "noun", "Kehaosa, millel seisame.", "Mu parem jalg valutab."),
            VocabularyEntry("käsi", "noun", "Kehaosa, millega võtame asju.", "Mu käed on külmad."),
            VocabularyEntry(
                "selg", "noun", "Keha tagumine osa õlgadest puusadeni.", "Selg valutab."
            ),
            VocabularyEntry("palavik", "noun", "Kõrge kehatemperatuur.", "Lapsel on palavik."),
            VocabularyEntry("janu", "noun", "Soov juua.", "Pärast trenni on mul janu."),
            VocabularyEntry("külm", "adjective", "Madala temperatuuriga.", "Vesi on külm."),
            VocabularyEntry("palav", "adjective", "Väga soe.", "Toas on palav."),
            VocabularyEntry("väsinud", "adjective", "Selline, kes vajab puhkust.", "Olen väsinud."),
            VocabularyEntry("haige", "adjective", "Selline, kes ei ole terve.", "Täna olen haige."),
            VocabularyEntry("hästi", "adverb", "Nii, et kõik on korras.", "Tunnen end hästi."),
            VocabularyEntry("aitama", "verb", "Kellegi tööd kergemaks tegema.", "Kas saan aidata?"),
            VocabularyEntry(
                "saama", "verb", "Väljendab võimalust midagi teha.", "Saan siin istuda."
            ),
            VocabularyEntry("pidama", "verb", "Väljendab kohustust.", "Pean koju minema."),
            VocabularyEntry("puhkama", "verb", "Uuesti jõudu koguma.", "Tahan veidi puhata."),
            VocabularyEntry("istuma", "verb", "Näiteks toolil või pingil olema.", "Istun siin."),
            VocabularyEntry("ootama", "verb", "Kellegi tulekuni paigale jääma.", "Ootan sõpra."),
            VocabularyEntry(
                "kutsuma", "verb", "Paluma kellelgi tulla.", "Kas saate arsti kutsuda?"
            ),
        ],
    ),
]
