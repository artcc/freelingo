"""Estonian B1 grammar for everyday interaction and narration."""

from app.data._types import GrammarExample, GrammarMistake, GrammarTopic

B1_GRAMMAR_TOPICS: list[GrammarTopic] = [
    GrammarTopic(
        "et-nud-participle-b1",
        "Tegusõna nud-vorm: õppinud, teinud, käinud",
        "B1",
        "Kesksõnad",
        "Eitavast lihtminevikust tuttavat nud-vormi läheb vaja ka liitaegades.",
        "Lauses „Ma ei töötanud eile“ on „töötanud“ mineviku kesksõna ehk nud-vorm. "
        "Sama vorm sobib ka siis, kui tegijaid on mitu: „Me ei töötanud eile.“ "
        "Kui tead eitavat lihtminevikku, saad sealt võtta vajaliku vormi.",
        structure="õppima → ei õppinud → õppinud / tegema → ei teinud → teinud",
        rules=[
            "Nud-vorm ei muutu tegija isiku ega arvu järgi: mina ei käinud, nemad ei käinud.",
            "Õpi tüvemuutusega vorme koos: nägema – näinud, tulema – tulnud, minema – läinud.",
        ],
        examples=[
            GrammarExample("Ma ei näinud seda töökuulutust."),
            GrammarExample("Me ei jõudnud eile kõigile kandidaatidele helistada."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Ma ei tegin seda tööd üksi.",
                "Ma ei teinud seda tööd üksi.",
                "„Tegin“ sobib jaatavasse lausesse. Pärast sõna „ei“ kasuta siin vormi „teinud“.",
            ),
        ],
        related=["et-perfect-b1", "et-pluperfect-b1"],
    ),
    GrammarTopic(
        "et-perfect-b1",
        "Täisminevik: olen töötanud, ei ole töötanud",
        "B1",
        "Ajavormid",
        "Täisminevikuga võtame kokku senise kogemuse või räägime praegu olulisest tulemusest.",
        "„Olen töötanud kahes kohvikus“ vastab küsimusele, milline kogemus mul praegu on. "
        "„Olen avalduse ära saatnud“ annab teada, et see ülesanne on nüüd tehtud. "
        "Mõlemas lauses on „olema“ olevikus ja põhitegusõna nud-vormis.",
        structure="olen / oled / on / oleme / olete / on + töötanud; ei ole ehk pole + töötanud",
        rules=[
            "Jaatavas lauses vali tegija järgi sobiv abitegusõna: mina olen, meie oleme.",
            "Eituses sobib kõigi isikutega „ei ole“ või „pole“: ma pole, nad pole.",
        ],
        examples=[
            GrammarExample("Kas olete varem tellimusi vastu võtnud?"),
            GrammarExample("Ma ei ole veel tööandjalt vastust saanud."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Me on selle tööga varem tegelenud.",
                "Me oleme selle tööga varem tegelenud.",
                "Asesõnaga „me“ sobib abitegusõna „oleme“. Nud-vorm jääb samaks.",
            ),
        ],
        related=["et-nud-participle-b1", "et-perfect-past-b1", "et-pluperfect-b1"],
    ),
    GrammarTopic(
        "et-perfect-past-b1",
        "Täisminevik ja lihtminevik töövestlusel",
        "B1",
        "Ajavormid",
        "Eristame kokkuvõtet senisest tööst ja lugu ühest kindlast sündmusest.",
        "Küsimusele „Kas oled kunagi uut töötajat juhendanud?“ sobib vastus „Jah, olen küll“. "
        "Kui vestluskaaslane palub näidet, võib jätkata lihtminevikus: „Mullu suvel tuli "
        "meile praktikant. Näitasin talle kõigepealt ladu.“",
        structure="olen mitu korda juhendanud → eelmisel suvel juhendasin …",
        rules=[
            "Senise kogemuse kohta saad küsida nii: „Kas oled kunagi …?“",
            "Ühe lõppenud tööpäeva sündmusi jutusta tavaliselt lihtminevikus.",
        ],
        examples=[
            GrammarExample("Olen elu jooksul mitu korda ametit vahetanud."),
            GrammarExample("Kolm aastat tagasi lahkusin pangast ja läksin kokakooli."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Olen juba korraldasin kolm koolitust.",
                "Olen juba korraldanud kolm koolitust.",
                "Abitegusõna „olen“ juurde kuulub „korraldanud“. „Korraldasin“ sobib üksi.",
            ),
        ],
        related=["et-perfect-b1", "et-pluperfect-b1"],
    ),
    GrammarTopic(
        "et-translative-b1",
        "Saav kääne: giidiks ja kella kolmeks",
        "B1",
        "Käänded",
        "Lõpp -ks märgib muu hulgas muutuse tulemust või tähtaega.",
        "„Kati sai giidiks“ ütleb, mis ametisse Kati asus. „Kati õppis teksti reedeks "
        "selgeks“ näitab nii tähtaega kui ka tulemust. Küsimus „Kelleks?“ puudutab ametit, "
        "„Mis ajaks?“ aga seda, millal peab töö valmis olema.",
        structure="giid : giidi → giidiks / uus juht → uueks juhiks / reede → reedeks",
        rules=[
            "Ainsuses lisa -ks omastava käände vormile: töötaja → töötajaks, juht → juhiks.",
            "Omadussõna saab samuti lõpu -ks: saal jäi tühjaks, ta sai uueks juhiks.",
        ],
        examples=[
            GrammarExample("Pärast kursust sai Mari muuseumigiidiks."),
            GrammarExample("Panen töölehed kella kümneks lauale."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Kaarel õppis giidks.",
                "Kaarel õppis giidiks.",
                "Omastav on „giidi“. Lisa sellele -ks ja saad „giidiks“.",
            ),
        ],
        related=["et-essive-b1", "et-terminative-b1", "et-case-modifiers-b1"],
    ),
    GrammarTopic(
        "et-essive-b1",
        "Olev kääne: giidina ja külastajana",
        "B1",
        "Käänded",
        "Lõpp -na näitab, mis rollis või millises seisundis keegi midagi teeb.",
        "„Läksin muuseumi külastajana“ tähendab, et läksin näitust vaatama. "
        "„Töötan muuseumis giidina“ kirjeldab mu ametit. Võrdle „õppisin giidiks“: "
        "siin on tähelepanu sellel, kelleks ma õppisin.",
        structure="kellena? giidina, õpetajana / millena? näitena / millisena? noorena",
        rules=[
            "Ainsuses lisa -na omastavale: laps → lapse → lapsena.",
            "Ametit kirjeldades võrdle „töötan juhina“ ja „sain juhiks“.",
        ],
        examples=[
            GrammarExample("Üliõpilasena töötasin suviti piletikassas."),
            GrammarExample("Täna osalen töötoas külalisena."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Töötan siin õpetajaks juba kolmandat aastat.",
                "Töötan siin õpetajana juba kolmandat aastat.",
                "Praeguse ameti kohta küsime nii: „Kellena sa töötad?“",
            ),
        ],
        related=["et-translative-b1", "et-case-modifiers-b1"],
    ),
    GrammarTopic(
        "et-terminative-b1",
        "Rajav kääne: trepini, õhtuni",
        "B1",
        "Käänded",
        "Lõpp -ni märgib ruumilist või ajalist piiri.",
        "„Kõndige trepini“ ütleb, kui kaugele minna. „Olen siin kella viieni“ näitab, "
        "kui kaua ma siin olen. Võrdle „Olen kella viieks kohal“: viis on sel juhul "
        "minu saabumise tähtaeg.",
        structure="kust kuhu? kassast trepini / mis ajast mis ajani? kella kahest viieni",
        rules=[
            "Ainsuses lisa -ni omastavale: trepp → trepi → trepini, viis → viie → viieni.",
            "Alguspunkti saad märkida lõpuga -st: esmaspäevast reedeni.",
        ],
        examples=[
            GrammarExample("Saatsin külalised väravani ja läksin siis tagasi."),
            GrammarExample("Näitus jääb avatuks augusti lõpuni."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Ekskursioon kestab kella kahest neljaks.",
                "Ekskursioon kestab kella kahest neljani.",
                "Kui märgid kestuse alguse ja lõpu, kasuta paari „kahest neljani“.",
            ),
        ],
        related=["et-translative-b1", "et-case-modifiers-b1"],
    ),
    GrammarTopic(
        "et-comitative-b1",
        "Kaasaütlev kääne: sõbraga, aeruga",
        "B1",
        "Käänded",
        "Lõpp -ga näitab muu hulgas kaaslast või vahendit.",
        "Võrdle kaht küsimust: „Kellega sa matkale lähed?“ ja „Millega sa jõge ületad?“ "
        "Vastuses „Lähen sõbraga ja ületan jõe kanuuga“ märgib „sõbraga“ kaaslast ja "
        "„kanuuga“ liikumisvahendit.\n\n"
        "Mitme kaaslase puhul leia kõigepealt mitmuse omastav. Selle lõpus on tavaliselt "
        "-de või -te. Õpi vormid paarikaupa, sest ka tüvi võib muutuda: sõbrad – sõprade, "
        "lapsed – laste, head – heade. Nüüd lisa nimisõnale -ga: sõpradega, lastega.",
        structure="kellega? sõbraga / millega? kanuuga, aeruga / koos lastega",
        rules=[
            "Lisa -ga omastava vormile: sõber → sõbra → sõbraga, lapsed → laste → lastega.",
            "Sõna „koos“ võib kaaslast rõhutada. Käändelõpp jääb alles: koos sõbraga.",
        ],
        examples=[
            GrammarExample("Leppisin matkajuhiga kokku, kus me kohtume."),
            GrammarExample("Lükkasin kanuu mõlaga kaldast eemale."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Sõidan koos vend jõele.",
                "Sõidan koos vennaga jõele.",
                "Kaaslase puhul lisa omastavale „venna“ lõpp -ga ka pärast sõna „koos“.",
            ),
        ],
        related=["et-abessive-b1", "et-case-modifiers-b1"],
    ),
    GrammarTopic(
        "et-abessive-b1",
        "Ilmaütlev kääne: ilma kaardita",
        "B1",
        "Käänded",
        "Lõpuga -ta väljendame, et keegi või miski puudub.",
        "„Läksime ilma giidita“ ja „Läksime giidita“ annavad mõlemad teada, et giidi "
        "kaasas ei olnud. Võrdle „Sõitsime giidiga“: nüüd oli giid meiega koos.",
        structure="kelleta? giidita / milleta? kaardita / ilma päästevestita",
        rules=[
            "Lisa -ta omastavale: kaart → kaardi → kaardita, vest → vesti → vestita.",
            "Sõna „ilma“ võib ära jätta, aga puudumist näitav käändelõpp peab alles jääma.",
        ],
        examples=[
            GrammarExample("Ilma päästevestita me jõele ei lähe."),
            GrammarExample("Sain seekord kõrvalise abita hakkama."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Me ei lähe ilma kaart metsa.",
                "Me ei lähe ilma kaardita metsa.",
                "Küsimusele „Milleta?“ vastab siin „kaardita“.",
            ),
        ],
        related=["et-comitative-b1", "et-case-modifiers-b1"],
    ),
    GrammarTopic(
        "et-case-modifiers-b1",
        "Omadussõna neljas viimases käändes",
        "B1",
        "Ühildumine",
        "Rajavas, olevas, ilmaütlevas ja kaasaütlevas käändes jääb eestäiend omastavasse.",
        "Võrdle „uueks juhiks“ ja „uue juhina“. Esimeses ühendis on mõlemal sõnal "
        "lõpp -ks. Teises saab lõpu -na ainult nimisõna. Sama põhimõte kehtib ühendites "
        "„uue sillani“, „uue aeruta“ ja „uue aeruga“.",
        structure="vana sillani / vana sõbrana / vana kaardita / vana kaardiga",
        rules=[
            "Lõpud -ni, -na, -ta ja -ga lisa neis ühendites ainult nimisõnale.",
            "Mitmuse korral kasuta ka omadussõna mitmuse omastavat: heade sõpradega.",
        ],
        examples=[
            GrammarExample("Sõudsime vana puusillani."),
            GrammarExample("Ületasime jõe väikese punase kanuuga."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Matkasin koos headega sõpradega.",
                "Matkasin koos heade sõpradega.",
                "Sõna „heade“ näitab mitmust, kaasaütleva lõpu saab ainult „sõpradega“.",
            ),
        ],
        related=["et-terminative-b1", "et-essive-b1", "et-abessive-b1", "et-comitative-b1"],
    ),
    GrammarTopic(
        "et-conditional-b1",
        "Tingiv kõneviis: ma tuleksin või ma tuleks",
        "B1",
        "Kõneviisid",
        "Tingiva kõneviisiga väljendame soovi, ettepanekut või kujuteldavat võimalust.",
        "„Ma tulen proovi“ on kindel teade. „Ma tuleksin hea meelega proovi“ väljendab "
        "soovi. Isikulõpu võib ära jätta, kui tegija on selge: „Ma tuleks hea meelega "
        "proovi.“ Mõlemad tingiva kõneviisi vormid sobivad kirjakeelde.",
        structure="tuleksin, tuleksid, tuleks, tuleksime, tuleksite, tuleksid / ma tuleks",
        rules=[
            "Lähtu oleviku mina-vormist: mängin → mängiksin, saan → saaksin.",
            "Eituses kasuta kõigi isikutega lühikest vormi: ma ei tuleks, me ei tuleks.",
        ],
        examples=[
            GrammarExample("Prooviksime täna kõigepealt uut laulu."),
            GrammarExample("Ma ei muudaks praegu loo algust."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Me ei mängiksime seda lugu täna.",
                "Me ei mängiks seda lugu täna.",
                "Eitavas tingivas kõneviisis ei lisata isikulõppu.",
            ),
        ],
        related=["et-polite-requests-b1", "et-conditions-b1"],
    ),
    GrammarTopic(
        "et-polite-requests-b1",
        "Viisakas palve: kas saaksite ja kas ma tohiksin",
        "B1",
        "Kõneviisid",
        "Eristame teisele inimesele suunatud palvet ja enda jaoks loa küsimist.",
        "„Kas saaksite akna avada?“ on palve vestluskaaslasele. „Kas ma tohiksin akna "
        "avada?“ tähendab, et tahan ise akna avada ja küsin selleks luba. Mõlemas "
        "küsimuses on põhitegusõna da-tegevusnimes.",
        structure="kas saaksid / saaksite + aidata? / kas ma tohiksin + proovida?",
        rules=[
            "Kui kasutad isikulõppu, vali sinatades „saaksid“ ja teietades „saaksite“.",
            "Pärast „tohiksin“ ja „saaksite“ kasuta siin da-tegevusnime: jääda, tulla, teha.",
        ],
        examples=[
            GrammarExample("Kas saaksite meile homseks väikese saali broneerida?"),
            GrammarExample("Kas ma tohiksin su kitarri proovida?"),
        ],
        common_mistakes=[
            GrammarMistake(
                "Kas saaksite ukse lahti tegema?",
                "Kas saaksite ukse lahti teha?",
                "Selles palves vastab „teha“ küsimusele „Mida te saaksite teha?“.",
            ),
        ],
        related=["et-conditional-b1", "et-conditions-b1"],
    ),
    GrammarTopic(
        "et-conditions-b1",
        "Tingimus ja tagajärg: kui …, siis …",
        "B1",
        "Tingimuslaused",
        "Võrdleme kindlat plaani võimaliku olukorraga, mida praegu ainult ette kujutame.",
        "„Kui saal vabaneb, siis helistan sulle“ on lubadus juhuks, kui saal vabaneb. "
        "„Kui meil oleks oma saal, teeksime sagedamini proovi“ kirjeldab kujuteldavat "
        "olukorda ja selle võimalikku tagajärge.",
        structure="kui jõuan, siis tulen / kui jõuaksin, tuleksin",
        rules=[
            "Tulevikku puudutavas kokkuleppes sobib sageli olevik: kui lõpetan, helistan.",
            "Sõna „siis“ võib ära jätta. Kui kõrvallause on ees, jääb selle lõppu koma.",
        ],
        examples=[
            GrammarExample("Kui buss tuleb õigel ajal, jõuan kella kuueks proovi."),
            GrammarExample("Kui mul oleks auto, võtaksin võimendi kaasa."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Kui ruum oleks suurem mahuksime kõik ära.",
                "Kui ruum oleks suurem, mahuksime kõik ära.",
                "Koma eraldab tingimust väljendava kõrvallause pealausest.",
            ),
        ],
        related=["et-conditional-b1", "et-polite-requests-b1"],
    ),
    GrammarTopic(
        "et-pluperfect-b1",
        "Enneminevik: olime juba alustanud",
        "B1",
        "Ajavormid",
        "Enneminevik näitab, mis oli juhtunud enne teist minevikuhetke.",
        "„Kui külaline kohale jõudis, oli saade juba alanud.“ Külalise saabumine on "
        "minevikuhetk, kust vaatame tagasi saate algusele. Võrdle „saade on alanud“: "
        "see kirjeldab olukorda praegu.",
        structure="olin / olid / oli / olime / olite / olid + alustanud",
        rules=[
            "Pane „olema“ lihtminevikku ja lisa põhitegusõna nud-vorm.",
            "Varasem sündmus võib lauses olla ka teisel kohal: kui tulin, oli ta lahkunud.",
        ],
        examples=[
            GrammarExample("Kella kuueks olime kõik küsimused läbi arutanud."),
            GrammarExample("Tundsin tema hääle ära, sest olin temaga varem telefonis rääkinud."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Kui saade algas, olime juba heliproovi tegime.",
                "Kui saade algas, olime juba heliproovi teinud.",
                "Enneminevikus käib „olime“ koos nud-vormiga „teinud“.",
            ),
        ],
        related=["et-perfect-b1", "et-negative-pluperfect-b1", "et-time-links-b1"],
    ),
    GrammarTopic(
        "et-negative-pluperfect-b1",
        "Eitav enneminevik: ei olnud veel jõudnud",
        "B1",
        "Ajavormid",
        "Ütleme, mis polnud kindlaks minevikuhetkeks veel juhtunud.",
        "„Külaline pole veel helistanud“ kirjeldab praegust seisu. „Saate alguseks polnud "
        "külaline veel helistanud“ kirjeldab seisu saate alguses. Hiljem võis ta helistada, "
        "aga sellest lause meile ei räägi.",
        structure="ei olnud + helistanud / polnud + helistanud",
        rules=[
            "Kõigi isikute puhul sobib „ei olnud“ või selle lühivorm „polnud“.",
            "Sõna „veel“ rõhutab, et selleks hetkeks polnud oodatud sündmus aset leidnud.",
        ],
        examples=[
            GrammarExample("Ma ei olnud enne seda õhtut kordagi otse-eetris rääkinud."),
            GrammarExample("Kui telefon helises, polnud me veel salvestust lõpetanud."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Me ei olime varem mikrofoni proovinud.",
                "Me ei olnud varem mikrofoni proovinud.",
                "„Olime“ on jaatav vorm. Eitavas lauses kasuta „ei olnud“.",
            ),
        ],
        related=["et-pluperfect-b1", "et-perfect-b1"],
    ),
    GrammarTopic(
        "et-time-links-b1",
        "Enne kui, pärast seda kui ja samal ajal kui",
        "B1",
        "Ajamääruslaused",
        "Näitame, millised sündmused järgnesid üksteisele ja millised toimusid samal ajal.",
        "„Enne kui saade algas, proovisime mikrofoni“ ja „Pärast seda kui olime mikrofoni "
        "proovinud, algas saade“ annavad edasi sama sündmuste järjekorra. „Samal ajal kui "
        "mina rääkisin, otsis kaaslane järgmist laulu“ kirjeldab kahte kattuvat tegevust.",
        structure="enne kui …, … / pärast seda kui …, … / samal ajal kui …, …",
        rules=[
            "„Enne kui“ juhatab sisse hilisema, „pärast seda kui“ varasema sündmuse.",
            "Kui alustad lauset ajamääruslausega, pane selle lõppu koma.",
        ],
        examples=[
            GrammarExample("Enne kui läksime eetrisse, panin telefoni hääletuks."),
            GrammarExample("Samal ajal kui külaline vastas, kirjutasin üles järgmise küsimuse."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Enne kui muusika lõppes avasin mikrofoni.",
                "Enne kui muusika lõppes, avasin mikrofoni.",
                "Koma pärast sõna „lõppes“ märgib kõrvallause lõppu.",
            ),
        ],
        related=["et-pluperfect-b1", "et-negative-pluperfect-b1"],
    ),
    GrammarTopic(
        "et-relative-kes-mis-b1",
        "Täpsustav kõrvallause sõnaga „kes“ või „mis“",
        "B1",
        "Põimlaused",
        "Lisame inimesele või esemele kirjelduse, mis aitab seda teistest eristada.",
        "„Otsin mehaanikut. Ta parandas mu ratast.“ Need laused saab ühendada: "
        "„Otsin mehaanikut, kes parandas mu ratast.“ Eseme kohta sobib „mis“: "
        "„Otsin kruvi, mis kukkus põrandale.“",
        structure="mehaanik, kes … / kruvi, mis … / rattad, mis …",
        rules=[
            "Kasuta inimese puhul „kes“ ja elutu eseme puhul „mis“.",
            "Kui täpsustav kõrvallause on pealause keskel, eralda see mõlemalt poolt komaga.",
        ],
        examples=[
            GrammarExample("Poiss, kes mu ratta leidis, elab kõrvalmajas."),
            GrammarExample("Näitasin mehaanikule ketti, mis sõidu ajal maha tuli."),
        ],
        common_mistakes=[
            GrammarMistake(
                "See on pidur, kes teeb imelikku häält.",
                "See on pidur, mis teeb imelikku häält.",
                "Tavalises rikkekirjelduses on pidur ese ja selle kohta sobib „mis“.",
            ),
        ],
        related=["et-relative-cases-b1", "et-relative-place-b1"],
    ),
    GrammarTopic(
        "et-relative-cases-b1",
        "Keda, kellele, mida ja millega",
        "B1",
        "Põimlaused",
        "Siduv asesõna saab käände selle järgi, mis ülesanne tal kõrvallauses on.",
        "„Helistasin mehaanikule“ vastab küsimusele „Kellele?“. Seetõttu ütleme "
        "„Mehaanik, kellele helistasin, on kohal“. Pealauses on „mehaanik“ nimetavas, "
        "aga kõrvallauses vajame alaleütlevat vormi „kellele“.",
        structure="ootan keda? → keda ootan / sõidan millega? → millega sõidan",
        rules=[
            "Koosta kõigepealt eraldi lause ja küsi tegusõna juurde sobiv küsimus.",
            "Võrdle vorme inimese ja eseme kohta: keda – mida, kellele – millele, kellega – millega.",
        ],
        examples=[
            GrammarExample("Meister, kellega ma eile rääkisin, kontrollis pidureid."),
            GrammarExample("Ratas, millega ma tööl käin, vajab uut ketti."),
        ],
        common_mistakes=[
            GrammarMistake(
                "See on võti, mida ma mutri lahti keerasin.",
                "See on võti, millega ma mutri lahti keerasin.",
                "Keerasin mutri lahti võtmega. Vahendi kohta küsin „Millega?“.",
            ),
        ],
        related=["et-relative-kes-mis-b1", "et-comitative-b1", "et-relative-place-b1"],
    ),
    GrammarTopic(
        "et-relative-place-b1",
        "Koha täpsustamine: kus, kuhu ja kust",
        "B1",
        "Põimlaused",
        "Eristame asukohta, sihtkohta ja lähtekohta täpsustavas kõrvallauses.",
        "Üks ja sama töökoda võib olla koht, kus ratas seisab, kuhu ma ratta viin või "
        "kust ma ratta kätte saan. Sõna valimiseks vaata, mis toimub kõrvallauses.",
        structure="koht, kus ootan / koht, kuhu lähen / koht, kust tulen",
        rules=[
            "Asukoha või tegevuspaiga kohta küsi „Kus?“.",
            "Liikumise sihi märkimiseks kasuta „kuhu“, alguspunkti märkimiseks „kust“.",
        ],
        examples=[
            GrammarExample("Pood, kust ma kiivri ostsin, asub jaama kõrval."),
            GrammarExample("Näita mulle kohta, kuhu sa ratta jätsid."),
        ],
        common_mistakes=[
            GrammarMistake(
                "See on maja, kust ma praegu elan.",
                "See on maja, kus ma praegu elan.",
                "Elukohta kirjeldades küsime „Kus ma elan?“.",
            ),
        ],
        related=["et-relative-kes-mis-b1", "et-relative-cases-b1"],
    ),
    GrammarTopic(
        "et-reported-speech-b1",
        "Otsekõnest kaudkõneks: ta ütles, et …",
        "B1",
        "Kaudkõne",
        "Anname teise inimese teate edasi oma vaatenurgast.",
        "Esmaspäeval ütles Lea mulle: „Ma toon sulle homme võtme.“ Teisipäeva hommikul "
        "võin öelda: „Lea ütles, et ta toob mulle täna võtme.“ Võtme tooja, saaja ja "
        "päev jäävad samaks, kuigi neid tähistavad sõnad muutuvad.",
        structure="naaber ütles, et … / juhatus teatas, et …",
        rules=[
            "Kontrolli, keda tähistasid algses lauses „mina“ ja „sina“, ning vali sobivad asesõnad.",
            "Kui räägid juhtunust hiljem, võid „homme“ asemel nimetada täpse nädalapäeva.",
        ],
        examples=[
            GrammarExample("Naaber ütles, et ta tuleb õhtul koosolekule."),
            GrammarExample("Ühistu teatas, et töömehed alustavad reedel kell kaheksa."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Mari ütles et ta ootab meid õues.",
                "Mari ütles, et ta ootab meid õues.",
                "Sõnaga „et“ algav kõrvallause tuleb siin pealausest komaga eraldada.",
            ),
        ],
        related=["et-indirect-questions-b1", "et-reported-requests-b1"],
    ),
    GrammarTopic(
        "et-indirect-questions-b1",
        "Kaudne küsimus: kas, kes ja millal",
        "B1",
        "Kaudkõne",
        "Edastame küsimuse nii, et kuulaja teab, millist infot küsija soovis.",
        "„Kas uks jääb lahti?“ muutub lauseks „Ta küsis, kas uks jääb lahti“. "
        "Küsimuses „Millal uks lukku läheb?“ on küsisõna juba olemas: „Ta küsis, "
        "millal uks lukku läheb.“",
        structure="ta küsis, kas … / ta tahtis teada, kes … / kas sa tead, millal …?",
        rules=[
            "Jah- või ei-vastust ootava küsimuse saad edasi anda sõnaga „kas“.",
            "Lõpumärk sõltub tervest lausest. Võrdle: „Ma tean, kes tuleb.“ „Kas sa tead, kes tuleb?“",
        ],
        examples=[
            GrammarExample("Alumisel korrusel elav pere küsis, kas õues tohib grillida."),
            GrammarExample("Kas te teate, millal prügivedu algab?"),
        ],
        common_mistakes=[
            GrammarMistake(
                "Naaber tahtis teada millal vesi tagasi tuleb.",
                "Naaber tahtis teada, millal vesi tagasi tuleb.",
                "Kaudse küsimuse ette käib siin koma.",
            ),
        ],
        related=["et-reported-speech-b1", "et-reported-requests-b1"],
    ),
    GrammarTopic(
        "et-reported-requests-b1",
        "Palve edasiandmine: palus mul aidata",
        "B1",
        "Kaudkõne",
        "Täpsustame, kelle poole keegi pöördus ja milles palve seisnes.",
        "Naaber ütles mulle: „Palun hoia ust lahti.“ Võin selle edasi anda nii: "
        "„Naaber palus mul ust lahti hoida.“ Kui ta pöördus kogu meie pere poole, "
        "ütlen „Naaber palus meil ust lahti hoida“.",
        structure="palus + kellel? mul, sul, tal, meil, teil, neil + mida teha?",
        rules=[
            "Selles lausemallis on tegija alalütlevas käändes: palus naabril, palus lastel.",
            "Tegevust väljenda da-tegevusnimega: aidata, oodata, lahti teha.",
        ],
        examples=[
            GrammarExample("Ühistu palus elanikel reedel autod mujale viia."),
            GrammarExample("Palusin tal pärast koosolekut mulle helistada."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Naaber palus meil vaiksemalt rääkima.",
                "Naaber palus meil vaiksemalt rääkida.",
                "Pärast „palus meil“ vasta küsimusele „Mida teha?“ vormiga „rääkida“.",
            ),
        ],
        related=["et-reported-speech-b1", "et-indirect-questions-b1", "et-polite-requests-b1"],
    ),
]
