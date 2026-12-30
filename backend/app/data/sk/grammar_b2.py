"""Slovak B2 grammar: hypothetical outcomes, voice and connected arguments."""

from app.data._types import GrammarExample, GrammarMistake, GrammarTopic

B2_GRAMMAR_TOPICS: list[GrammarTopic] = [
    GrammarTopic(
        "sk-past-counterfactual-b2",
        "Keby som bol vedel, bol by som sa prihlásil",
        "B2",
        "Podmieňovací spôsob",
        "Predstavujeme si iný priebeh udalosti, ktorá sa už skončila.",
        "Termín uplynul a prihlášku som neposlal. Tvarom „bol by som sa prihlásil“ "
        "sa vraciam k možnosti, ktorú som vtedy nevyužil. V bežnom rozhovore často "
        "stačí aj „keby som to vtedy vedel, prihlásil by som sa“.",
        structure="keby som bol vedel, bol by som sa prihlásil",
        rules=[
            "V minulom podmieňovacom spôsobe vyjadríme rod aj v tvare slovesa byť: "
            "bola by som prišla, boli by sme prišli.",
            "Spojka keby už obsahuje by. V tej istej podmienke ďalšie by nepridávame.",
        ],
        examples=[
            GrammarExample("Keby som bola poznala podmienky, bola by som si vybrala iný kurz."),
            GrammarExample("Boli by sme to stihli, keby nám boli poslali pozvánku skôr."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Keby by som bol vedel o kurze, bol by som prišiel.",
                "Keby som bol vedel o kurze, bol by som prišiel.",
                "Po keby nasleduje priamo som, bez ďalšieho by.",
            ),
        ],
        related=["sk-mixed-conditions-b2", "sk-nebyt-condition-b2"],
    ),
    GrammarTopic(
        "sk-mixed-conditions-b2",
        "Vtedajšia voľba a dnešný následok",
        "B2",
        "Podmienkové vety",
        "Spájame neuskutočnené rozhodnutie v minulosti s predstavou o dnešku.",
        "V spojení „keby som bol vtedy nastúpil na kurz“ sa vraciame do minulosti. "
        "Pokračovanie „dnes by som už pracoval v odbore“ opisuje inú možnú prítomnosť. "
        "Samotný tvar pracoval by som ešte neznamená, že ide o minulú prácu.",
        structure="keby som bol vtedy …, dnes by som …",
        rules=[
            "Čas podmienky a čas následku určujeme osobitne, napríklad slovami vlani a teraz.",
            "Pri dnešnom hypotetickom následku použijeme napríklad mal by som alebo vedela by som.",
        ],
        examples=[
            GrammarExample("Keby som bola vlani dokončila kurz, teraz by som mala osvedčenie."),
            GrammarExample("Dnes by sme učili aj dospelých, keby sme si boli doplnili vzdelanie."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Keby som bol vtedy uspel, dnes by pracujem v dielni.",
                "Keby som bol vtedy uspel, dnes by som pracoval v dielni.",
                "Aj pri predstave o prítomnosti potrebujeme po by som tvar pracoval.",
            ),
        ],
        related=["sk-past-counterfactual-b2", "sk-nebyt-condition-b2"],
    ),
    GrammarTopic(
        "sk-nebyt-condition-b2",
        "Nebyť tvojej pomoci",
        "B2",
        "Podmienkové vety",
        "Stručne vyjadríme, ako by sa situácia vyvíjala bez dôležitej okolnosti.",
        "„Nebyť štipendia“ znamená v tomto spojení „keby nebolo štipendia“. "
        "Štipendium som dostal a vysvetľujem, čo by sa bolo stalo bez neho. "
        "Takto môžem vyzdvihnúť aj zásluhu človeka, ktorý mi pomohol.",
        structure="nebyť + genitív, … by …",
        rules=[
            "Po nebyť v tejto podmienke stojí genitív: nebyť lektorky, nebyť rodičov.",
            "Následok uvedieme v podmieňovacom spôsobe. Podmienka môže stáť aj na konci.",
        ],
        examples=[
            GrammarExample("Nebyť podpory rodiny, štúdium by som bol prerušil."),
            GrammarExample("Dodnes by som o kurze nevedela, nebyť tvojho telefonátu."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Nebyť tvoja rada, prihlášku by som neposlal.",
                "Nebyť tvojej rady, prihlášku by som neposlal.",
                "Pýtame sa: nebyť koho, čoho? Obe slová majú tvar genitívu.",
            ),
        ],
        related=["sk-past-counterfactual-b2", "sk-mixed-conditions-b2"],
    ),
    GrammarTopic(
        "sk-aspect-result-b2",
        "Nacvičovali sme scénu. Nacvičili sme ju?",
        "B2",
        "Slovesný vid",
        "Rozlišujeme medzi časom stráveným pri činnosti a dosiahnutím výsledku.",
        "Veta „dve hodiny sme nacvičovali záver“ necháva výsledok otvorený. "
        "Keď povieme „záver sme nacvičili za dve hodiny“, oznamujeme aj to, "
        "že sa nám podarilo prácu dokončiť.",
        structure="ako dlho? dve hodiny sme skúšali · za aký čas? za dve hodiny sme to zvládli",
        rules=[
            "Nedokonavým slovesom opíšeme priebeh bez toho, aby sme rozhodli o výsledku.",
            "Pri dokonavom slovese môže údaj so za označiť čas potrebný na dosiahnutie cieľa.",
        ],
        examples=[
            GrammarExample("Celé ráno sme upravovali dialóg, ale stále je pridlhý."),
            GrammarExample("Posledný dialóg sme upravili za desať minút."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Zajtra budeme nacvičiť záver.",
                "Zajtra nacvičíme záver.",
                "Budúci výsledok vyjadríme tvarom nacvičíme. Pre priebeh sa hodí budeme nacvičovať.",
            ),
        ],
        related=["sk-phase-verbs-b2", "sk-imperative-aspect-b2"],
    ),
    GrammarTopic(
        "sk-phase-verbs-b2",
        "Začať, prestať a neprestať",
        "B2",
        "Slovesný vid",
        "Zachytíme začiatok, prerušenie alebo pokračovanie činnosti.",
        "Po slovesách začať a prestať sa sústreďujeme na fázu deja. "
        "Ak herečka prestala čítať list, mohla byť ešte len v polovici. "
        "Ak ho dočítala, dostala sa až na koniec.",
        structure="začať / prestať + nedokonavý neurčitok",
        rules=[
            "Po začať a prestať volíme pri opise fázy nedokonavé sloveso: začať spievať.",
            "Zápor pri prestať vyjadrí pokračovanie: neprestali skúšať znamená skúšali ďalej.",
        ],
        examples=[
            GrammarExample("Keď zhasli svetlá, diváci sa prestali rozprávať."),
            GrammarExample("Herci neprestali hrať, ani keď sa roztrhla opona."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Začali sme prečítať druhé dejstvo.",
                "Začali sme čítať druhé dejstvo.",
                "Po začali sme potrebujeme sloveso, ktoré označuje prebiehajúcu činnosť.",
            ),
        ],
        related=["sk-aspect-result-b2", "sk-imperative-aspect-b2"],
    ),
    GrammarTopic(
        "sk-imperative-aspect-b2",
        "Zhasni svetlo a po skúškach ho vždy zhasínaj",
        "B2",
        "Rozkazovací spôsob",
        "Vidom spresníme, či ide o jednotlivú úlohu, pravidelný postup alebo varovanie.",
        "Pokyn „zavri dvere“ smeruje ku konkrétnemu výsledku. Pokyn „po skúške "
        "zatváraj dvere“ zavedie pravidlo. Pri voľbe vidu záleží aj na zámere: "
        "„nezabudni“ je bežné upozornenie na jednu možnú chybu.",
        structure="urob to teraz · rob to vždy · nezabudni na to",
        rules=[
            "Pri opakovanom pokyne býva nedokonavý tvar spolu so slovami vždy alebo zakaždým.",
            "Pri zákaze činnosti je bežný nedokonavý tvar aj pre jednu situáciu: teraz nehovor.",
        ],
        examples=[
            GrammarExample("Dnes zapni hudbu až po mojom znamení."),
            GrammarExample("Na každej skúške púšťaj hudbu o čosi tichšie."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Jana, dnes zhasnúť svetlo a zajtra ho už nezhasínaj.",
                "Jana, dnes zhasni svetlo a zajtra ho už nezhasínaj.",
                "Pri osobnej prosbe adresovanej Jane je prirodzenejší rozkazovací tvar zhasni. "
                "Neurčitok zhasnúť znie ako strohý povel.",
            ),
        ],
        related=["sk-aspect-result-b2", "sk-phase-verbs-b2"],
    ),
    GrammarTopic(
        "sk-passive-participle-b2",
        "Prístroj bol opravený, súčiastky boli vymenené",
        "B2",
        "Trpný rod",
        "V správe o oprave dáme do popredia predmet zásahu.",
        "Zo slovesa opraviť utvoríme trpné príčastie opravený. V spojení „displej bol "
        "opravený včera“ uvádzame čas zásahu. Vetou „displej je už opravený“ "
        "môžeme opísať aj jeho terajší stav.",
        structure="byť + trpné príčastie na -ný, -ený alebo -tý",
        rules=[
            "Príčastie prispôsobíme podmetu: kryt bol otvorený, batéria bola vybratá.",
            "Čas vyjadríme tvarom slovesa byť: žiadosť bola prijatá, žiadosť bude prijatá.",
        ],
        examples=[
            GrammarExample("Zariadenie bolo odoslané do servisu ešte v pondelok."),
            GrammarExample("Chybné káble budú vymenené bezplatne."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Nabíjačka bola skontrolovaný.",
                "Nabíjačka bola skontrolovaná.",
                "Nabíjačka je ženského rodu, preto má príčastie koncovku -á.",
            ),
        ],
        related=["sk-passive-agent-b2", "sk-reflexive-passive-b2"],
    ),
    GrammarTopic(
        "sk-passive-agent-b2",
        "Kto posúdil reklamáciu?",
        "B2",
        "Trpný rod",
        "Pri zmene slovesného rodu zachováme informáciu o tom, kto úkon vykonal.",
        "„Posudok vypracoval znalec“ a „posudok bol vypracovaný znalcom“ "
        "opisujú tú istú udalosť. Druhú podobu nájdeme najmä v úradných textoch. "
        "V rozhovore sa pri otázke na zodpovednú osobu často hodí činný rod.",
        structure="znalec posúdil poruchu → porucha bola posúdená znalcom",
        rules=[
            "Pôvodcu deja môžeme pri trpnom príčastí vyjadriť inštrumentálom bez predložky.",
            "Ak pôvodcu vynecháme, z vety sa už nedozvieme, kto zásah vykonal.",
        ],
        examples=[
            GrammarExample("Oprava bola schválená vedúcou servisu."),
            GrammarExample("Protokol podpísaný technikom som odovzdala predajcovi."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Prístroj bol preverený s technikom.",
                "Prístroj bol preverený technikom.",
                "Ak prístroj preveril sám technik, použijeme technikom. S technikom vyjadruje spoluúčasť.",
            ),
        ],
        related=["sk-passive-participle-b2", "sk-participial-modifiers-b2"],
    ),
    GrammarTopic(
        "sk-reflexive-passive-b2",
        "Ako sa vybavujú reklamácie",
        "B2",
        "Trpný rod",
        "Zvratným trpným rodom opíšeme postup bez pomenovania pracovníkov.",
        "Namiesto „pracovníci prijímajú zásielky vzadu“ môžeme povedať „zásielky sa "
        "prijímajú vzadu“. Podmetom druhej vety sú zásielky. Z kontextu vieme, "
        "že ich prijímajú ľudia, hoci ich veta nespomína.",
        structure="žiadosť sa vybavuje · žiadosti sa vybavujú",
        rules=[
            "Sloveso sa v čísle zhoduje s podmetom aj vtedy, keď podmet stojí za ním.",
            "Pri opise opakovaného postupu používame často nedokonavé sloveso so sa.",
        ],
        examples=[
            GrammarExample("Pri prevzatí sa kontroluje výrobné číslo."),
            GrammarExample("Náhradné diely sa objednávajú priamo u výrobcu."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Tu sa prijíma pokazené telefóny.",
                "Tu sa prijímajú pokazené telefóny.",
                "Podmet telefóny je v množnom čísle, preto použijeme prijímajú.",
            ),
        ],
        related=["sk-passive-participle-b2", "sk-passive-agent-b2"],
    ),
    GrammarTopic(
        "sk-active-participle-b2",
        "Voda stekajúca zo svahu",
        "B2",
        "Príčastia",
        "Činným príčastím prítomným stručne pomenujeme, čo niekto alebo niečo robí.",
        "„Voda stekajúca zo svahu“ je voda, ktorá steká zo svahu. Takéto skrátené "
        "opisy sú časté na náučných tabuliach. Pri ústnom vysvetľovaní môžeme "
        "použiť aj celú vetu so zámenom ktorý.",
        structure="rastú → rastúci · hniezdia → hniezdiaci · pracujú → pracujúci",
        rules=[
            "Pri tvorení pomôže tretia osoba množného čísla prítomného času: tečú → tečúci.",
            "Príčastie skloňujeme podľa podstatného mena: pri tečúcej vode, v tečúcom potoku.",
        ],
        examples=[
            GrammarExample("Chodník vedie popri potoku ústiacom do Váhu."),
            GrammarExample("Vtáky hniezdiace v tŕstí potrebujú pokoj."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Pozorujeme rastliny rastúci na brehu.",
                "Pozorujeme rastliny rastúce na brehu.",
                "Pri slove rastliny v akuzatíve množného čísla má príčastie tvar rastúce.",
            ),
        ],
        related=["sk-participial-modifiers-b2", "sk-verbal-nouns-b2"],
    ),
    GrammarTopic(
        "sk-participial-modifiers-b2",
        "Čo ohrozuje a čo je ohrozené?",
        "B2",
        "Príčastia",
        "Rozlíšime pôvodcu deja od toho, koho alebo čo dej zasahuje.",
        "V spojení „rastliny ohrozujúce lúku“ predstavujú nebezpečenstvo rastliny. "
        "V spojení „lúka ohrozená rastlinami“ je na prvom mieste miesto zásahu. "
        "Pri rozvinutí príčastia na vetu si ujasníme, kto čo robí.",
        structure="porast tieniaci jazierko → jazierko tienené porastom",
        rules=[
            "Pri činnom príčastí zostávajú väzby slovesa: ohrozovať čo? ohrozujúci lúku.",
            "Pri trpnom príčastí môžeme uviesť príčinu v inštrumentáli: ohrozená suchom.",
        ],
        examples=[
            GrammarExample("Odstránime konáre blokujúce prítok vody."),
            GrammarExample("Prítok blokovaný konármi treba uvoľniť ešte pred dažďom."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Mokraď ohrozujúca suchom potrebuje viac vody.",
                "Mokraď ohrozená suchom potrebuje viac vody.",
                "Sucho ohrozuje mokraď, preto pri slove mokraď použijeme trpné príčastie.",
            ),
        ],
        related=["sk-active-participle-b2", "sk-passive-agent-b2"],
    ),
    GrammarTopic(
        "sk-verbal-nouns-b2",
        "Čistenie koryta a vyčistenie koryta",
        "B2",
        "Slovesné podstatné mená",
        "Zo stručného názvu práce vyčítame, či ide o činnosť alebo o jej zavŕšenie.",
        "„Počas čistenia koryta“ nás prenesie doprostred práce. „Po vyčistení koryta“ "
        "označuje čas, keď je práca hotová. Pri vysvetľovaní plánu môžeme doplniť, "
        "kto úlohu vykoná: „keď dobrovoľníci vyčistia koryto“.",
        structure="čistiť koryto → čistenie koryta · vyčistiť koryto → vyčistenie koryta",
        rules=[
            "Priamy predmet v akuzatíve sa pri slovesnom podstatnom mene často mení na genitív.",
            "Predložková väzba sa zvyčajne zachová: starať sa o breh → staranie sa o breh.",
        ],
        examples=[
            GrammarExample("Počas merania hladiny zapisujte aj čas."),
            GrammarExample("Po odstránení nánosov sa voda vrátila do starého ramena."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Na jar sa začne obnova a rozširovanie mokraď.",
                "Na jar sa začne obnova a rozširovanie mokrade.",
                "Pýtame sa: obnova a rozširovanie čoho? Potrebujeme genitív mokrade.",
            ),
        ],
        related=["sk-aspect-result-b2", "sk-active-participle-b2"],
    ),
    GrammarTopic(
        "sk-causal-argument-b2",
        "Keďže poznáme príčinu, môžeme navrhnúť riešenie",
        "B2",
        "Argumentácia",
        "Vysvetlíme, z akého zistenia vychádza náš návrh.",
        "Spojkou keďže uvedieme dôvod, ktorý v diskusii berieme ako východisko. "
        "Ak začneme návrhom, môžeme ho dodatočne zdôvodniť spojkou pretože. "
        "Pri zmene poradia viet si treba ustrážiť, čo vysvetľuje čo.",
        structure="keďže poznáme dôvod, navrhujeme zmenu · navrhujeme zmenu, pretože …",
        rules=[
            "Vedľajšiu vetu s keďže alebo pretože oddelíme od hlavnej vety čiarkou.",
            "Po predložke pre môžeme dôvod vyjadriť aj podstatným menom v akuzatíve.",
        ],
        examples=[
            GrammarExample(
                "Keďže polovica prílohy zostáva na tanieroch, ponúknime aj menšiu porciu."
            ),
            GrammarExample(
                "Výdaj sme predĺžili, pretože posledná skupina chodí na obed až o druhej."
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Pre nízkej účasti sme uvarili menej polievky.",
                "Pre nízku účasť sme uvarili menej polievky.",
                "Dôvod po pre vyjadríme akuzatívom: pre čo? Pre nízku účasť.",
            ),
        ],
        related=["sk-purpose-result-b2", "sk-corrective-contrast-b2"],
    ),
    GrammarTopic(
        "sk-purpose-result-b2",
        "Aby sme ušetrili alebo takže sme ušetrili?",
        "B2",
        "Argumentácia",
        "Odlíšime zámer opatrenia od jeho pozorovaného následku.",
        "„Zmenili sme jedálny lístok, aby sme ušetrili“ hovorí o cieli. "
        "Až veta „zmenili sme jedálny lístok, takže sme ušetrili“ tvrdí, "
        "že sa úsporu aj podarilo dosiahnuť.",
        structure="zámer: aby sme ušetrili · výsledok: takže sme ušetrili",
        rules=[
            "Po aby vyjadríme osobu: aby som mal, aby si mala, aby sme mali.",
            "Spojku takže pri uvádzaní následku píšeme spolu a pred ňou píšeme čiarku.",
        ],
        examples=[
            GrammarExample(
                "Zaviedli sme objednávky vopred, aby kuchári vedeli, koľko majú navariť."
            ),
            GrammarExample("Prišlo menej ľudí, takže nám zostali tri plechy koláča."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Porcie sme zmenšili, aby by sme menej vyhadzovali.",
                "Porcie sme zmenšili, aby sme menej vyhadzovali.",
                "Po spojke aby nepridávame samostatné by.",
            ),
        ],
        related=["sk-causal-argument-b2", "sk-clause-reference-b2"],
    ),
    GrammarTopic(
        "sk-corrective-contrast-b2",
        "Nie viac jedla, ale väčší výber",
        "B2",
        "Argumentácia",
        "Opravíme časť výroku alebo doplníme ďalšiu požiadavku.",
        "V spojení „nie polievku, ale prílohu“ prvú možnosť odmietame. "
        "Ak povieme „nielen polievku, ale aj prílohu“, počítame s oboma. "
        "Poloha záporu pomáha poslucháčovi určiť, čo presne opravujeme.",
        structure="nie X, ale Y · nielen X, ale aj Y",
        rules=[
            "Výraz nie umiestnime tesne pred tú časť, ktorú nahrádzame inou.",
            "Pri pridávaní ďalšieho bodu píšeme nielen spolu. Pred ale píšeme čiarku.",
        ],
        examples=[
            GrammarExample("Navrhujem zmeniť nie cenu, ale veľkosť porcie."),
            GrammarExample("Zvážili sme nielen zvyšky z tanierov, ale aj nevydané jedlo."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Hovoríme nielen o cene, ale aj o kvalitu.",
                "Hovoríme nielen o cene, ale aj o kvalite.",
                "Obe časti závisia od slovesa hovoriť o niečom, preto v oboch použijeme lokál.",
            ),
        ],
        related=["sk-causal-argument-b2", "sk-sice-ale-b2"],
    ),
    GrammarTopic(
        "sk-factual-concession-b2",
        "Hoci formulár skrátili, stále je zložitý",
        "B2",
        "Prípustka",
        "Uvedieme známu okolnosť, napriek ktorej sa očakávanie nesplnilo.",
        "Ak poviem „hoci som vyplnil všetky polia, žiadosť neodišla“, obe udalosti "
        "prezentujem ako skutočné. Prvá by za bežných okolností mala viesť "
        "k úspechu, druhá ukazuje opak.",
        structure="hoci + veta, … · napriek + datív",
        rules=[
            "Po spojke hoci môže nasledovať celá veta s určitým slovesom.",
            "Po predložke napriek použijeme datív: napriek pomoci, napriek zmenám.",
        ],
        examples=[
            GrammarExample("Hoci sa mi podarilo prihlásiť, objednať sa už nedalo."),
            GrammarExample("Napriek novému návodu si ľudia stále pýtajú pomoc."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Napriek nového systému sa čaká rovnako dlho.",
                "Napriek novému systému sa čaká rovnako dlho.",
                "Po napriek sa pýtame komu, čomu, preto použijeme novému systému.",
            ),
        ],
        related=["sk-hypothetical-concession-b2", "sk-sice-ale-b2"],
    ),
    GrammarTopic(
        "sk-hypothetical-concession-b2",
        "Aj keby služba fungovala bezchybne",
        "B2",
        "Prípustka",
        "Ukážeme, že ani možná zmena by náš záver neovplyvnila.",
        "Veta „aj keby sa aplikácia zrýchlila, potrebovali by sme priehradku“ "
        "nepotvrdzuje, že sa aplikácia zrýchlila. Na chvíľu túto možnosť pripustíme "
        "a vysvetlíme, prečo by dôvod na osobnú pomoc zostal.",
        structure="aj keby …, stále by …",
        rules=[
            "Aj pred keby zdôrazňuje, že daná okolnosť na výsledku nič nemení.",
            "V hlavnej vete môžeme vyjadriť aj pevné rozhodnutie: aj keby pršalo, prídem.",
        ],
        examples=[
            GrammarExample("Aj keby som mal nový mobil, radšej by som prišiel osobne."),
            GrammarExample("Papierové tlačivá ponecháme, aj keby ich žiadalo iba pár ľudí."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Aj keby sme by pridali návod, niektorí ľudia by potrebovali pomoc.",
                "Aj keby sme pridali návod, niektorí ľudia by potrebovali pomoc.",
                "V časti s keby už samostatné by nemá miesto.",
            ),
        ],
        related=["sk-factual-concession-b2", "sk-mixed-conditions-b2"],
    ),
    GrammarTopic(
        "sk-sice-ale-b2",
        "Služba je síce rýchla, ale nie pre každého",
        "B2",
        "Prípustka",
        "Uznáme jednu stránku veci a upriamime pozornosť na výhradu.",
        "Spojením síce – ale dávame najavo, že prvý argument berieme vážne. "
        "V druhej časti ho obmedzíme alebo ukážeme, čo pri rozhodovaní zaváži viac. "
        "Namiesto ale môžeme použiť aj no.",
        structure="… síce …, ale … · … síce …, no …",
        rules=[
            "Síce zvyčajne stojí v prvej časti pred tým, čo pripúšťame.",
            "Pred ale alebo no píšeme čiarku aj pri spojení dvoch vlastností.",
        ],
        examples=[
            GrammarExample("Registrácia je síce bezplatná, ale vyžaduje telefónne číslo."),
            GrammarExample("Termín som si síce vybral, no potvrdenie mi neprišlo."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Návod je síce stručný ale neúplný.",
                "Návod je síce stručný, ale neúplný.",
                "Čiarkou oddelíme aj dve vlastnosti spojené pomocou síce – ale.",
            ),
        ],
        related=["sk-factual-concession-b2", "sk-corrective-contrast-b2"],
    ),
    GrammarTopic(
        "sk-clause-reference-b2",
        "Galéria otvorila aj v nedeľu, čo mnohých potešilo",
        "B2",
        "Nadväzovanie viet",
        "Zámenom odkážeme na celý predchádzajúci dej a pridáme komentár.",
        "V spojení „pribudli prehliadky, čo nás potešilo“ nás teší samotná zmena. "
        "V spojení „pribudli prehliadky, ktoré nás potešili“ hodnotíme prehliadky. "
        "Pri odkaze na celý dej sa tvar zámena riadi jeho úlohou v ďalšej vete.",
        structure="…, čo nás prekvapilo · …, s čím sme nerátali · …, vďaka čomu …",
        rules=[
            "Ak je čo odkazujúce na celý dej podmetom, v minulom čase použijeme stredný rod.",
            "Pri väzbe rátať s niečím vyberieme s čím, pri predložke vďaka tvar čomu.",
        ],
        examples=[
            GrammarExample("Predali sa aj posledné lístky, s čím sme vôbec nerátali."),
            GrammarExample(
                "Galéria predĺžila otváracie hodiny, vďaka čomu stíham výstavu aj po práci."
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Prišlo viac rodín, čo nás potešili.",
                "Prišlo viac rodín, čo nás potešilo.",
                "Keď hodnotíme celý fakt, že prišlo viac rodín, sloveso má tvar potešilo.",
            ),
        ],
        related=["sk-purpose-result-b2", "sk-parallel-contrast-b2"],
    ),
    GrammarTopic(
        "sk-parallel-contrast-b2",
        "Kým cez týždeň návštevnosť klesá, cez víkend rastie",
        "B2",
        "Nadväzovanie viet",
        "Spojkami kým a zatiaľ čo postavíme vedľa seba dva rozdielne údaje.",
        "V porovnaní „kým vlani prišlo sto ľudí, tento rok ich bolo dvesto“ nejde "
        "o súbežné deje. Spojka kým tu uvádza prvú stranu porovnania. Rovnakú úlohu "
        "môže mať aj spojenie zatiaľ čo.",
        structure="kým v prvej skupine …, v druhej … · …, zatiaľ čo …",
        rules=[
            "Pri porovnaní ujasníme, čo meriame a medzi ktorými skupinami je rozdiel.",
            "V spojkovom výraze zatiaľ čo píšeme dve slová a čiarku kladieme pred celý výraz.",
        ],
        examples=[
            GrammarExample(
                "Kým v januári prevládali školské výpravy, vo februári prišli najmä rodiny."
            ),
            GrammarExample("Predaj lístkov stúpol, zatiaľ čo počet bezplatných vstupov klesol."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Ráno je tu prázdno, zatiaľčo večer býva plno.",
                "Ráno je tu prázdno, zatiaľ čo večer býva plno.",
                "Spojkový výraz zatiaľ čo sa píše oddelene.",
            ),
        ],
        related=["sk-clause-reference-b2", "sk-sice-ale-b2"],
    ),
    GrammarTopic(
        "sk-modal-inference-b2",
        "Muselo sa niečo zmeniť",
        "B2",
        "Vyvodzovanie záverov",
        "Odlíšime možnosť, silný predpoklad a záver, ktorý z údajov nevyplýva.",
        "Pred zatvorenou galériou stojí rad. „Museli zmeniť otváracie hodiny“ môže "
        "byť náš odhad podľa toho, čo vidíme. „Mohli zmeniť otváracie hodiny“ "
        "ponecháva viac priestoru aj iným vysvetleniam. O význame rozhoduje situácia.",
        structure="mohlo sa stať · muselo sa stať · nemusí to znamenať, že …",
        rules=[
            "Musieť môže okrem povinnosti vyjadriť aj silné presvedčenie založené na indíciách.",
            "Výraz nemusí to znamenať spochybňuje nevyhnutnosť záveru, ale nevylučuje ho.",
        ],
        examples=[
            GrammarExample("Všetky miesta sú obsadené. O besedu musel byť veľký záujem."),
            GrammarExample("Menej predaných lístkov nemusí znamenať, že prišlo menej ľudí."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Na výsledok mohli vplývali aj prázdniny.",
                "Na výsledok mohli vplývať aj prázdniny.",
                "Po tvare mohli nasleduje neurčitok. Minulý čas už vyjadruje sloveso môcť.",
            ),
        ],
        related=["sk-clause-reference-b2", "sk-causal-argument-b2"],
    ),
]
