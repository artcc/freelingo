"""Standard Slovak C1 grammar in spoken and written interaction."""

from app.data._types import GrammarExample, GrammarMistake, GrammarTopic

C1_GRAMMAR_TOPICS: list[GrammarTopic] = [
    GrammarTopic(
        "sk-source-attribution-c1",
        "Odkiaľ údaj pochádza: podľa správy, ako uvádza autor",
        "C1",
        "Zdroje informácií",
        "Priraď údaj ku konkrétnemu zdroju a odlíš ho od vlastného komentára.",
        "Predložkou „podľa“ uvedieš osobu aj dokument. Ak chceš naznačiť, ako zdroj "
        "k údaju prišiel, použi vetu so spojkou „ako“ a vhodné sloveso. Kým sloveso "
        "„zaznamenal“ odkazuje na pozorovanie, sloveso „odhaduje“ pripúšťa odchýlku.",
        structure="podľa + genitív / ako uvádza zdroj, …",
        rules=[
            "Za úvodným spojením „podľa správy“ bežne nepíš čiarku.",
            "Vetu uvedenú spojkou „ako“ oddeľ od hlavnej vety čiarkou.",
        ],
        examples=[
            GrammarExample(
                "Podľa správcu stúpla spotreba vody. Podľa mňa za to môže porucha.",
                note="Správca uviedol údaj o spotrebe, príčinu odhaduje hovoriaci.",
            ),
            GrammarExample(
                "Ako odhaduje vedúca útulku, domov si nájde asi polovica šteniat.",
                note="Už voľba slovesa naznačuje, že výsledok ešte nepoznáme.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Podľa najnovšiu správu záujem rastie.",
                "Podľa najnovšej správy záujem rastie.",
                "Predložka „podľa“ si vyžaduje genitív aj pri rozvitom podstatnom mene.",
            ),
        ],
        related=["sk-reported-evidence-c1", "sk-inference-c1"],
    ),
    GrammarTopic(
        "sk-reported-evidence-c1",
        "Sprostredkovaná správa: vraj, údajne, má ísť o",
        "C1",
        "Zdroje informácií",
        "Podaj cudziu správu tak, aby bolo zrejmé, že si ju sám neoveril.",
        "Častice „vraj“ a „údajne“ pripisujú informáciu inému zdroju. Samy osebe "
        "neznamenajú, že správa je nepravdivá. V správach sa v podobnom význame používa "
        "aj sloveso „mať“ s neurčitkom. V pokynoch však tá istá väzba vyjadruje úlohu.",
        structure="vraj / údajne + tvrdenie; podľa svedkov má ísť o + akuzatív",
        rules=[
            "V rozhovore je bežné „vraj“, v spravodajstve sa často používa „údajne“.",
            "Ak sa „má prísť“ dá chápať aj ako pokyn, spresni, odkiaľ správa pochádza.",
        ],
        examples=[
            GrammarExample(
                "Lanovku vraj opäť spustili, ale na stanici mi to zatiaľ nepotvrdili.",
                note="Hovoriaci uvádza aj výsledok svojho pokusu o overenie.",
            ),
            GrammarExample(
                "Podľa prvých správ má ísť o poruchu na vedení.",
                note="Spojenie „má ísť o“ tu uvádza predbežné vysvetlenie.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Podľa prvých správ má ísť o poruche.",
                "Podľa prvých správ má ísť o poruchu.",
                "Po „má ísť o“ sa pýtame „o čo?“, nie „o čom?“.",
            ),
        ],
        related=["sk-source-attribution-c1", "sk-inference-c1"],
    ),
    GrammarTopic(
        "sk-inference-c1",
        "Úsudok zo stôp: zrejme, asi, musel",
        "C1",
        "Miera istoty",
        "Vyjadri, nakoľko ťa dostupné stopy presvedčili o príčine udalosti.",
        "Keď pri dverách nájdeš mokré čižmy, zvolaním „Muselo pršať!“ vyjadruješ silné "
        "presvedčenie o minulom deji. Pri osobe môže „musel“ znamenať aj povinnosť. "
        "Veta so stopou alebo dôvodom pomôže poslucháčovi vybrať správny význam.",
        structure="zrejme / asi + určitý slovesný tvar; musel, musela, muselo + neurčitok",
        rules=[
            "Ak pripúšťaš viacero vysvetlení, zmierni záver časticou „asi“.",
            "Pri úsudku s „musieť“ vyjadri minulý čas na modálnom slovese.",
        ],
        examples=[
            GrammarExample(
                "Sneh je celkom hladký. Cez noc tadiaľto zrejme nikto nešiel.",
                note="Neprítomnosť stôp podporuje domnienku.",
            ),
            GrammarExample(
                "Hodiny stoja a v mrazničke je voda. Prúd musel vypadnúť už včera.",
                note="Dve pozorovania vedú hovoriaceho k pomerne istému záveru.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Podľa stôp tu musela prešla srnka.",
                "Podľa stôp tu musela prejsť srnka.",
                "Rod aj čas vyjadruje tvar „musela“, po ňom nasleduje neurčitok.",
            ),
        ],
        related=["sk-reported-evidence-c1", "sk-modal-scope-c1"],
    ),
    GrammarTopic(
        "sk-polite-distance-c1",
        "Zdvorilá prosba a zhoda pri vykaní",
        "C1",
        "Štýl a oslovenie",
        "Prispôsob prosbu vzťahu k adresátovi a zachovaj správnu zhodu pri vykaní.",
        "Pri vykaní jednej osobe je sloveso v druhej osobe množného čísla aj v minulom "
        "čase a v podmieňovacom spôsobe. Prídavné meno v mennom prísudku sa však riadi "
        "rodom a počtom oslovených osôb. Otázkou s „mohli by ste“ ponecháš priestor "
        "aj na odmietnutie.",
        structure="mohli by ste + neurčitok; boli by ste ochotná / ochotný + neurčitok",
        rules=[
            "Pri oslovení jednej ženy povedz „boli ste spokojná“, pri tykaní „bola si spokojná“.",
            "V osobnom liste píš zámená „Vy“, „Vám“ a „Váš“ na znak úcty s veľkým písmenom.",
        ],
        examples=[
            GrammarExample(
                "Pani riaditeľka, boli by ste ochotná prevziať záštitu nad súťažou?",
                note="Tvar „boli“ vyjadruje vykanie, „ochotná“ sa vzťahuje na jednu ženu.",
            ),
            GrammarExample(
                "Zuzka, mohla by si sa za nás prihovoriť u riaditeľky?",
                note="Aj pri tykaní podmieňovací spôsob zmierňuje prosbu.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Pán vedúci, bol by ste taký láskavý?",
                "Pán vedúci, boli by ste taký láskavý?",
                "Pri spisovnom vykaní má sloveso množné číslo aj pri jednom adresátovi.",
            ),
        ],
        related=["sk-formal-prepositions-c1", "sk-tentative-co-keby-c1"],
    ),
    GrammarTopic(
        "sk-formal-prepositions-c1",
        "Úradné väzby: na základe, v súlade s, vo vzťahu k",
        "C1",
        "Úradný štýl",
        "Rozlíš podklad rozhodnutia, súlad s pravidlom a okruh dotknutých osôb.",
        "Spojenie „na základe“ uvádza, o čo sa rozhodnutie opiera. Výraz „v súlade s“ "
        "hovorí, že postup zodpovedá pravidlu. Spojením „vo vzťahu k“ môžeš vymedziť, "
        "koho sa povinnosť týka. Pri vysvetľovaní nahraď dlhú väzbu kratšou, ak význam ostane.",
        structure="na základe + genitív; v súlade s + inštrumentál; vo vzťahu k + datív",
        rules=[
            "Pri viacslovnom výraze sleduj najmä jeho koncovú predložku.",
            "Ak je podkladom žiadosť a pravidlom zákon, pomenuj každý vzťah osobitne.",
        ],
        examples=[
            GrammarExample(
                "Na základe vašej žiadosti sme v súlade s poriadkom predĺžili výpožičnú lehotu.",
                note="Podnet prišiel od čitateľa, postup umožnil poriadok.",
            ),
            GrammarExample(
                "Aké povinnosti má usporiadateľ vo vzťahu k návštevníkom?",
                note="V rozhovore sa dá povedať aj „voči návštevníkom“.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Postupovali sme v súlade s novému predpisu.",
                "Postupovali sme v súlade s novým predpisom.",
                "Po „v súlade s“ sa pýtame „s čím?“.",
            ),
        ],
        related=["sk-source-attribution-c1", "sk-nominalisation-roles-c1"],
    ),
    GrammarTopic(
        "sk-nominalisation-roles-c1",
        "Kto čo urobil: od slovesného podstatného mena k vete",
        "C1",
        "Menné vyjadrovanie",
        "Pri rozvíjaní stručných úradných formulácií zachovaj úlohy účastníkov.",
        "Zo spojenia „komisia posúdila návrh“ môže vzniknúť „posúdenie návrhu komisiou“. "
        "Predmet sa z akuzatívu presunie do genitívu a pôvodca deja sa vyjadrí "
        "inštrumentálom. Samotné spojenie „hodnotenie žiakov“ však pripúšťa dva výklady: "
        "žiaci môžu hodnotiť aj byť hodnotení.",
        structure="po posúdení návrhu komisiou → po tom, čo komisia posúdila návrh",
        rules=[
            "Pri návrate k slovesu obnov jeho pôvodnú väzbu: posúdiť koho alebo čo.",
            "Ak z textu nevyplýva, kto koná, vyžiadaj si spresnenie alebo pôvodcu vynechaj.",
        ],
        examples=[
            GrammarExample(
                "Po schválení rozpočtu poslancami mesto vypísalo súťaž.",
                note="Rozpočet schválili poslanci, súťaž vypísalo mesto.",
            ),
            GrammarExample(
                "Keď úrad doručí rozhodnutie žiadateľovi, začne plynúť lehota.",
                note="V spojení „doručenie rozhodnutia žiadateľovi“ zostáva príjemca v datíve.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Po overení podpis krajským úradom doklad vrátime.",
                "Po overení podpisu krajským úradom doklad vrátime.",
                "Pri podstatnom mene „overenie“ je predmet deja v genitíve.",
            ),
        ],
        related=["sk-formal-prepositions-c1", "sk-reported-requests-c1"],
    ),
    GrammarTopic(
        "sk-conditional-offer-c1",
        "Protinávrh: pristúpili by sme na to, keby…",
        "C1",
        "Rokovanie",
        "Ponúkni ústupok a uveď, čo zaň očakávaš od druhej strany.",
        "V dvojici „pristúpili by sme …, keby ste …“ predkladáš možnosť na zváženie. "
        "Oznamovacím spôsobom v spojení „pristúpime …, ak …“ môžeš jasnejšie prisľúbiť, "
        "čo urobíš po splnení podmienky. O tom, či už ide o dohodu, rozhoduje aj reakcia "
        "druhej strany.",
        structure="urobili by sme …, keby ste … / urobíme …, ak …",
        rules=[
            "Po „keby“ už nepridávaj ďalšie „by“.",
            "V protinávrhu výslovne odlíš náš ústupok od vášho záväzku.",
        ],
        examples=[
            GrammarExample(
                "Pristúpili by sme na vyšší nájom, keby ste na vlastné náklady vymenili okná.",
                note="Nájomníci ešte len zisťujú, či je výmena možná.",
            ),
            GrammarExample(
                "Ak prevezmete dopravu, odpočítame vám z ceny päťdesiat eur.",
                note="Predávajúci sľubuje konkrétnu zľavu za konkrétnu službu.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Ustúpili by sme, keby by ste skrátili lehotu.",
                "Ustúpili by sme, keby ste skrátili lehotu.",
                "Podmieňovací význam už obsahuje spojka „keby“.",
            ),
        ],
        related=["sk-necessary-condition-c1", "sk-tentative-co-keby-c1"],
    ),
    GrammarTopic(
        "sk-necessary-condition-c1",
        "Nevyhnutná podmienka a postačujúca podmienka",
        "C1",
        "Rokovanie",
        "Zisti, či splnením jedného kritéria získavaš nárok na výsledok.",
        "Pri formulácii „iba vtedy, ak“ bez uvedenej podmienky výsledok nenastane. "
        "Ďalšie požiadavky pritom môžu zostať v platnosti. Výrazom „stačí, ak“ hovoriaci "
        "oznamuje, že na daný účel netreba urobiť nič navyše.",
        structure="iba vtedy, ak … / na to, aby …, stačí, ak …",
        rules=[
            "Pri „iba vtedy, ak“ si over, či treba splniť aj ďalšie podmienky.",
            "Pri „stačí, ak“ pomenuj presne výsledok, na ktorý to stačí.",
        ],
        examples=[
            GrammarExample(
                "Prihlášku posúdime iba vtedy, ak priložíte ukážku práce.",
                note="Bez ukážky sa posudzovanie nezačne. O prijatí zatiaľ nepadlo rozhodnutie.",
            ),
            GrammarExample(
                "Na rezerváciu miesta stačí, ak odpoviete na tento e-mail.",
                note="Na samotnú rezerváciu odpoveď postačí.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Na zaradenie do zoznamu stačí ak odpoviete.",
                "Na zaradenie do zoznamu stačí, ak odpoviete.",
                "Vedľajšiu vetu so spojkou „ak“ oddeľ čiarkou.",
            ),
        ],
        related=["sk-conditional-offer-c1", "sk-exception-clauses-c1"],
    ),
    GrammarTopic(
        "sk-exception-clauses-c1",
        "Výnimka z dohody: okrem prípadov, keď; ibaže by",
        "C1",
        "Rokovanie",
        "Vymedz okolnosť, ktorá môže zmeniť dohodnutý postup.",
        "Spojením „okrem prípadov, keď“ vyčleníš z pravidla celú skupinu prípadov. "
        "Pri konkrétnom pláne môžeš výrazom „ibaže by“ pripustiť možnú prekážku. "
        "Ak má v takej situácii platiť náhradný postup, doplň ho výslovne.",
        structure="pravidlo + okrem prípadov, keď … / plán, ibaže by + l-ové príčastie",
        rules=[
            "Pred vedľajšou vetou s „keď“ napíš čiarku.",
            "Po „ibaže by“ v prvej a druhej osobe doplň príslušný tvar slovesa „byť“.",
        ],
        examples=[
            GrammarExample(
                "Poplatok nevraciame okrem prípadov, keď kurz zruší usporiadateľ.",
                note="Výnimka závisí od toho, kto kurz zruší.",
            ),
            GrammarExample(
                "Prídeme všetci, ibaže by sme museli zostať v práci.",
                note="Povinnosť zostať v práci je možnou prekážkou.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Začneme o ôsmej, ibaže by ste prídete neskôr.",
                "Začneme o ôsmej, ibaže by ste prišli neskôr.",
                "Po „by ste“ patrí tvar „prišli“, aj keď hovoríme o zajtrajšku.",
            ),
        ],
        related=["sk-necessary-condition-c1", "sk-modal-scope-c1"],
    ),
    GrammarTopic(
        "sk-discourse-particles-c1",
        "Častice veď, predsa a vari v dialógu",
        "C1",
        "Tón rozhovoru",
        "Rozpoznaj, či ti partner niečo pripomína, upokojuje ťa alebo sa čuduje.",
        "Časticami „veď“ a „predsa“ sa hovoriaci odvoláva na niečo, čo pokladá za známe "
        "alebo zrejmé. Podľa tónu môže druhého povzbudiť aj pokarhať. Otázka s „vari“ "
        "často naznačuje, že určitá odpoveď by hovoriaceho prekvapila.",
        structure="veď + vysvetlenie; to predsa …; vari + otázka?",
        rules=[
            "Pri hodnotení tónu prihliadaj aj na predchádzajúcu repliku.",
            "Ak chceš položiť neutrálnu otázku bez náznaku očakávania, vynechaj „vari“.",
        ],
        examples=[
            GrammarExample(
                "„Bojím sa, že tam zablúdim.“ — „Veď pôjdem s tebou.“",
                note="Pripomenutie spoločnej cesty má rozptýliť obavy.",
            ),
            GrammarExample(
                "„Vari už odchádzaš? Veď si sotva prišiel!“",
                note="Otázka aj nasledujúca poznámka vyjadrujú prekvapenie nad skorým odchodom.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Veď, to predsa stihneme.",
                "Veď to predsa stihneme.",
                "Úvodnú časticu „veď“ tu od zvyšku vety neoddeľujeme čiarkou.",
            ),
        ],
        related=["sk-tentative-co-keby-c1", "sk-scalar-particles-c1"],
    ),
    GrammarTopic(
        "sk-tentative-co-keby-c1",
        "Návrh v podobe otázky: čo keby sme…?",
        "C1",
        "Tón rozhovoru",
        "Ponúkni zmenu plánu a nechaj ostatných posúdiť, či im vyhovuje.",
        "Otázka „Čo keby sme …?“ môže sama tvoriť celý návrh. V prvej osobe množného čísla "
        "zahŕňa hovoriaceho do riešenia. Pri „Čo keby si …?“ úlohu často prenechávaš "
        "druhému, takže podľa tónu môže veta vyznieť aj ako výčitka.",
        structure="čo keby sme + sloveso na -li? / čo keby si + sloveso na -l alebo -la?",
        rules=[
            "V ustálenom návrhu medzi „čo“ a „keby“ nepíš čiarku.",
            "Ak navrhuješ spoločný krok, použi „sme“ aj vtedy, keď zámeno „my“ vynecháš.",
        ],
        examples=[
            GrammarExample(
                "Čo keby sme si pred hlasovaním vypočuli aj správcu?",
                note="Pýtajúci sa navrhuje postup celej skupine.",
            ),
            GrammarExample(
                "Čo keby si tentoraz odviezla deti ty? Ja ich potom vyzdvihnem.",
                note="Ponuka vlastnej pomoci zmierňuje požiadavku.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Čo keby sme sa stretneme skôr?",
                "Čo keby sme sa stretli skôr?",
                "Po „keby sme“ nasleduje tvar na -li aj pri návrhu do budúcnosti.",
            ),
        ],
        related=["sk-discourse-particles-c1", "sk-conditional-offer-c1"],
    ),
    GrammarTopic(
        "sk-corrective-focus-c1",
        "Oprava nedorozumenia: nie komu, ale komu",
        "C1",
        "Dôraz a slovosled",
        "Oprav iba spornú časť výroku a ponechaj ostatné údaje v platnosti.",
        "Ak niekto zamenil príjemcu zásielky, postav vedľa seba obe pomenovania príjemcu. "
        "Väzba slovesa pritom platí aj pre výraz po „ale“. V rozhovore môžeš správny údaj "
        "presunúť na koniec vety a zvýrazniť hlasom.",
        structure="nie X, ale Y / Y, nie X",
        rules=[
            "Pri oprave zachovaj pád, ktorý vyžaduje sloveso alebo predložka.",
            "Ak sa mení predložka, vyslov ju pri každom člene: nie do haly, ale na ihrisko.",
        ],
        examples=[
            GrammarExample(
                "Kľúče som odovzdala nie vrátnikovi, ale správcovi.",
                note="Oba výrazy odpovedajú na otázku „komu?“.",
            ),
            GrammarExample(
                "Na skúšku príďte vo štvrtok, nie v stredu.",
                note="Oprava sa týka dňa, samotná skúška platí.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Hovorili sme o nájme, nie záloha.",
                "Hovorili sme o nájme, nie o zálohe.",
                "Pri oprave témy zachovaj väzbu „hovoriť o niečom“.",
            ),
        ],
        related=["sk-scalar-particles-c1", "sk-thematic-contrast-c1"],
    ),
    GrammarTopic(
        "sk-modal-scope-c1",
        "Zápor pri modálnych slovesách: nemusíš, nesmieš, môžeš aj neísť",
        "C1",
        "Dosah záporu",
        "Povedz presne, čo je zakázané a čo zostáva na rozhodnutí adresáta.",
        "Vo vete „Nemusíš prísť“ ruší zápor povinnosť prísť. Pri „Nesmieš prísť“ "
        "sa ruší dovolenie. Ak chceš výslovne ponúknuť možnosť neúčasti, môžeš zápor "
        "pripojiť k neurčitku: „Môžeš aj neprísť.“ V písomnom pokyne býva jasnejšie "
        "pomenovať obe možnosti.",
        structure="nemusieť + neurčitok / nesmieť + neurčitok / môcť aj + záporný neurčitok",
        rules=[
            "Pri „nemusíte“ si z kontextu over, či ide o povinnosť alebo o odhad.",
            "V zákaze pomenuj zakázaný úkon kladným neurčitkom po „nesmiete“.",
        ],
        examples=[
            GrammarExample(
                "Originál nemusíte priložiť, ale bez súhlasu ho nesmiete zničiť.",
                note="Priloženie je dobrovoľné, na zničenie treba súhlas.",
            ),
            GrammarExample(
                "Tento údaj nemusí byť správny, radšej ho skontrolujme.",
                note="Tu „nemusí“ vyjadruje pochybnosť o správnosti údaja.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Vstup je zakázaný, preto sem návštevníci nemusia vstúpiť.",
                "Vstup je zakázaný, preto sem návštevníci nesmú vstúpiť.",
                "Tvar „nemusia“ by sám osebe nezakazoval vstup.",
            ),
        ],
        related=["sk-inference-c1", "sk-quantified-negation-c1"],
    ),
    GrammarTopic(
        "sk-quantified-negation-c1",
        "Čiastočný a úplný zápor: nie každý, nikto, ani jeden",
        "C1",
        "Dosah záporu",
        "Zhrň výsledok bez zámeny čiastočného nesúhlasu za jednomyseľné odmietnutie.",
        "Spojením „nie všetci“ odmietaš tvrdenie o celej skupine. Presný počet výnimiek "
        "zostáva otvorený. Ak chceš povedať, že sa nenašiel ani jeden prípad, použi "
        "„nikto“ alebo „ani jeden“ so záporným slovesom.",
        structure="nie každý súhlasil / nie všetci súhlasili / nikto nesúhlasil",
        rules=[
            "V spojení „nie každý prišiel“ sa zápor vzťahuje na slovo „každý“.",
            "Pri „nikto“ daj do záporu aj sloveso a použi jednotné číslo.",
        ],
        examples=[
            GrammarExample(
                "Nie všetci podpísali zápisnicu. Dvaja si ju chceli ešte prečítať.",
                note="Druhá veta spresňuje, prečo niektoré podpisy chýbajú.",
            ),
            GrammarExample(
                "Ani jeden z prítomných sa nezdržal hlasovania.",
                note="Počet ľudí, ktorí sa zdržali, je nulový.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Nikto z členov hlasoval proti.",
                "Nikto z členov nehlasoval proti.",
                "Záporné zámeno „nikto“ vyžaduje v tejto vete aj záporný prísudok.",
            ),
        ],
        related=["sk-modal-scope-c1", "sk-scalar-particles-c1"],
    ),
    GrammarTopic(
        "sk-scalar-particles-c1",
        "Čo je nečakané: dokonca aj, ani len, až",
        "C1",
        "Dôraz a slovosled",
        "Polohou častice ukáž, ktorý údaj prekračuje očakávanie alebo za ním zaostáva.",
        "Výraz „dokonca aj“ vyzdvihuje nečakaný prípad. Pri „ani len“ sa nenaplnilo "
        "ani malé očakávanie. Častica „až“ pri počte môže zdôrazniť vysokú hodnotu, "
        "pri čase zas neskorý okamih. Všímaj si, ku ktorému výrazu častica patrí.",
        structure="dokonca aj + zdôraznený člen; ani len + člen + záporné sloveso",
        rules=[
            "Pri písaní umiestni „dokonca aj“ tesne pred údaj, ktorý chceš vyzdvihnúť.",
            "Pri „až v piatok“ ber do úvahy, s akým skorším termínom sa rátalo.",
        ],
        examples=[
            GrammarExample(
                "Na brigádu prišli dokonca aj ľudia zo susednej doliny.",
                note="Prekvapuje účasť ďalšej skupiny ľudí.",
            ),
            GrammarExample(
                "Čakala som ospravedlnenie, no neprišla ani len krátka správa.",
                note="Hovoriaca by za úplné minimum pokladala krátku správu.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Ani len jeden tím sa prihlásil.",
                "Ani len jeden tím sa neprihlásil.",
                "Ak počet prihlásených nedosiahol ani jeden tím, treba záporné sloveso.",
            ),
        ],
        related=["sk-corrective-focus-c1", "sk-quantified-negation-c1"],
    ),
    GrammarTopic(
        "sk-narrative-perspective-c1",
        "Návrat do minulosti uprostred rozprávania",
        "C1",
        "Stavba príbehu",
        "Oddeľ staršiu spomienku od hlavného deja a naznač, kedy sa k nemu vraciaš.",
        "V slovenčine sa dve rôzne vrstvy minulosti bežne vyjadrujú tým istým minulým "
        "časom. Výraz „dva dni predtým“ sa vzťahuje na bod v príbehu, kým „pred dvoma "
        "dňami“ sa bez ďalšieho kontextu vzťahuje na chvíľu rozprávania.",
        structure="hlavný dej → už deň predtým … → keď som sa vrátil k …",
        rules=[
            "Pred výrazom „dovtedy“ alebo „predtým“ daj poslucháčovi jasný časový bod.",
            "Po dlhšej odbočke pripomeň miesto, čas alebo činnosť, pri ktorej sa dej prerušil.",
        ],
        examples=[
            GrammarExample(
                "Na jeseň som dom predala. Ešte v lete som pritom plánovala pristavať izbu.",
                note="Druhá veta rozpráva o staršom pláne.",
            ),
            GrammarExample(
                "Vlak zastal v Kremnici. Práve tu sme sa kedysi stretli. Teraz som vystúpil sám.",
                note="Slovo „teraz“ nás vracia k ceste vlakom.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Deň pred tým sme našli kľúč.",
                "Deň predtým sme našli kľúč.",
                "Vo význame „o deň skôr“ píš „predtým“ spolu. Porovnaj: „pred tým domom“.",
            ),
        ],
        related=["sk-future-in-past-c1", "sk-historic-present-c1"],
    ),
    GrammarTopic(
        "sk-future-in-past-c1",
        "Budúcnosť z pohľadu postavy: netušil som, že…",
        "C1",
        "Čas v rozprávaní",
        "Rozlíš neskorší skutočný vývoj od pôvodného očakávania postavy.",
        "Po minulom čase v hlavnej vete môžeš vo vedľajšej vete použiť budúci čas, "
        "ak sa dej odohráva neskôr z pohľadu postavy. „Dúfal som, že príde“ necháva "
        "výsledok otvorený. Pri spätnom pohľade veta „Vtedy som ešte netušil, že príde“ "
        "zvyčajne pripravuje čitateľa na skutočný príchod.",
        structure="dúfal som / netušil som, že + prídem, budem čakať",
        rules=[
            "Pri väčšine nedokonavých slovies tvoríme budúci čas pomocou tvaru slovesa byť "
            "a neurčitku: budem čakať. Pri slovese ísť však povieme pôjdem.",
            "Pri dokonavom slovese na vyjadrenie budúcnosti obyčajne stačí tvar „prídem“.",
        ],
        examples=[
            GrammarExample(
                "Verili sme, že do večera nájdeme nocľah. Napokon sme spali v aute.",
                note="Druhá veta odhaľuje, že očakávanie sa nesplnilo.",
            ),
            GrammarExample(
                "Vtedy ešte netušila, že o rok bude na tom istom pódiu dirigovať.",
                note="Rok sa počíta od opisovanej scény.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Dúfali sme, že do zotmenia budeme nájsť cestu.",
                "Dúfali sme, že do zotmenia nájdeme cestu.",
                "Dokonavé „nájsť“ tu vyjadruje budúci výsledok tvarom „nájdeme“.",
            ),
        ],
        related=["sk-narrative-perspective-c1", "sk-reported-requests-c1"],
    ),
    GrammarTopic(
        "sk-historic-present-c1",
        "Prítomný čas pri rozprávaní o minulosti",
        "C1",
        "Čas v rozprávaní",
        "Zvýrazni zlom v príbehu prechodom do rozprávačského prézentu.",
        "Ak už poslucháč vie, že sa udalosť stala včera, môžeš prejsť do prítomného "
        "času a krok za krokom mu ju predviesť. Keď chceš zhrnúť následky, môžeš sa "
        "vrátiť k minulému času. Pri vecnom zázname udalostí býva prehľadnejší minulý čas.",
        structure="včera sa stalo … → a zrazu vidím … → napokon sa ukázalo …",
        rules=[
            "Časový rámec stanov ešte pred zmenou času alebo priamo v úvode scény.",
            "Rozlíš živú scénu od dnešného komentára napríklad výrazom „dnes už viem“.",
        ],
        examples=[
            GrammarExample(
                "Včera sme zablúdili v lese. A tu zrazu počujem spoza stromov harmoniku!",
                note="Tvar „počujem“ približuje okamih prekvapenia.",
            ),
            GrammarExample(
                "Stojím tam, čakám, nikde nikoho. Nakoniec vysvitlo, že som si pomýlil deň.",
                note="Minulý čas prináša vysvetlenie po živej scéne.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "A zrazu som vidím svetlo.",
                "A zrazu vidím svetlo.",
                "Pri prechode do prítomného času vynechaj pomocné „som“ minulého času.",
            ),
        ],
        related=["sk-narrative-perspective-c1", "sk-future-in-past-c1"],
    ),
    GrammarTopic(
        "sk-reported-requests-c1",
        "Tlmočenie prosby: kto koho požiadal, aby…",
        "C1",
        "Sprostredkovanie stanovísk",
        "Pri odovzdávaní prosby zachovaj adresáta, vykonávateľa aj príjemcu.",
        "Po slovese „požiadať“ pomenuj adresáta v akuzatíve. Vo vete s „aby“ vyber "
        "osobu podľa toho, kto má úlohu vykonať. Ak žiadosť tlmočíš priamo tomu, kto "
        "ju má splniť, môžeš o ňom hovoriť v druhej osobe. Pozor aj na zmenu zámen "
        "„mi“, „nám“ a „im“.",
        structure="požiadali ma, aby som … / prosia vás, aby ste im …",
        rules=[
            "Po „aby“ používaj v prvej a druhej osobe tvary som, si, sme, ste.",
            "Pri dvoch možných príjemcoch nahraď nejasné zámeno menom.",
        ],
        examples=[
            GrammarExample(
                "Susedia ma požiadali, aby som im poslala nový rozpis služieb.",
                note="Rozpis mám poslať ja, dostanú ho susedia.",
            ),
            GrammarExample(
                "Správca vás prosí, aby ste kľúč odovzdali domovníčke.",
                note="Správca vyslovil prosbu, kľúč má prevziať domovníčka.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Obyvatelia nás požiadali, aby im zavolali.",
                "Obyvatelia nás požiadali, aby sme im zavolali.",
                "Ak máme volať my, musí byť vo vedľajšej vete tvar „sme“.",
            ),
        ],
        related=["sk-nominalisation-roles-c1", "sk-mediation-links-c1"],
    ),
    GrammarTopic(
        "sk-thematic-contrast-c1",
        "Dve stanoviská k tej istej otázke: kým, zatiaľ čo, pokiaľ ide o",
        "C1",
        "Sprostredkovanie stanovísk",
        "Porovnaj potreby dvoch strán podľa rovnakého hľadiska.",
        "Spojky „kým“ a „zatiaľ čo“ môžu vyjadriť súčasnosť dejov aj rozdiel medzi "
        "stanoviskami. Ak je časový výklad rušivý, uveď spoločnú tému výrazom „pokiaľ "
        "ide o“ a obe stanoviská spoj pomocou „no“ alebo „ale“.",
        structure="kým jedni …, druhí … / pokiaľ ide o + akuzatív, …",
        rules=[
            "Pri porovnávaní zachovaj rovnakú tému a pri každom názore označ jeho pôvodcu.",
            "Medzi úvodnú vedľajšiu vetu a hlavnú vetu vlož čiarku.",
        ],
        examples=[
            GrammarExample(
                "Kým rodičia žiadajú na dvore viac tieňa, záhradkári potrebujú slnečné miesto.",
                note="Spojka uvádza rozdielne nároky na ten istý priestor.",
            ),
            GrammarExample(
                "Pokiaľ ide o prístup k výťahu, nájomníkom stačí kód, no kuriéri žiadajú zvonček.",
                note="Úvod ohraničuje porovnanie na jednu praktickú otázku.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Pokiaľ ide o údržbe, názory sa rozchádzajú.",
                "Pokiaľ ide o údržbu, názory sa rozchádzajú.",
                "Vo väzbe „ide o čo“ má podstatné meno tvar akuzatívu.",
            ),
        ],
        related=["sk-corrective-focus-c1", "sk-mediation-links-c1"],
    ),
    GrammarTopic(
        "sk-mediation-links-c1",
        "Čo platí a čo zostáva otvorené: zhodli sa na tom, že; či",
        "C1",
        "Zápis z rokovania",
        "Zaznamenaj dohodu a odlíš ju od nevyriešenej otázky alebo návrhu.",
        "Po spojení „zhodli sa na tom, že“ nasleduje obsah spoločného stanoviska. "
        "Veta s „aby“ po slovese „navrhnúť“ uvádza želaný postup. Nepriamou otázkou "
        "s „či“ môžeš zapísať, medzi čím sa ešte rozhoduje.",
        structure="zhodli sa na tom, že … / navrhli, aby … / zostáva otázne, či …",
        rules=[
            "Sloveso „dohodli sa“ použi až vtedy, keď obe strany riešenie prijali.",
            "Ak je celá veta oznamovacia, za nepriamou otázkou napíš bodku.",
        ],
        examples=[
            GrammarExample(
                "Zhodli sme sa na tom, že brána sa bude na noc zamykať.",
                note="Spoločné rozhodnutie sa týka režimu brány.",
            ),
            GrammarExample(
                "Výbor navrhol, aby sme kúpili čipy. Zatiaľ sa nevie, či na ne máme peniaze.",
                note="Záznam odlišuje návrh od otvorenej otázky financovania.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Obe strany sa zhodli na to, že meranie zopakujú.",
                "Obe strany sa zhodli na tom, že meranie zopakujú.",
                "Sloveso „zhodnúť sa“ sa tu viaže s lokálom: na kom, na čom.",
            ),
        ],
        related=["sk-reported-requests-c1", "sk-thematic-contrast-c1"],
    ),
]
