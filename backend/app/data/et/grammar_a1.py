"""Estonian A1 grammar, spelling and pronunciation."""

from app.data._types import GrammarExample, GrammarMistake, GrammarTopic

A1_GRAMMAR_TOPICS: list[GrammarTopic] = [
    GrammarTopic(
        "et-alphabet-a1",
        "Eesti tähestik ja nimede kirjutamine",
        "A1",
        "Kiri ja hääldus",
        "Loeme suuri ja väikesi tähti ning ütleme nime tähthaaval.",
        "Eesti tähestikus on 27 tähte. Tähed on sellises järjekorras:\n\n"
        "A a, B b, D d, E e, F f, G g, H h, I i, J j, K k, L l, M m, N n,\n"
        "O o, P p, R r, S s, Š š, Z z, Ž ž, T t, U u, V v, Õ õ, Ä ä, Ö ö, Ü ü.\n\n"
        "Võõrnimedes võid näha ka tähti c, q, w, x ja y. Kui ütled nime tähthaaval, "
        "ütle iga täht eraldi. Nimes Tiina on kaks i-d: T, i, i, n, a.",
        structure="S, Š, Z, Ž · V, Õ, Ä, Ö, Ü",
        rules=[
            "Inimese ja koha nimi algab suure tähega: Ülle Tamm, Võru, Eesti.",
            "Keele nimi algab lause keskel väikese tähega: Ma õpin eesti keelt.",
            "Ka suurtähtedel on täpid või muud märgid: Pärnu → PÄRNU, Jõhvi → JÕHVI.",
        ],
        examples=[
            GrammarExample("Türi", note="Neli tähte: T, ü, r, i."),
            GrammarExample("Tallinn", note="Nimes on kaks l-i ja lõpus kaks n-i."),
        ],
        common_mistakes=[GrammarMistake("PARNU", "PÄRNU", "Linna nimes Pärnu on teine täht ä.")],
        related=["et-sounds-a1", "et-length-a1"],
    ),
    GrammarTopic(
        "et-sounds-a1",
        "Kuidas hääldada õ, ä, ö ja ü?",
        "A1",
        "Kiri ja hääldus",
        "Kuulame üheksat täishäälikut ja harjutame huulte asendit.",
        "Eesti keeles on üheksa täishäälikut: a, e, i, o, u, õ, ä, ö ja ü. "
        "Õ ja ö on eri häälikud. Ütle o ja proovi siis öelda õ nii, et huuled ei ole "
        "enam ümarad. Võrdle sõnu õde ja öö.\n\n"
        "Ütle e, hoia keel paigal ja ümarda huuled. Nii saad ö. Tee sama i-ga, "
        "et saada ü. Ä puhul ava suu rohkem kui e puhul.",
        structure="õde · käsi · öö · üks",
        rules=[
            "Õ puhul ära lükka huuli ette. Ö ja ü puhul on huuled ümarad.",
            "Kahe ühesuguse tähe korral hoia häälikut kauem: töö, jää, süüa.",
            "Sõna alguses märgib j kaashäälikut: ja, juuni, jõgi.",
        ],
        examples=[
            GrammarExample("Õues on külm.", note="Esimeses sõnas kõlab õ, viimases ü."),
            GrammarExample("Öö on täna lühike.", note="Kuula järjest häälikuid ö, ä ja ü."),
        ],
        common_mistakes=[
            GrammarMistake("Minu öde on siin.", "Minu õde on siin.", "Sõna õde algab õ-ga.")
        ],
        related=["et-alphabet-a1", "et-length-a1"],
    ),
    GrammarTopic(
        "et-length-a1",
        "Sõnarõhk ja kolm väldet",
        "A1",
        "Kiri ja hääldus",
        "Kuulame sõna rütmi ning eristame lühikest, pikka ja ülipikka väldet.",
        "Eesti sõnades on rõhk tavaliselt esimesel silbil: e-ma, õ-pe-ta-ja. "
        "Mõnes võõrsõnas on rõhk mujal. Sõnas banaan on rõhk teisel silbil.\n\n"
        "Kuula kolme sõnaühendit: valge lina, linna nimi, lähen linna. Sõna lina "
        "on esimeses vältes. Ühendis linna nimi on linna teises vältes, ühendis "
        "lähen linna kolmandas vältes. Viimases näites on esimene silp teisega "
        "võrreldes veel pikem. Kirjapilt on mõlemal korral sama.",
        structure="I välde: lina · II välde: linna nimi · III välde: lähen linna",
        rules=[
            "Kuula kogu sõna, eriti esimese ja teise silbi pikkust.",
            "Üks ja kaks tähte võivad muuta tähendust: sada ja saada, koli ja kooli.",
            "Teist ja kolmandat väldet ei saa alati kirjapildi järgi eristada.",
        ],
        examples=[
            GrammarExample("See on kooli uks.", note="Sõna kooli on teises vältes."),
            GrammarExample("Laps läheb kooli.", note="Sõna kooli on kolmandas vältes."),
        ],
        common_mistakes=[
            GrammarMistake("Lähen linnna.", "Lähen linna.", "Ka kolmandas vältes on kaks n-i.")
        ],
        related=["et-sounds-a1", "et-genitive-a1", "et-direction-a1"],
    ),
    GrammarTopic(
        "et-pronouns-olema-a1",
        "Mina olen, sina oled",
        "A1",
        "Asesõnad ja tegusõnad",
        "Tutvustame ennast ja teisi isikuliste asesõnade ning tegusõnaga olema.",
        "Asesõnal on sageli pikk ja lühike kuju: mina ja ma, sina ja sa, tema ja ta, "
        "meie ja me, teie ja te, nemad ja nad. Igapäevases jutus kuuled tihti lühikest "
        "kuju. Kui rõhutad, kes sa oled, võid öelda „Mina olen Mari, tema on Merle“.\n\n"
        "Ta võib olla naine või mees. Eesti keeles ei ole sõnadel grammatilist sugu.",
        structure="ma olen · sa oled · ta on · me oleme · te olete · nad on",
        rules=[
            "Ühele sõbrale ütled sa. Mitmele inimesele või viisakalt ühele inimesele ütled te.",
            "Tema ja nemad käivad sama vormiga: ta on, nad on.",
            "Kui on selge, kellest räägid, võid asesõna ära jätta: Olen Karl.",
        ],
        examples=[
            GrammarExample("Me oleme õed.", note="Räägin endast ja oma õest."),
            GrammarExample("Kas te olete õpetaja?", note="Pöördun viisakalt ühe inimese poole."),
        ],
        common_mistakes=[
            GrammarMistake("Sa on siin.", "Sa oled siin.", "Sõnaga sa sobib vorm oled.")
        ],
        related=["et-nominative-a1", "et-present-a1", "et-negation-a1"],
    ),
    GrammarTopic(
        "et-nominative-a1",
        "Nimetav kääne: kes? mis?",
        "A1",
        "Käänded",
        "Nimetame inimest või asja ning leiame sõnastikust sõna algvormi.",
        "Kui osutad inimesele ja küsid „Kes see on?“, saad vastuseks näiteks "
        "„See on õpetaja“. Kui osutad asjale, küsid „Mis see on?“. Vastus võib olla "
        "„See on pilt“. Õpetaja ja pilt on siin nimetavas käändes.\n\n"
        "Nimisõna algvorm on ainsuse nimetav. Selles vormis leiad sõna sõnastikust.",
        structure="Kes? Ema, isa, sõber. · Mis? Maja, raamat, foto.",
        rules=[
            "Inimese kohta küsi kes, asja kohta mis.",
            "Ka tegija on tihti nimetavas: Vend loeb. Kes loeb? Vend.",
        ],
        examples=[
            GrammarExample("See on minu vend.", note="Kes see on? Vend."),
            GrammarExample("Siin on perepilt.", note="Mis siin on? Perepilt."),
        ],
        common_mistakes=[
            GrammarMistake("See on minu venda.", "See on minu vend.", "Siin nimetame inimest.")
        ],
        related=["et-pronouns-olema-a1", "et-genitive-a1", "et-partitive-a1"],
    ),
    GrammarTopic(
        "et-genitive-a1",
        "Omastav kääne: kelle? mille?",
        "A1",
        "Käänded",
        "Näitame, kellele miski kuulub või mille osa see on.",
        "Võrdle: See on vend. See on venna kott. Küsi „Kelle kott?“ ja vasta "
        "„Venna kott“. Sõna venna on omastavas ja seisab sõna kott ees.\n\n"
        "Mõni sõna jääb samaks: ema – ema, maja – maja. Mõni muutub: "
        "sõber – sõbra, laps – lapse, raamat – raamatu. Õpi need vormid paarina.",
        structure="minu nimi · sinu pilt · tema pere · meie kodu · teie auto · nende koer",
        rules=[
            "Kelle? sobib inimese kohta: kelle telefon? Mari telefon.",
            "Mille? sobib asja kohta: mille uks? Maja uks.",
            "Minu ja sinu asemel saab sageli öelda mu ja su: mu õde, su vend.",
        ],
        examples=[
            GrammarExample("See on Liisi vend.", note="Kelle vend? Liisi vend."),
            GrammarExample("See on sõbra ratas.", note="Sõna sõber muutub: sõbra."),
        ],
        common_mistakes=[
            GrammarMistake("minu sõber nimi", "minu sõbra nimi", "Kelle nimi? Minu sõbra nimi.")
        ],
        related=["et-nominative-a1", "et-plural-a1", "et-possession-a1"],
    ),
    GrammarTopic(
        "et-plural-a1",
        "Ainsus ja mitmus: see tuba, need toad",
        "A1",
        "Nimisõnad ja omadussõnad",
        "Moodustame mitmuse nimetava ja kirjeldame mitut asja.",
        "Ühe asja kohta ütle see, mitme kohta need. Võrdle: See on aken. "
        "Need on aknad. Mitmuse nimetava saad tavaliselt nii: võta ainsuse omastav "
        "ja lisa -d. Näiteks aken – akna – aknad, tuba – toa – toad.\n\n"
        "Ka omadussõna läheb mitmusse: uus laud – uued lauad, suur tuba – suured toad.",
        structure="raamat → raamatu → raamatud · laud → laua → lauad",
        rules=[
            "Kui sõna lõpeb juba täishäälikuga, kontrolli ikkagi omastavat: tuba – toa.",
            "Vorm on sobib nii ühe kui ka mitme asja juurde: see on, need on.",
        ],
        examples=[
            GrammarExample("Need on minu võtmed.", note="Võti – võtme – võtmed."),
            GrammarExample("Toad on väikesed.", note="Ka sõna väike on siin mitmuses."),
        ],
        common_mistakes=[
            GrammarMistake("Need on uus toolid.", "Need on uued toolid.", "Ka uus läheb mitmusse.")
        ],
        related=["et-nominative-a1", "et-genitive-a1", "et-quantities-a1"],
    ),
    GrammarTopic(
        "et-present-a1",
        "Olevik: ma elan, sa elad, ta elab",
        "A1",
        "Tegusõnad",
        "Räägime sellest, mis toimub praegu või iga päev.",
        "Sõnastikus on tegusõna tavaliselt kujul elama, lugema või töötama. "
        "Kui räägid endast, ütle elan, loen või töötan. Sõna lõpp näitab, kes tegutseb.\n\n"
        "Võrdle kahte rida: elan, elad, elab, elame, elate, elavad; "
        "loen, loed, loeb, loeme, loete, loevad.",
        structure="ma -n · sa -d · ta -b · me -me · te -te · nad -vad",
        rules=[
            "Õpi koos kaks vormi: lugema – loen, tegema – teen, magama – magan.",
            "Olevik sobib ka harjumuse kohta: Igal õhtul loen.",
            "Tegusõnal olema on oma vormid: ta on, nad on.",
        ],
        examples=[
            GrammarExample("Praegu teen süüa.", note="Räägin sellest, mida teen praegu."),
            GrammarExample("Nad töötavad kodus.", note="Lõpp -vad sobib sõnaga nad."),
        ],
        common_mistakes=[
            GrammarMistake("Me elate siin.", "Me elame siin.", "Meie puhul on lõpus -me.")
        ],
        related=["et-pronouns-olema-a1", "et-negation-a1", "et-motion-a1"],
    ),
    GrammarTopic(
        "et-negation-a1",
        "Eitav olevik: ma ei loe, nad ei loe",
        "A1",
        "Tegusõnad",
        "Kasutame eituses sõna ei ja jätame tegusõna isikulõpu ära.",
        "Võrdle: Ma töötan. – Ma ei tööta. Sa töötad. – Sa ei tööta. "
        "Nad töötavad. – Nad ei tööta. Eitavas lauses on kõigi isikute puhul "
        "sama tegusõnavorm.\n\n"
        "Tegusõna olema puhul võid öelda ei ole või pole: Ma ei ole kodus. "
        "Ma pole kodus. Mõlemad laused tähendavad sama.",
        structure="loen → ei loe · teeme → ei tee · on → ei ole ehk pole",
        rules=[
            "Kirjuta ei ja tegusõna lahku: ei maga, ei ela.",
            "Kui lause algab vastusega ei, pane selle järele koma: Ei, ma ei tööta täna.",
        ],
        examples=[
            GrammarExample("Sa ei maga veel.", note="Vormi magad asemel on ei maga."),
            GrammarExample("Me pole praegu kodus.", note="Võib öelda ka: Me ei ole praegu kodus."),
        ],
        common_mistakes=[
            GrammarMistake("Ma ei loen.", "Ma ei loe.", "Eitavas vormis ei ole lõpus n-i.")
        ],
        related=["et-pronouns-olema-a1", "et-present-a1", "et-possession-a1"],
    ),
    GrammarTopic(
        "et-questions-a1",
        "Kas sa töötad? Millal sa töötad?",
        "A1",
        "Küsimused",
        "Küsime kinnitust või palume täpsemat teavet.",
        "Kui ootad vastust jah või ei, võid alustada sõnaga kas: „Kas sa töötad täna?“ "
        "Kui soovid teada aega, alusta sõnaga millal: „Millal sa töötad?“\n\n"
        "Kui tahad täpset kellaaega, küsi „Mis kell?“. Küsimusele „Millal?“ "
        "sobib vastuseks ka „Homme“ või „Õhtul“.",
        structure="Kas tund algab? · Millal tund algab? · Mis kell tund algab?",
        rules=[
            "Inimese kohta küsi kes, tegevuse kohta mida sa teed.",
            "Koha kohta küsi kus ja põhjuse kohta miks.",
            "Kui küsid kahe võimaluse kohta, kasuta sõna või: Kas täna või homme?",
        ],
        examples=[
            GrammarExample(
                "Kas te olete vaba? – Jah, olen.", note="Küsin viisakalt ühelt inimeselt."
            ),
            GrammarExample("Kus me kohtume? – Kooli ees.", note="Vastuses on koht."),
        ],
        common_mistakes=[
            GrammarMistake("Mis kell sa tuled.", "Mis kell sa tuled?", "Lõppu pane küsimärk.")
        ],
        related=["et-negation-a1", "et-time-a1", "et-direction-a1"],
    ),
    GrammarTopic(
        "et-numbers-a1",
        "Arvud nullist kahekümneni",
        "A1",
        "Arvsõnad",
        "Loendame ja loeme ette ruumi- ja telefoninumbreid.",
        "Null, üks, kaks, kolm, neli, viis, kuus, seitse, kaheksa, üheksa, kümme. "
        "Edasi tulevad üksteist, kaksteist, kolmteist, neliteist, viisteist, "
        "kuusteist, seitseteist, kaheksateist, üheksateist ja kakskümmend.\n\n"
        "Telefoninumbrit saab öelda ühe numbri kaupa. Kui algus on 507, ütle "
        "„viis, null, seitse“. Ruumi numbrit 15 loeme tavaliselt „viisteist“.",
        structure="12 – kaksteist · 20 – kakskümmend · 21 – kakskümmend üks",
        rules=[
            "Arvudes 11–19 kirjuta -teist eelneva sõnaga kokku.",
            "Kümned ja ühed kirjuta eraldi: kakskümmend kolm.",
        ],
        examples=[
            GrammarExample("Meie klass on number üheksa.", note="Uksel on 9."),
            GrammarExample("Kood on neli, üks, null.", note="Koodis 410 loen kõik numbrid eraldi."),
        ],
        common_mistakes=[
            GrammarMistake("viis teist minutit", "viisteist minutit", "Arvu 15 kirjutame kokku.")
        ],
        related=["et-time-a1", "et-quantities-a1"],
    ),
    GrammarTopic(
        "et-time-a1",
        "Kell on pool kolm",
        "A1",
        "Aeg",
        "Loeme kella ja lepime kokku, mis päeval ning mis kell kohtume.",
        "Küsi „Mis kell on?“ ja vasta „Kell on kaks“. Kui ütled, millal miski algab, "
        "ütle „Tund algab kell kaks“.\n\n"
        "Poole ja veerandi puhul nimetame järgmist täistundi. Kell 2.15 on veerand kolm, "
        "2.30 on pool kolm ja 2.45 on kolmveerand kolm.",
        structure="Täna on reede. · Kohtume reedel kell pool kolm.",
        rules=[
            "Küsimusele „Millal?“ vasta näiteks esmaspäeval, kolmapäeval või reedel.",
            "Kui aeg ei ole selge, lisa hommikul või õhtul: kell seitse õhtul.",
        ],
        examples=[
            GrammarExample("Kell on veerand üheksa.", note="Kaheksa läbi viisteist minutit."),
            GrammarExample("Alustame kell pool kuus õhtul.", note="Algus on kell 17.30."),
        ],
        common_mistakes=[
            GrammarMistake("Kell on poolkolm.", "Kell on pool kolm.", "Pool ja kolm on eri sõnad.")
        ],
        related=["et-questions-a1", "et-numbers-a1"],
    ),
    GrammarTopic(
        "et-partitive-a1",
        "Osastav kääne: keda? mida?",
        "A1",
        "Käänded",
        "Õpime sõna kolmandat põhivormi ja nimetame toitu või jooki.",
        "Õpi korraga selgeks kolm vormi: nimetav, omastav ja osastav. Näiteks "
        "vesi – vee – vett, leib – leiva – leiba, kohv – kohvi – kohvi. "
        "Osastava vorm võib olla sama kirjapildiga kui omastav.\n\n"
        "Kui räägid toidust või joogist ega ütle täpset kogust, on sageli kasutusel "
        "osastav: Söön leiba. Joon vett. Küsimus on „Mida?“.",
        structure="mis? piim · mille? piima · mida? piima",
        rules=[
            "Osastava lõpus võib olla näiteks -t või -d. Võrdle: pirukas – pirukat, tee – teed.",
            "Mõni osastav lõpeb täishäälikuga: kala, saia, mahla.",
            "Inimese kohta küsi keda: Keda sa ootad? Ootan sõpra.",
        ],
        examples=[
            GrammarExample("Hommikul joon kohvi.", note="Mida ma joon? Kohvi."),
            GrammarExample("Kas te soovite veel suppi?", note="Sõna supp osastav on suppi."),
        ],
        common_mistakes=[GrammarMistake("Ma joon vesi.", "Ma joon vett.", "Mida ma joon? Vett.")],
        related=["et-nominative-a1", "et-genitive-a1", "et-quantities-a1"],
    ),
    GrammarTopic(
        "et-quantities-a1",
        "Üks pirukas, kaks pirukat",
        "A1",
        "Arvsõnad",
        "Seome arvu või mõõdu õige sõnavormiga.",
        "Kui loendad asju, ütle üks õun, aga kaks õuna, kolm õuna. Sõnade kaks ja kolm "
        "järel on siin ainsuse osastav. Võrdle: Need on pirukad. Siin on kolm pirukat.\n\n"
        "Ka mõõdu või anuma järel kasuta osastavat: kilo riisi, tass teed, klaas vett. "
        "Joogi puhul ütleme ka kaks tassi teed või kolm klaasi vett.",
        structure="üks euro · kaks eurot · viis eurot · üks tass kohvi · kaks tassi kohvi",
        rules=[
            "Ka tellides kasuta samu vorme: üks võileib, kaks võileiba.",
            "Hinna kohta küsi „Kui palju see maksab?“ või „Mis see maksab?“.",
        ],
        examples=[
            GrammarExample("Palun kolm pirukat.", note="Sõnale „kolm“ järgneb vorm „pirukat“."),
            GrammarExample("Tass teed maksab kaks eurot.", note="Teed ja eurot on osastavas."),
        ],
        common_mistakes=[
            GrammarMistake("kaks pirukad", "kaks pirukat", "Siin on vaja ainsuse osastavat.")
        ],
        related=["et-plural-a1", "et-numbers-a1", "et-partitive-a1"],
    ),
    GrammarTopic(
        "et-wishes-a1",
        "Soovin teed. Tahan süüa",
        "A1",
        "Soovid ja palved",
        "Tellime kohvikus ning väljendame soovi midagi teha.",
        "Kui ütled, mida soovid, võid nimetada toidu või joogi: „Soovin suppi“. "
        "Kui soovid midagi teha, kasuta tegusõna da-vormi: „Soovin maksta“. "
        "Seda vormi nimetatakse ka da-tegevusnimeks.\n\n"
        "Lõpp ei ole alati -da. Õpi koos sõnastikuvorm ja da-vorm: jooma – juua, "
        "sööma – süüa, maksma – maksta, istuma – istuda.",
        structure="soovin kohvi · tahan juua · soovime maksta",
        rules=[
            "Esimene tegusõna muutub, teine jääb samaks: tahan süüa, tahad süüa, tahame süüa.",
            "Lühikese tellimuse juurde sobib palun: Üks tee, palun.",
        ],
        examples=[
            GrammarExample("Kas sa tahad midagi juua?", note="Pakun kaaslasele juua."),
            GrammarExample("Soovime siin süüa.", note="Ütlen, et sööme kohapeal."),
        ],
        common_mistakes=[
            GrammarMistake("Ma tahan söön.", "Ma tahan süüa.", "Sõnale „tahan“ järgneb da-vorm.")
        ],
        related=["et-present-a1", "et-partitive-a1", "et-modals-a1"],
    ),
    GrammarTopic(
        "et-place-a1",
        "Kus? Siin, seal, vasakul",
        "A1",
        "Koht ja suund",
        "Kirjeldame asukohta vaataja või tuttava koha järgi.",
        "Siin tähendab kohta, kus rääkija praegu on. Seal on rääkijast kaugemal. "
        "Kui vaatate sõbraga samas suunas, saad öelda „Vasakul on park, paremal on meri“.\n\n"
        "Täpsema koha jaoks nimeta tuttav hoone või ese ning lisa ees, taga või kõrval. "
        "Esimene sõna on omastavas: kooli ees, maja taga, poe kõrval.",
        structure="Kus? Siin. · Kus täpselt? Jaama ees.",
        rules=[
            "Pane kohasõna nime järele: teatri kõrval, mitte kõrval teatri.",
            "Õpi paaridena: pood – poe kõrval, jaam – jaama ees.",
        ],
        examples=[
            GrammarExample("Bussipeatus on otse siin.", note="Näitan kohta enda lähedal."),
            GrammarExample("Rattad on maja taga.", note="Maja aitab kohta leida."),
        ],
        common_mistakes=[GrammarMistake("pood kõrval", "poe kõrval", "Mille kõrval? Poe kõrval.")],
        related=["et-genitive-a1", "et-questions-a1", "et-direction-a1"],
    ),
    GrammarTopic(
        "et-direction-a1",
        "Kus, kuhu ja kust?",
        "A1",
        "Koht ja suund",
        "Eristame asukohta, sihtkohta ja lähtekohta.",
        "Kui küsid asukohta, kasuta sõna kus: „Kus sa oled? – Siin.“ "
        "Kui küsid sihtkohta, kasuta sõna kuhu: „Kuhu sa lähed? – Sinna.“ "
        "Kui küsid lähtekohta, kasuta sõna kust: „Kust sa tuled? – Sealt.“\n\n"
        "Õpi esialgu terveid väljendeid: olen kodus, lähen koju, tulen kodust. "
        "Tee kirjeldamisel on abiks otse, paremale ja vasakule.",
        structure="kus? siin, seal · kuhu? siia, sinna · kust? siit, sealt",
        rules=[
            "Võrdle asukohta ja suunda: Pood on paremal. Pööran paremale.",
            "Kui tee ei muuda suunda, kasuta sõna otse: Kõnnid otse edasi.",
        ],
        examples=[
            GrammarExample("Kuhu see buss sõidab? – Sadamasse.", note="Küsin sihtkohta."),
            GrammarExample("Kust me alustame? – Siit.", note="Oleme juba alguspunktis."),
        ],
        common_mistakes=[
            GrammarMistake("Kuhu sa praegu oled?", "Kus sa praegu oled?", "Küsin asukohta.")
        ],
        related=["et-place-a1", "et-motion-a1", "et-length-a1"],
    ),
    GrammarTopic(
        "et-motion-a1",
        "Lähen, tulen ja sõidan",
        "A1",
        "Tegusõnad",
        "Ütleme, kes liigub, mis suunas ja millega.",
        "Tegusõnal minema on olevikus oma vormid: lähen, lähed, läheb, läheme, "
        "lähete, lähevad. Kui liigud sõbra juurde, võid talle telefonis öelda "
        "„Ma tulen sinu juurde“. Kui lahkud, võid öelda „Ma lähen nüüd koju“.\n\n"
        "Kui kasutad sõidukit, ütle näiteks sõidan bussiga või sõidan rongiga. "
        "Kui kõnnid, ütle lähen jala või lähen jalgsi.",
        structure="minema – lähen · tulema – tulen · sõitma – sõidan",
        rules=[
            "Minema eitav vorm on ei lähe: Me ei lähe täna linna.",
            "Õpi koos küsimus ja vastus: Millega sa sõidad? Sõidan trammiga.",
        ],
        examples=[
            GrammarExample("Me läheme turule jala.", note="Kõnnime kogu tee."),
            GrammarExample("Kas sa tuled ka?", note="Kutsun sõpra kaasa."),
        ],
        common_mistakes=[
            GrammarMistake("Ma minen koju.", "Ma lähen koju.", "Tegusõna „minema“ vorm on „lähen“.")
        ],
        related=["et-present-a1", "et-negation-a1", "et-direction-a1"],
    ),
    GrammarTopic(
        "et-possession-a1",
        "Mul on pilet. Mul ei ole piletit",
        "A1",
        "Omamine",
        "Ütleme, kellel midagi on ja kellel seda ei ole.",
        "Võrdle kahte lauset: „See on minu pilet“ ja „Mul on pilet“. "
        "Esimene ütleb, kelle pilet see on. Teine ütleb, et pilet on mul olemas. "
        "Küsimusele „Kellel on pilet?“ võid vastata ühe sõnaga: „Mul“.\n\n"
        "Kui midagi puudub, kasuta ei ole või pole. Võrdle: Mul on võti. Mul pole võtit. "
        "Puuduva asja nimi on siin osastavas.",
        structure="mul on · sul on · tal on · meil on · teil on · neil on",
        rules=[
            "Tegusõna jääb samaks: minul on, meil on, neil on.",
            "Pane tähele sõnavormi: on telefon – pole telefoni, on raha – ei ole raha.",
        ],
        examples=[
            GrammarExample("Kas sul on aega?", note="Küsin, kas sõbral on vaba aega."),
            GrammarExample("Meil ei ole kaarti.", note="Ütlen, mis meil puudu on."),
        ],
        common_mistakes=[
            GrammarMistake("Mul olen pilet.", "Mul on pilet.", "Ütle „mul on“ või „minul on“.")
        ],
        related=["et-genitive-a1", "et-negation-a1", "et-partitive-a1", "et-needs-a1"],
    ),
    GrammarTopic(
        "et-needs-a1",
        "Mul on külm. Mul on abi vaja",
        "A1",
        "Enesetunne",
        "Räägime enesetundest, valust ja sellest, mida vajame.",
        "Õpi tundeid väljendavad laused tervikuna: Mul on külm. Mul on palav. "
        "Mul on kõht tühi. Mul on janu. Kui miski valutab, nimeta kehaosa: "
        "„Mul valutab pea“ või „Mul pea valutab“.\n\n"
        "Kui midagi on vaja, võid öelda „Mul on vaja vett“ või „Mul on vett vaja“. "
        "Mõlemad sõnajärjed sobivad.",
        structure="mul on janu · mul valutab pea · mul on vaja abi",
        rules=[
            "Võrdle: Ma olen väsinud. Mul on külm. Jäta meelde, kas lause algab sõnaga ma või mul.",
            "Teise inimese kohta küsi: Kas sul on valus? Kas teil on abi vaja?",
        ],
        examples=[
            GrammarExample("Mul on kõht tühi.", note="Soovin midagi süüa."),
            GrammarExample("Tal valutab hammas.", note="Kirjeldan teise inimese muret."),
        ],
        common_mistakes=[
            GrammarMistake("Ma olen janu.", "Mul on janu.", "Kui tahad juua, ütle „Mul on janu“.")
        ],
        related=["et-possession-a1", "et-wishes-a1", "et-modals-a1"],
    ),
    GrammarTopic(
        "et-modals-a1",
        "Saan aidata, pean puhkama",
        "A1",
        "Tegusõnad",
        "Väljendame võimalust ja kohustust ning palume abi.",
        "Kui midagi on võimalik teha, kasuta saama ja da-vormi: „Saan puhata“. "
        "Kui tegevus on vajalik, kasuta pidama ja ma-vormi: „Pean puhkama“. "
        "Õpi paaridena puhata – puhkama, istuda – istuma, minna – minema.\n\n"
        "Kui palud abi, alusta sõnadega „Kas sa saad …?“ või viisakalt "
        "„Kas te saate …?“. Kui küsid luba, võid öelda „Kas ma võin siin istuda?“.",
        structure="saan minna · võin minna · pean minema",
        rules=[
            "Esimene tegusõna näitab isikut: ma saan aidata, te saate aidata.",
            "Võrdle: Ma ei saa minna. Ma ei pea minema. Teises lauses pole minek kohustuslik.",
        ],
        examples=[
            GrammarExample("Kas te saate arsti kutsuda?", note="Palun viisakalt abi."),
            GrammarExample("Pean natuke istuma.", note="Ütlen, mida mul on vaja teha."),
        ],
        common_mistakes=[
            GrammarMistake("Ma pean puhata.", "Ma pean puhkama.", "Sõnale „pean“ järgneb ma-vorm.")
        ],
        related=["et-wishes-a1", "et-needs-a1", "et-negation-a1"],
    ),
]
