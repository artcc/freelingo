"""Slovak A1 grammar, spelling and pronunciation."""

from app.data._types import GrammarExample, GrammarMistake, GrammarTopic

A1_GRAMMAR_TOPICS: list[GrammarTopic] = [
    GrammarTopic(
        "sk-alphabet-a1",
        "Slovenská abeceda a diakritika",
        "A1",
        "Písmo a výslovnosť",
        "Spoznávame 46 písmen a učíme sa písať mená.",
        "Čítaj zľava doprava. Porovnaj veľké a malé písmená:\n\n"
        "A a, Á á, Ä ä, B b, C c, Č č, D d, Ď ď, Dz dz, Dž dž, E e, É é,\n"
        "F f, G g, H h, Ch ch, I i, Í í, J j, K k, L l, Ĺ ĺ, Ľ ľ, M m,\n"
        "N n, Ň ň, O o, Ó ó, Ô ô, P p, Q q, R r, Ŕ ŕ, S s, Š š, T t, Ť ť,\n"
        "U u, Ú ú, V v, W w, X x, Y y, Ý ý, Z z, Ž ž.\n\n"
        "V abecede má ch svoje miesto za h. Aj dz a dž sú samostatné písmená. "
        "Skús vyhláskovať meno Michal: M – i – ch – a – l.",
        structure="dĺžeň: á · mäkčeň: š · dve bodky: ä · vokáň: ô",
        rules=[
            "Mená ľudí a názvy miest píš s veľkým začiatočným písmenom: Ľuboš, Žilina.",
            "Diakritiku zachovaj aj pri veľkých písmenách: Košice → KOŠICE.",
            "Na začiatku mena píš Ch, pri samých veľkých písmenách CH: Chren → CHREN.",
        ],
        examples=[
            GrammarExample("Ľudmila Šťastná", note="Mäkčene vidíš aj na Ľ a Š."),
            GrammarExample("Nové Zámky", note="Obe slová v názve mesta začínajú veľkým písmenom."),
        ],
        common_mistakes=[GrammarMistake("ZILINA", "ŽILINA", "Názov mesta Žilina sa začína na Ž.")],
        related=["sk-sounds-a1", "sk-length-a1"],
    ),
    GrammarTopic(
        "sk-sounds-a1",
        "Ako znejú c, č, š, ž a mäkké spoluhlásky?",
        "A1",
        "Písmo a výslovnosť",
        "Porovnávame podobné hlásky a hľadáme mäkké spoluhlásky aj bez mäkčeňa.",
        "Pri c vyslov t a s spolu ako jednu hlásku: cena. Pri č podobne spoj t a š: "
        "čaj. Porovnaj s a š v slovách sen a šesť. Pri ž v slove žena cítiš "
        "v hrdle chvenie, pri š v slove škola nie.\n\n"
        "V slovách ďakujem, ťava, deň a ľudia počuješ ď, ť, ň a ľ. "
        "V slove deti počuješ mäkké ď aj ť, hoci mäkčene nevidíš.",
        structure="c – č · s – š · z – ž · d – ď · t – ť · n – ň · l – ľ",
        rules=[
            "Pred e a i v domácich slovách často čítame d, t, n, l mäkko: deti, nič, leto.",
            "Nie vždy ich čítame mäkko. V slovách ten a telefón je prvé t tvrdé.",
            "Krátke i a y znejú rovnako, podobne aj dlhé í a ý. Zapamätaj si zápis: my, vy.",
            "Písmeno ä v slove päť sa v bežnej reči často vyslovuje ako e.",
        ],
        examples=[
            GrammarExample("Čo čítaš?", note="Na začiatku oboch slov počuješ č."),
            GrammarExample("Dobrý deň!", note="Na konci slova deň vyslov mäkké ň."),
        ],
        common_mistakes=[
            GrammarMistake("ďeťi", "deti", "V tomto slove pred e a i nepíšeme mäkčeň.")
        ],
        related=["sk-alphabet-a1", "sk-length-a1"],
    ),
    GrammarTopic(
        "sk-length-a1",
        "Dĺžka slabiky a prízvuk",
        "A1",
        "Písmo a výslovnosť",
        "Dĺžeň mení trvanie hlásky a niekedy aj význam slova.",
        "Porovnaj slová sud a súd. Sud je veľká nádoba. Na súde pracuje sudca. "
        "Pri ú nechaj hlas znieť dlhšie. Prízvuk v samostatnom slove je na prvej "
        "slabike. V slove volám má prízvuk slabika vo, ale dlhá je slabika lám.\n\n"
        "Aj dvojhlásky ia, ie, iu a ô tvoria dlhú slabiku. Pri ô v slove stôl "
        "prejdi plynulo od u k o. Celé slovo má jednu slabiku.",
        structure="a – á · e – é · i – í · o – ó · u – ú · y – ý · l – ĺ · r – ŕ",
        rules=[
            "Dlhú hlásku vyslov dlhšie aj vtedy, keď na nej nie je prízvuk.",
            "Dvojhlásku nerozdeľuj. Slovo biely má dve slabiky: bie-ly.",
            "Po dlhej slabike sa ďalšia dlhá slabika často skracuje: pekný, ale krásny. "
            "Voláme to rytmické krátenie. Má aj výnimky, napríklad slovo páví.",
            "Aj l a r môžu tvoriť slabiku a byť dlhé: stĺp, vŕba.",
        ],
        examples=[
            GrammarExample("Mama má čas.", note="V slove mama sú obe a krátke, v má je dlhé á."),
            GrammarExample("Volám sa Mária.", note="V slove volám je dlhé á v druhej slabike."),
        ],
        common_mistakes=[
            GrammarMistake("Volam sa Eva.", "Volám sa Eva.", "V slove volám je dlhé á.")
        ],
        related=["sk-alphabet-a1", "sk-sounds-a1"],
    ),
    GrammarTopic(
        "sk-pronouns-byt-a1",
        "Ja som, ty si: osobné zámená a sloveso byť",
        "A1",
        "Slovesá a zámená",
        "Predstavujeme sa, tykáme a vykáme.",
        "Keď hovoríš o sebe, povedz „Som Eva.“ Slovo ja často vynecháme. "
        "Keď porovnávaš dvoch ľudí, zámená pomôžu: „Ja som Eva a ty si Jana.“\n\n"
        "Kamarátovi povieš „Ty si Peter?“ Neznámeho dospelého človeka sa zdvorilo "
        "opýtaš „Vy ste pán Kováč?“ Tvar ste používame aj pre viac ľudí.",
        structure="ja som · ty si · on, ona, ono je · my sme · vy ste · oni, ony sú",
        rules=[
            "Keď sa predstavuješ, môžeš začať rovno slovesom: Som Tomáš.",
            "O skupine mužov alebo o zmiešanej skupine ľudí hovoríme oni, o ženách ony.",
            "Pri vykaní jednej osobe použi vy a ste.",
        ],
        examples=[
            GrammarExample("Sme zo Slovenska.", note="Hovorím za seba aj za ďalších ľudí."),
            GrammarExample("Pani Poláková, ste tu?", note="Vykám jednej osobe."),
        ],
        common_mistakes=[
            GrammarMistake("My ste doma.", "My sme doma.", "K zámenu my patrí tvar sme.")
        ],
        related=["sk-nominative-a1", "sk-present-a1", "sk-negation-a1"],
    ),
    GrammarTopic(
        "sk-gender-a1",
        "Ten, tá, to: tri rody",
        "A1",
        "Podstatné mená",
        "S novým slovom si zapamätáme aj jeho rod.",
        "Ukáž na obrázok a povedz: ten dom, tá škola, to mesto. Slová ten, tá, to "
        "pomáhajú určiť rod. V bežnej vete ich nepotrebuješ pred každým menom: "
        "„Tu je škola.“ Keď ukážeš na konkrétnu školu, povieš „Tá škola je tu.“",
        structure="mužský rod: ten · ženský rod: tá · stredný rod: to",
        rules=[
            "Veľa mien mužského rodu sa končí na spoluhlásku: ten brat, ten byt.",
            "Koncovka -a často ukazuje na ženský rod: tá mama. Pozor na výnimky: ten kolega.",
            "Slová ako mesto, pole a dieťa sú stredného rodu: to mesto, to pole, to dieťa.",
            "Aj slovo na spoluhlásku môže byť ženského rodu: tá posteľ.",
        ],
        examples=[
            GrammarExample("Tá žena je lekárka."),
            GrammarExample("To dieťa je tu s mamou."),
        ],
        common_mistakes=[GrammarMistake("ten mesto", "to mesto", "Slovo mesto je stredného rodu.")],
        related=["sk-nominative-a1", "sk-possessives-a1", "sk-adjective-agreement-a1"],
    ),
    GrammarTopic(
        "sk-nominative-a1",
        "Kto je to? Čo je to? Nominatív",
        "A1",
        "Pády",
        "Základným tvarom slova pomenujeme osobu alebo vec.",
        "Na osobu sa pýtame „Kto je to?“ a na vec „Čo je to?“ V odpovedi po "
        "slovách „To je…“ použijeme základný tvar zo slovníka. Volá sa nominatív. "
        "V spojení „To je mama“ slovo to uvádza odpoveď. Nemení sa podľa rodu.\n\n"
        "Nominatív používame aj vtedy, keď hovoríme, kto niečo robí: „Eva číta.“",
        structure="Kto je to? → To je Eva. · Čo je to? → To je kniha.",
        rules=[
            "Keď niekoho predstavíš, povedz napríklad: To je Ján. Ján je učiteľ.",
            "Porovnaj „To je sestra“ a „Tá sestra je tu“. V druhej vete tá patrí k slovu sestra.",
        ],
        examples=[
            GrammarExample("To je môj brat Peter."),
            GrammarExample("Na stole je mapa.", note="Čo je na stole? Mapa."),
        ],
        common_mistakes=[
            GrammarMistake("To je Evu.", "To je Eva.", "Pri predstavení použi meno v nominatíve.")
        ],
        related=["sk-pronouns-byt-a1", "sk-gender-a1", "sk-accusative-a1"],
    ),
    GrammarTopic(
        "sk-plural-a1",
        "Jedna vec alebo viac vecí: množné číslo",
        "A1",
        "Podstatné mená",
        "Pomenujeme viac ľudí a vecí v nominatíve.",
        "Porovnaj „Tu je stôl“ a „Tu sú stoly“. Pri viacerých veciach zmeníme "
        "tvar mena aj slovesa. Koncovky sú rôzne. Nové slovo sa preto uč vo dvojici: "
        "stôl – stoly, posteľ – postele, okno – okná.",
        structure="To je izba. → To sú izby. · To je študent. → To sú študenti.",
        rules=[
            "Pri slovách ako izba a sestra zmeň -a na -y: izby, sestry.",
            "Porovnaj mená osôb a vecí: študenti, kamaráti, ale domy, byty.",
            "Pri niektorých slovách sa mení aj vnútro slova: stôl – stoly, dieťa – deti.",
            "O viacerých osobách alebo veciach povieme sú: Tu sú deti.",
        ],
        examples=[
            GrammarExample("V izbe sú dve okná."),
            GrammarExample("To sú naši susedia.", note="Jeden sused, viacerí susedia."),
        ],
        common_mistakes=[
            GrammarMistake("Tu je stoličky.", "Tu sú stoličky.", "Stoličky sú v množnom čísle.")
        ],
        related=["sk-nominative-a1", "sk-numbers-a1"],
    ),
    GrammarTopic(
        "sk-present-a1",
        "Čo robíš? Prítomný čas",
        "A1",
        "Slovesá",
        "Hovoríme o tom, čo sa deje teraz alebo pravidelne.",
        "Tvar slovesa ukazuje, kto niečo robí. Pri slovese čítať počuješ na konci "
        "slova čítam hlásku m a v slove čítaš hlásku š. Preto stačí povedať "
        "„Čítam.“ Čas spresníš slovami teraz alebo každý deň.\n\n"
        "Porovnaj aj iné slovesá: robiť – robím, robíš, robí, robíme, robíte, robia; "
        "pracovať – pracujem, pracuješ, pracuje, pracujeme, pracujete, pracujú.",
        structure="čítam · čítaš · číta · čítame · čítate · čítajú",
        rules=[
            "Pri ja je na konci často -m, pri ty -š: bývam, bývaš.",
            "Pri my počuješ -me a pri vy -te: robíme, robíte.",
            "Pri oni alebo ony si zapamätaj celý tvar: čítajú, robia, pracujú.",
        ],
        examples=[
            GrammarExample("Teraz pracujem doma."),
            GrammarExample("Večer často čítame."),
        ],
        common_mistakes=[
            GrammarMistake("Ty bývam tu?", "Ty bývaš tu?", "Pri ty má sloveso bývať tvar bývaš.")
        ],
        related=["sk-pronouns-byt-a1", "sk-questions-a1", "sk-negation-a1"],
    ),
    GrammarTopic(
        "sk-possessives-a1",
        "Čí je to kľúč? Môj, tvoj a náš",
        "A1",
        "Zámená",
        "Povieme, komu patrí vec, a spýtame sa na majiteľa.",
        "Najprv si vyber, komu vec patrí: mne, tebe alebo napríklad nám. Potom "
        "sa pozri na rod veci. Aj muž povie „moja taška“ a aj žena povie „môj "
        "kľúč“. Pri spoločných veciach hovoríme náš byt, naša izba, naše okno.\n\n"
        "Keď vec patrí Petrovi, povieme jeho. Keď patrí Eve, povieme jej. "
        "Keď patrí obom, povieme ich.",
        structure="čí kľúč – môj · čia taška – moja · čie pero – moje",
        rules=[
            "Podobne ako môj, moja, moje sa mení aj tvoj, tvoja, tvoje.",
            "Pri vykaní sa pýtame: Je to váš telefón? Je to vaša taška?",
            "Jeho, jej a ich sa nemenia podľa rodu veci: jej byt, jej izba, jej okno.",
        ],
        examples=[
            GrammarExample("Čia je to kniha? Je moja."),
            GrammarExample("Toto je náš dom a toto je ich záhrada."),
        ],
        common_mistakes=[
            GrammarMistake("To je môj posteľ.", "To je moja posteľ.", "Hovoríme tá posteľ.")
        ],
        related=["sk-gender-a1", "sk-questions-a1"],
    ),
    GrammarTopic(
        "sk-questions-a1",
        "Máš čas? Kedy máš čas?",
        "A1",
        "Vety",
        "Rozlišujeme otázku na potvrdenie a otázku na chýbajúcu informáciu.",
        "Porovnaj „Máš čas?“ a „Kedy máš čas?“ Na prvú otázku môžeš odpovedať "
        "„Áno.“ Pri druhej povedz deň alebo čas, napríklad „V piatok.“ Pri bežnej "
        "otázke na áno alebo nie hlas na konci stúpa.",
        structure="Pracuješ? → Áno. · Kde pracuješ? → Doma.",
        rules=[
            "Na osobu sa pýtaj slovom kto, na vec alebo činnosť slovom čo: Kto je tu? Čo robíš?",
            "Na miesto sa pýtaj kde, na čas kedy a na množstvo koľko.",
            "Pri otázke na spôsob použi ako: Ako sa píše tvoje meno?",
        ],
        examples=[
            GrammarExample("Začína sa kurz dnes? Áno, dnes."),
            GrammarExample("Kedy sa začína kurz? Ráno."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Kde máš čas? V stredu.",
                "Kedy máš čas? V stredu.",
                "Ak chceš zistiť deň, pýtaj sa kedy.",
            )
        ],
        related=["sk-nominative-a1", "sk-time-a1", "sk-direction-a1"],
    ),
    GrammarTopic(
        "sk-numbers-a1",
        "Čísla, počty a ceny",
        "A1",
        "Číslovky",
        "Čítame číslice, počítame veci a rozumieme cenám.",
        "Počítaj nahlas: nula, jeden, dva, tri, štyri, päť, šesť, sedem, osem, "
        "deväť, desať. Ďalej: jedenásť, dvanásť, trinásť, štrnásť, pätnásť, "
        "šestnásť, sedemnásť, osemnásť, devätnásť, dvadsať.\n\n"
        "Telefónne číslo čítaj po čísliciach: 090 → nula, deväť, nula. "
        "Pri počítaní vecí si všímaj ich rod a tvar po čísle.",
        structure="jeden stôl, jedna izba, jedno okno · dva stoly, dve izby, dve okná",
        rules=[
            "Rozlišuj osoby a veci mužského rodu: dvaja študenti, ale dva byty.",
            "Pri ženskom a strednom rode použi dve: dve hodiny, dve eurá.",
            "Pri cenách si zapamätaj tieto tvary: jedno euro, dve až štyri eurá, päť eur.",
        ],
        examples=[
            GrammarExample("Tu sú tri stoličky a dve kreslá."),
            GrammarExample("Spolu sú to dve eurá a desať centov.", note="Cena je 2,10 €."),
        ],
        common_mistakes=[GrammarMistake("dva okná", "dve okná", "Okno je stredného rodu.")],
        related=["sk-gender-a1", "sk-plural-a1", "sk-time-a1"],
    ),
    GrammarTopic(
        "sk-time-a1",
        "Koľko je hodín? O koľkej?",
        "A1",
        "Čas",
        "Čítame hodiny a dohodneme si čas stretnutia.",
        "Na otázku „Koľko je hodín?“ odpovieš „Sú tri.“ Ak chceš vedieť, kedy sa "
        "niečo začína, opýtaj sa „O koľkej?“ Odpoveď je „O tretej.“\n\n"
        "Pri polhodine už hovoríme o ďalšej hodine. Pol štvrtej je 3.30. "
        "V správe môžeš čas spresniť slovom ráno alebo popoludní.",
        structure="Je jedna. → O jednej. · Sú dve. → O druhej. · Je päť. → O piatej.",
        rules=[
            "Pri celých hodinách povedz o tretej, o štvrtej, o šiestej, o siedmej, o ôsmej.",
            "Pri polhodine povedz napríklad o pol ôsmej, teda o 7.30.",
            "Spoj deň a čas: v pondelok o deviatej, v stredu o desiatej, vo štvrtok o jedenástej.",
        ],
        examples=[
            GrammarExample("Koľko je hodín? Je pol siedmej.", note="Je 6.30 alebo 18.30."),
            GrammarExample("Kurz sa začína v utorok o pol šiestej popoludní.", note="O 17.30."),
        ],
        common_mistakes=[
            GrammarMistake(
                "O koľkej? O tri.",
                "O koľkej? O tretej.",
                "Keď uvádzaš čas začiatku o 3.00, použi tvar tretej.",
            )
        ],
        related=["sk-questions-a1", "sk-numbers-a1"],
    ),
    GrammarTopic(
        "sk-accusative-a1",
        "Koho alebo čo? Akuzatív",
        "A1",
        "Pády",
        "Po slovesách mať, hľadať a vidieť pomenujeme osobu alebo vec.",
        "Porovnaj „Tu je Eva“ a „Vidím Evu“. Kto je tu? Eva. Koho vidím? Evu. "
        "V druhej vete je meno v akuzatíve. Rovnako sa pýtame na vec: "
        "„Čo máš?“ – „Mám tašku.“ V kaviarni môžeš povedať aj „Kávu, prosím.“",
        structure="tá voda → mám vodu · ten čaj → mám čaj · to jablko → mám jablko",
        rules=[
            "Pri ženských menách na -a zmeň v jednotnom čísle -a na -u: sestra – sestru.",
            "Pri mužských menách osôb často pridaj -a: brat – brata, učiteľ – učiteľa.",
            "Pri veciach mužského rodu a pri strednom rode tvar ostáva: kupujem chlieb a mlieko.",
        ],
        examples=[
            GrammarExample("Eva hľadá brata.", note="Kto hľadá? Eva. Koho hľadá? Brata."),
            GrammarExample("Prosím si polievku a čaj.", note="Čo si prosím? Polievku a čaj."),
        ],
        common_mistakes=[GrammarMistake("Mám taška.", "Mám tašku.", "Po mám sa pýtame čo? Tašku.")],
        related=["sk-nominative-a1", "sk-gender-a1", "sk-adjective-agreement-a1"],
    ),
    GrammarTopic(
        "sk-adjective-agreement-a1",
        "Malý čaj, malá káva, malé jablko",
        "A1",
        "Prídavné mená",
        "Pri opise veci vyberáme správny rod a pád prídavného mena.",
        "Čo je malé? Čaj, káva alebo jablko? V základnom tvare povieme malý čaj, "
        "malá káva a malé jablko. Pri objednávke si všimni, ktoré slová sa menia: "
        "„Prosím si malý čaj.“ – „Prosím si malú kávu.“",
        structure="malý – malá – malé · malá káva → malú kávu",
        rules=[
            "Pri slovách ako malý a veľký vyber v nominatíve podľa rodu -ý, -á alebo -é.",
            "Po dlhej slabike si všimni krátke koncovky: pekný – krásny, pekná – krásna, "
            "pekné – krásne.",
            "Pri ženskom rode v akuzatíve sa malá zmení na malú: malú vodu.",
            "Pri viacerých veciach povedz malé: malé čaje, malé kávy, malé jablká.",
        ],
        examples=[
            GrammarExample("Tá polievka je teplá."),
            GrammarExample("Dám si studenú vodu a teplý čaj."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Prosím si veľká kávu.",
                "Prosím si veľkú kávu.",
                "Obe slová sú v akuzatíve: akú kávu? Veľkú.",
            )
        ],
        related=["sk-gender-a1", "sk-accusative-a1", "sk-plural-a1"],
    ),
    GrammarTopic(
        "sk-negation-a1",
        "Nie, ďakujem. Nie som a nemám",
        "A1",
        "Zápor",
        "Odmietneme ponuku alebo povieme, čo nerobíme.",
        "Samotné nie stačí ako krátka odpoveď. Keď pridáš vetu, použi aj záporný "
        "tvar slovesa: „Máš čas?“ – „Nie, nemám.“ Pri slovese byť sa zápor tvorí "
        "inak: „Si doma?“ – „Nie, nie som.“",
        structure="nie som · nie si · nie je · nie sme · nie ste · nie sú",
        rules=[
            "Pri slovese byť píš nie osobitne: Káva nie je horúca.",
            "Pri väčšine ostatných slovies píš ne- spolu so slovesom: nejem, nepijem, nechcem.",
            "Pri slušnom odmietnutí môžeš pridať poďakovanie: Nie, ďakujem.",
        ],
        examples=[
            GrammarExample("Mlieko nepijem."),
            GrammarExample("Nie sme hladní, ďakujeme."),
        ],
        common_mistakes=[
            GrammarMistake("Ne som doma.", "Nie som doma.", "Záporný tvar slovesa som je nie som.")
        ],
        related=["sk-pronouns-byt-a1", "sk-present-a1", "sk-modals-a1"],
    ),
    GrammarTopic(
        "sk-place-a1",
        "Kde je zastávka? Tu, tam, vľavo a vpravo",
        "A1",
        "Miesto",
        "Povieme, kde sa niekto alebo niečo nachádza.",
        "Pri otázke „Kde?“ hľadáš miesto. Ukáž blízko seba a povedz tu. Keď "
        "ukazuješ ďalej, povedz tam. Vľavo a vpravo pomôžu, keď stojíte vedľa "
        "seba a pozeráte sa rovnakým smerom.\n\n"
        "Ako celé spojenia si zapamätaj v meste, v centre, na ulici, na stanici "
        "a na zastávke.",
        structure="Kde je pošta? → Je tam vľavo. · Kde si? → Som na stanici.",
        rules=[
            "Pri jednej veci použi je, pri viacerých sú: Kde je vlak? Kde sú autobusy?",
            "Doma odpovedá na otázku kde: Teraz som doma.",
        ],
        examples=[
            GrammarExample("Vpravo je hotel a vľavo je park."),
            GrammarExample("Čakám na zastávke v centre."),
        ],
        common_mistakes=[
            GrammarMistake("Som domov.", "Som doma.", "Pri otázke kde používame doma.")
        ],
        related=["sk-questions-a1", "sk-direction-a1"],
    ),
    GrammarTopic(
        "sk-direction-a1",
        "Kam ideš? Do centra alebo na stanicu?",
        "A1",
        "Smer",
        "Rozlišujeme miesto a cieľ cesty a rozumieme krátkym pokynom.",
        "Kde si teraz? Na stanici. Kam ideš? Do centra. Porovnaj dvojice "
        "v centre – do centra, v meste – do mesta, na stanici – na stanicu. "
        "Uč sa ich spolu ako odpovede na dve rôzne otázky.\n\n"
        "Na ulici môžeš počuť: „Choďte rovno. Potom odbočte doprava.“ "
        "Doprava znamená na pravú stranu, doľava na ľavú.",
        structure="ísť: idem · ideš · ide · ideme · idete · idú",
        rules=[
            "Pri cieli cesty použi napríklad do školy, do práce, na poštu alebo na zastávku.",
            "K otázke kam patrí domov, k otázke kde patrí doma.",
            "Jednému kamarátovi povedz choď, pri vykaní alebo viacerým ľuďom choďte.",
        ],
        examples=[
            GrammarExample("Kam ide tento autobus? Ide na stanicu."),
            GrammarExample("Idem domov pešo."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Kam ideš? Na stanici.",
                "Kam ideš? Na stanicu.",
                "Na stanici je miesto, na stanicu je cieľ.",
            )
        ],
        related=["sk-place-a1", "sk-accusative-a1", "sk-requests-a1"],
    ),
    GrammarTopic(
        "sk-coordination-a1",
        "A, alebo, ale",
        "A1",
        "Spojky",
        "Spájame údaje, ponúkame výber a opravujeme nedorozumenie.",
        "Keď potrebuješ dve veci, spoj ich slovom a: „Lístok a mapu, prosím.“ "
        "Ak sa rozhoduješ medzi dvoma možnosťami, použi alebo. Keď druhá časť "
        "vety vyjadruje rozdiel, pomôže ale.",
        structure="vlak a autobus · vlak alebo autobus · Vlak ide, ale autobus nejde.",
        rules=[
            "V jednoduchom zozname pred posledným a nepíš čiarku: vlak, autobus a električka.",
            "V jednoduchej otázke s výberom stačí jedno alebo: Pešo alebo autom?",
            "Pred ale napíš čiarku: Je to blízko, ale nemám čas.",
        ],
        examples=[
            GrammarExample("Ideme na poštu a potom do obchodu."),
            GrammarExample("Ideš vlakom alebo autobusom? Vlakom, ale až večer."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Idem domov ale nie pešo.",
                "Idem domov, ale nie pešo.",
                "Pred spojkou ale chýba čiarka.",
            )
        ],
        related=["sk-questions-a1", "sk-negation-a1", "sk-direction-a1"],
    ),
    GrammarTopic(
        "sk-modals-a1",
        "Chcem, môžem, musím a potrebujem",
        "A1",
        "Slovesá",
        "Vyjadríme želanie, možnosť a potrebu.",
        "Porovnaj „Chcem ísť domov“ a „Musím ísť domov“. V prvej vete je to moje "
        "želanie, v druhej je to nutné. Keď sa pýtaš na dovolenie, povedz "
        "„Môžem ísť domov?“ Slovo ísť sa pri zmene osoby nemení.",
        structure="chcem, môžem, musím, potrebujem + neurčitok na -ť",
        rules=[
            "Podľa osoby zmeň prvé sloveso: chcem spať, chceš spať, chce spať.",
            "Nemôžem ísť znamená, že to nejde. Nemusím ísť znamená, že to nie je nutné.",
            "Po potrebujem môže byť aj vec v akuzatíve: Potrebujem vodu.",
        ],
        examples=[
            GrammarExample("Musím si sadnúť."),
            GrammarExample("Dnes nemôžem pracovať. Potrebujem oddychovať."),
        ],
        common_mistakes=[
            GrammarMistake("Chcem spím.", "Chcem spať.", "Po chcem použi neurčitok slovesa spať.")
        ],
        related=["sk-present-a1", "sk-negation-a1", "sk-requests-a1"],
    ),
    GrammarTopic(
        "sk-requests-a1",
        "Môžete mi pomôcť? Zdvorilé prosby",
        "A1",
        "Rozhovor",
        "O pomoc požiadame rôzne podľa toho, s kým hovoríme.",
        "Kamarátovi povieš „Môžeš mi pomôcť?“ Neznámemu človeku na ulici vykáš: "
        "„Prepáčte, môžete mi pomôcť?“ Krátke mi označuje človeka, ktorý pomoc "
        "potrebuje. Keď hovoríš za skupinu, použi nám.",
        structure="Môžeš mi pomôcť? · Môžete nám ukázať cestu?",
        rules=[
            "Pri tykaní použi môžeš, pri vykaní alebo pre viac ľudí môžete.",
            "Krátke mi alebo nám daj v týchto otázkach hneď za sloveso: Môžete mi zavolať taxi?",
            "Prosbu môžeš začať slovom prosím: Prosím, môžete mi ukázať cestu?",
        ],
        examples=[
            GrammarExample("Jana, môžeš mi priniesť vodu?"),
            GrammarExample("Pán doktor, môžete nám to zopakovať?"),
        ],
        common_mistakes=[
            GrammarMistake(
                "Môžete mi pomôžete?",
                "Môžete mi pomôcť?",
                "Po môžete nasleduje neurčitok pomôcť.",
            )
        ],
        related=["sk-pronouns-byt-a1", "sk-modals-a1", "sk-pain-a1"],
    ),
    GrammarTopic(
        "sk-pain-a1",
        "Ako sa cítiš? Bolí ma hlava",
        "A1",
        "Zdravie",
        "Pomenujeme časť tela, ktorá nás bolí, a opíšeme, ako nám je.",
        "Na otázku „Čo ťa bolí?“ odpovieš „Bolí ma hlava.“ Tvar bolí alebo bolia "
        "vyberáš podľa časti tela. Pri jednej nohe povieš „Bolí ma noha“, pri "
        "oboch „Bolia ma nohy“.\n\n"
        "Keď nehovoríš o konkrétnej časti tela, použi napríklad „Je mi zle“, "
        "„Je mi zima“ alebo „Je mi dobre“.",
        structure="bolí ma + jedna časť tela · bolia ma + viac častí tela · je mi + zle",
        rules=[
            "Časť tela je v nominatíve: bolí ma ruka, bolí ma brucho.",
            "Pri bolesti použi ma. Pri pocite tepla alebo chladu použi mi: Je mi teplo.",
            "Pri vykaní sa opýtaj: Čo vás bolí? Ako vám je?",
        ],
        examples=[
            GrammarExample("Bolia ma zuby a nemôžem jesť."),
            GrammarExample("Je mi zle. Môžem si sadnúť?"),
        ],
        common_mistakes=[
            GrammarMistake(
                "Bolí ma oči.", "Bolia ma oči.", "Oči sú v množnom čísle, preto použi bolia."
            )
        ],
        related=["sk-nominative-a1", "sk-plural-a1", "sk-requests-a1"],
    ),
]
