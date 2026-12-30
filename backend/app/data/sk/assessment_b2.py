"""Slovak B2 placement questions on form, usage and interpretation."""

from app.data._types import AssessmentQuestion

B2_QUESTIONS: list[AssessmentQuestion] = [
    AssessmentQuestion(
        "sk-g-b2-001",
        "grammar",
        "B2",
        "Vlani som odmietla miesto na kurze. Teraz mi pri hľadaní práce chýba osvedčenie. "
        "Ako vyjadrím, čo by dnes bolo inak, keby som sa vtedy rozhodla opačne?",
        [
            "Ak tento rok prijmem miesto, o rok už budem mať osvedčenie.",
            "Keby som bola vtedy nastúpila, dnes by som už mala osvedčenie.",
            "Keby som už vtedy mala osvedčenie, na kurz by som nebola nastúpila.",
            "Ak by som sa prihlásila dnes, osvedčenie by som získala na jeseň.",
        ],
        "Keby som bola vtedy nastúpila, dnes by som už mala osvedčenie.",
        "sk-mixed-conditions-b2",
    ),
    AssessmentQuestion(
        "sk-g-b2-002",
        "grammar",
        "B2",
        "„Keby nám majster nebol pomohol, výcvik by sme neboli dokončili.“ "
        "Ktorá kratšia veta zachová význam aj úlohu majstra?",
        [
            "Nebyť výcviku, majster by nám nebol pomohol.",
            "Nebyť našej pomoci, majster by výcvik nebol dokončil.",
            "Nebyť majstrovej pomoci, výcvik by sme boli dokončili.",
            "Nebyť majstrovej pomoci, výcvik by sme neboli dokončili.",
        ],
        "Nebyť majstrovej pomoci, výcvik by sme neboli dokončili.",
        "sk-nebyt-condition-b2",
    ),
    AssessmentQuestion(
        "sk-g-b2-003",
        "grammar",
        "B2",
        "Zo záznamu o skúške viete, že herci venovali hodinu úprave dialógu. Nie je však "
        "jasné, či ju dokončili. Ktorou vetou uvedú len trvanie práce?",
        [
            "Dialóg sme hodinu upravovali.",
            "Dialóg sme za hodinu upravili.",
            "Dialóg sme po hodine začali upravovať.",
            "Dialóg sme ani za hodinu neupravili.",
        ],
        "Dialóg sme hodinu upravovali.",
        "sk-aspect-result-b2",
    ),
    AssessmentQuestion(
        "sk-g-b2-004",
        "grammar",
        "B2",
        "„Technik preveril prístroj a vedúca schválila výmenu.“ Ktoré znenie protokolu "
        "zachová rozdelenie úloh aj to, čo už bolo urobené?",
        [
            "Prístroj bol preverený vedúcou a výmena bola schválená technikom.",
            "Prístroj bol preverený technikom a vedúca ešte len posúdi výmenu.",
            "Prístroj bol preverený technikom a výmena bola schválená vedúcou.",
            "Prístroj bol vymenený technikom a vedúca schválila jeho kontrolu.",
        ],
        "Prístroj bol preverený technikom a výmena bola schválená vedúcou.",
        "sk-passive-agent-b2",
    ),
    AssessmentQuestion(
        "sk-g-b2-005",
        "grammar",
        "B2",
        "„Dobrovoľníci odstránia konáre blokujúce prítok do jazierka.“ "
        "Ktorá veta presne rozvíja opis konárov?",
        [
            "Dobrovoľníci odstránia konáre, ktoré prúd priniesol do jazierka.",
            "Dobrovoľníci odstránia konáre, ktoré bránia odtoku vody z jazierka.",
            "Dobrovoľníci odstránia konáre, ktoré by raz mohli upchať prítok.",
            "Dobrovoľníci odstránia konáre, ktoré bránia vode vtekať do jazierka.",
        ],
        "Dobrovoľníci odstránia konáre, ktoré bránia vode vtekať do jazierka.",
        "sk-participial-modifiers-b2",
    ),
    AssessmentQuestion(
        "sk-g-b2-006",
        "grammar",
        "B2",
        "V zápisnici stojí: „Porcie sme zmenšili, aby sme obmedzili plytvanie.“ "
        "Čo by sa zmenilo, keby druhá časť znela „takže sme obmedzili plytvanie“?",
        [
            "Obmedzenie plytvania by bolo podmienkou zmenšenia porcií.",
            "Obmedzenie plytvania by sa uvádzalo ako dosiahnutý výsledok.",
            "Obmedzenie plytvania by sa presunulo na neskoršie obdobie.",
            "Obmedzenie plytvania by bolo dôvodom na zmenšenie porcií.",
        ],
        "Obmedzenie plytvania by sa uvádzalo ako dosiahnutý výsledok.",
        "sk-purpose-result-b2",
    ),
    AssessmentQuestion(
        "sk-g-b2-007",
        "grammar",
        "B2",
        "Zatiaľ sa nevie, či mesto zavedie objednávanie cez mobil. Osobné návštevy budú "
        "možné v každom prípade. Ktoré vyhlásenie to vystihuje?",
        [
            "Hoci sme zaviedli objednávanie cez mobil, môžete prísť aj osobne.",
            "Len ak zavedieme objednávanie cez mobil, budete môcť prísť aj osobne.",
            "Aj keby sme zaviedli objednávanie cez mobil, môžete prísť aj osobne.",
            "Kým nezavedieme objednávanie cez mobil, môžete prísť aj osobne.",
        ],
        "Aj keby sme zaviedli objednávanie cez mobil, môžete prísť aj osobne.",
        "sk-hypothetical-concession-b2",
    ),
    AssessmentQuestion(
        "sk-g-b2-008",
        "grammar",
        "B2",
        "„Galéria pridala dve prehliadky, s čím sme nerátali.“ Čo presne nás podľa vety "
        "prekvapilo?",
        [
            "To, že sa ponuka rozšírila o dve prehliadky.",
            "To, ako nečakane obe prehliadky prebiehali.",
            "To, že nás na obe prehliadky zaradili do zoznamu.",
            "To, koľko ľudí sa na nové prehliadky prihlásilo.",
        ],
        "To, že sa ponuka rozšírila o dve prehliadky.",
        "sk-clause-reference-b2",
    ),
    AssessmentQuestion(
        "sk-v-b2-001",
        "vocabulary",
        "B2",
        "Po pohovore vám napísali: „Zaradili sme vás do poradovníka náhradníkov.“ "
        "Čo môžete povedať kolegyni o svojom mieste na kurze?",
        [
            "Mám ho isté, len ešte neviem, do ktorej skupiny pôjdem.",
            "Dostanem ho po úspešnom absolvovaní druhého pohovoru.",
            "Mám ho rezervované na najbližší ďalší ročník kurzu.",
            "Môžem ho získať, ak sa uvoľní a príde na mňa rad.",
        ],
        "Môžem ho získať, ak sa uvoľní a príde na mňa rad.",
    ),
    AssessmentQuestion(
        "sk-v-b2-002",
        "vocabulary",
        "B2",
        "„V sobotu musím zaskočiť za kolegu v druhom dejstve.“ Čo čaká herca v sobotu?",
        [
            "Zahrá postavu, ktorú zvyčajne hrá jeho kolega.",
            "Nacvičí s kolegom výstup na budúcu premiéru.",
            "Odovzdá svoju postavu kolegovi z iného súboru.",
            "Bude kolegovi spoza opony pripomínať jeho text.",
        ],
        "Zahrá postavu, ktorú zvyčajne hrá jeho kolega.",
    ),
    AssessmentQuestion(
        "sk-v-b2-003",
        "vocabulary",
        "B2",
        "Predajca tvrdí, že značky na tlačidlách zmizli postupne pri každodennom používaní. "
        "Na akú príčinu sa odvoláva?",
        [
            "Na skrytú chybu výrobku.",
            "Na nesprávne skladovanie.",
            "Na bežné opotrebovanie.",
            "Na poškodenie pri preprave.",
        ],
        "Na bežné opotrebovanie.",
    ),
    AssessmentQuestion(
        "sk-v-b2-004",
        "vocabulary",
        "B2",
        "Po búrke stojí pred cestou voda. Vedúci brigády žiada: „Najprv spriechodnime "
        "priepust.“ Čo treba urobiť?",
        [
            "Odstrániť popadané stromy z povrchu cesty.",
            "Vybrať konáre z otvoru, ktorým voda tečie pod cestou.",
            "Vykopať novú priekopu popri okraji cesty.",
            "Spevniť breh potoka v mieste, kde sa približuje k ceste.",
        ],
        "Vybrať konáre z otvoru, ktorým voda tečie pod cestou.",
    ),
    AssessmentQuestion(
        "sk-v-b2-005",
        "vocabulary",
        "B2",
        "Vedúca jedálne chce po obede odvážiť iba nevydané jedlo. Čo patrí na váhu?",
        [
            "Uvarená ryža, ktorá zostala v hrnci za pultom.",
            "Ryža, ktorú deti nechali na vrátených tanieroch.",
            "Surová ryža odložená na prípravu večere.",
            "Ryža, ktorú si posledný stravník odniesol v nádobe.",
        ],
        "Uvarená ryža, ktorá zostala v hrnci za pultom.",
    ),
    AssessmentQuestion(
        "sk-v-b2-006",
        "vocabulary",
        "B2",
        "V nedeľu od druhej do štvrtej nebude možné podávať žiadosti cez portál. "
        "Správca už minulý týždeň oznámil, že v tom čase bude meniť zariadenia. "
        "Ktorý nadpis je najpresnejší?",
        [
            "Predĺženie stránkových hodín",
            "Porucha pri overovaní totožnosti",
            "Plánovaná odstávka služieb",
            "Zmena lehoty na podanie žiadosti",
        ],
        "Plánovaná odstávka služieb",
    ),
    AssessmentQuestion(
        "sk-v-b2-007",
        "vocabulary",
        "B2",
        "Galéria v júli hlási medziročný nárast návštevnosti. S ktorým obdobím porovnala "
        "tohtoročný júl?",
        [
            "S júnom tohto roka.",
            "S júlom minulého roka.",
            "S celým minulým rokom.",
            "S prvým polrokom tohto roka.",
        ],
        "S júlom minulého roka.",
    ),
    AssessmentQuestion(
        "sk-v-b2-008",
        "vocabulary",
        "B2",
        "Kolegyňa chce zvýšiť návratnosť dotazníkov. Podľa ktorého údaja zistí, "
        "či sa jej to podarilo pri ďalšej výstave?",
        [
            "Koľko návštevníkov si pri pokladnici prevzalo formulár.",
            "Aký podiel odpovedí obsahoval pochvalu pre galériu.",
            "Koľko otázok ľudia v jednom formulári priemerne vyplnili.",
            "Aký podiel rozdaných formulárov ľudia vyplnili a odovzdali.",
        ],
        "Aký podiel rozdaných formulárov ľudia vyplnili a odovzdali.",
    ),
    AssessmentQuestion(
        "sk-r-b2-001",
        "reading",
        "B2",
        "Škola píše: „Kto má aspoň dva roky praxe, môže požiadať o odpustenie výcviku. "
        "Kým o žiadosti nerozhodneme, platí pre všetkých pôvodný rozvrh.“ "
        "Jana pracovala v odbore päť rokov a včera odoslala žiadosť. Odpoveď ešte nedostala. "
        "Ako má postupovať zajtra?",
        [
            "Má vynechať výcvik, lebo preukázala viac než dva roky praxe.",
            "Má ísť len na teóriu, lebo školu už o svojej praxi informovala.",
            "Má sa dostaviť aj na výcvik, ak ho má podľa rozvrhu.",
            "Má si dohodnúť náhradu výcviku na čas po vydaní rozhodnutia.",
        ],
        "Má sa dostaviť aj na výcvik, ak ho má podľa rozvrhu.",
    ),
    AssessmentQuestion(
        "sk-r-b2-002",
        "reading",
        "B2",
        "Režisér poslal súboru správu: „Včera sme prešli celú hru bez prestávky. "
        "Keby nás pri poslednej scéne bolo počuť aj vzadu, dnes by sme sa venovali už len "
        "svetlám. Herci z posledného výstupu, príďte preto o pol hodiny skôr.“ "
        "Čo chce režisér pravdepodobne riešiť pred svetelnou skúškou?",
        [
            "Skrátiť poslednú scénu, aby sa dalo hrať bez prestávky.",
            "Zlepšiť zrozumiteľnosť záveru pre divákov v zadných radoch.",
            "Presunúť posledný výstup do osvetlenej časti javiska.",
            "Prejsť s celým súborom hru od začiatku až po posledný výstup.",
        ],
        "Zlepšiť zrozumiteľnosť záveru pre divákov v zadných radoch.",
    ),
    AssessmentQuestion(
        "sk-r-b2-003",
        "reading",
        "B2",
        "V správe zo servisu stojí: „Počas desaťminútovej skúšky sa zvuk neprerušil. "
        "Zákazníčka pri prevzatí spresnila, že ťažkosti nastávajú až po hodine. "
        "Slúchadlá preto zatiaľ zostali u nás.“ Ktorý záver zodpovedá správe?",
        [
            "Servis potvrdil, že poruchu odstránil počas krátkej skúšky.",
            "Zákazníčka doma po oprave zistila, že sa porucha vrátila.",
            "Servis už overil, že ani po hodine nedochádza k výpadkom.",
            "Doterajšia skúška nestačí na vylúčenie opísanej poruchy.",
        ],
        "Doterajšia skúška nestačí na vylúčenie opísanej poruchy.",
    ),
    AssessmentQuestion(
        "sk-r-b2-004",
        "reading",
        "B2",
        "Oznam pri mokradi: „Po vyčistení priepustu sa na severnú lúku vrátila voda. "
        "Kým hniezdia vtáky, merajte hladinu iba z mosta. Na južnom brehu možno "
        "pokračovať v práci podľa pôvodného plánu.“ Ako sa pokyn dotkne skupiny, "
        "ktorá mala počas hniezdenia merať vodu priamo na severnej lúke?",
        [
            "Meranie môže pokračovať, ale skupina musí zmeniť stanovište.",
            "Do skončenia hniezdenia musí skupina prerušiť všetky merania.",
            "Po vyčistení priepustu môže skupina merať priamo na lúke.",
            "Na meranie hladiny sa má skupina presunúť na južný breh.",
        ],
        "Meranie môže pokračovať, ale skupina musí zmeniť stanovište.",
    ),
    AssessmentQuestion(
        "sk-r-b2-005",
        "reading",
        "B2",
        "Jedáleň po mesiaci uviedla: „Na tanieroch zostáva o tretinu menej jedla. "
        "O rovnaké množstvo sa však zvýšila hmotnosť uvareného jedla, ktoré ani neopustilo "
        "kuchyňu. Obe skupiny zvyškov zatiaľ vyhadzujeme.“ Čo sa podľa týchto údajov zmenilo?",
        [
            "Celkové množstvo vyhodeného jedla kleslo o tretinu.",
            "Zmenil sa pôvod zvyškov, ich celková hmotnosť zostala rovnaká.",
            "Kuchyňa uvarila o tretinu viac jedla ako pred mesiacom.",
            "Stravníci zjedli menej, hoci si preberali rovnako veľké porcie.",
        ],
        "Zmenil sa pôvod zvyškov, ich celková hmotnosť zostala rovnaká.",
    ),
    AssessmentQuestion(
        "sk-r-b2-006",
        "reading",
        "B2",
        "Obyvateľ píše mestu: „Oceňujem, že si už termín vyberiem aj bez telefonovania. "
        "Keď sa však ku kalendáru snažím dostať len klávesnicou, zakaždým ho preskočím. "
        "Kolegyňa s myšou mi termín vybrala za pár sekúnd.“ Ktorá úprava najlepšie "
        "zodpovedá jeho skúsenosti?",
        [
            "Umožniť prechod na kalendár aj výber dátumu pomocou klávesov.",
            "Zobraziť pri kalendári telefónne číslo na pracovníka úradu.",
            "Pridať do kalendára viac voľných termínov v popoludňajších hodinách.",
            "Zväčšiť plochu, na ktorú treba pri výbere dátumu kliknúť myšou.",
        ],
        "Umožniť prechod na kalendár aj výber dátumu pomocou klávesov.",
    ),
    AssessmentQuestion(
        "sk-r-b2-007",
        "reading",
        "B2",
        "„Vlani sme sa na otváracie hodiny pýtali pri odchode z galérie. Tento rok sme "
        "dotazník poslali iba držiteľom permanentiek. Za večerné prehliadky sa vyslovil "
        "väčší podiel opýtaných než vlani.“ Prečo je pri porovnaní potrebná opatrnosť?",
        [
            "Tento rok sa zisťovali počty vstupov namiesto názorov na program.",
            "Vlani mohli odpovedať iba ľudia, ktorí prišli na večernú prehliadku.",
            "Tohtoročný podiel odpovedí sa počítal zo všetkých vydaných permanentiek.",
            "Rozdiel môže súvisieť s tým, koho galéria v jednotlivých rokoch oslovila.",
        ],
        "Rozdiel môže súvisieť s tým, koho galéria v jednotlivých rokoch oslovila.",
    ),
    AssessmentQuestion(
        "sk-r-b2-008",
        "reading",
        "B2",
        "Organizátorka festivalu hovorí: „Pred začiatkom už v pokladnici nemali lístky, "
        "hoci polovica hľadiska zostala prázdna. Rezervácie platili až do konca predstavenia. "
        "Nabudúce by som desať minút pred začiatkom dala šancu aj tým, čo čakajú vonku.“ "
        "Čo navrhuje zmeniť?",
        [
            "Posunúť začiatok predstavenia, aby ľudia s rezerváciou stihli prísť.",
            "Vyhradiť polovicu hľadiska ľuďom bez rezervácie už pri spustení predaja.",
            "Uvoľniť v určenom čase neprevzaté miesta pre ďalších záujemcov.",
            "Predávať vstupenky na nasledujúci večer až po skončení predstavenia.",
        ],
        "Uvoľniť v určenom čase neprevzaté miesta pre ďalších záujemcov.",
    ),
]
