"""Slovak C2 placement items on voice, nuance and interaction."""

from app.data._types import AssessmentQuestion

C2_QUESTIONS: list[AssessmentQuestion] = [
    AssessmentQuestion(
        "sk-g-c2-001",
        "grammar",
        "C2",
        "„Kufre máme zbalené, taxík čaká a teraz sa zasekol zámok. Už len to nám "
        "chýbalo, aby sme sa z bytu dostávali cez balkón!“ Čo vyjadruje druhá veta?",
        [
            "Hovoriaci ľutuje, že s odchodom cez balkón nerátali skôr.",
            "Hovoriaci oznamuje, že poslednou prekážkou je prechod cez balkón.",
            "Hovoriaci sa hrozí predstavy, že by ešte aj museli liezť cez balkón.",
            "Hovoriaci si vydýchol, lebo našiel poslednú možnosť, ako sa dostať von.",
        ],
        "Hovoriaci sa hrozí predstavy, že by ešte aj museli liezť cez balkón.",
        "sk-este-chybalo-c2",
    ),
    AssessmentQuestion(
        "sk-g-c2-002",
        "grammar",
        "C2",
        "„Elena pozrela na hodiny. Prečo jej ešte nezavolali? Veď zajtra už môže byť "
        "neskoro!“ Ako by Elena vyslovila túto myšlienku priamo, keby hovorila o sebe?",
        [
            "„Prečo mi ešte nezavolali? Veď zajtra už môže byť neskoro!“",
            "„Prečo som im ešte nezavolala? Veď zajtra už môže byť neskoro!“",
            "„Prečo mi ešte nezavolali? Veď zajtra už bude neskoro!“",
            "„Prečo jej ešte nezavolali? Veď už dnes môže byť neskoro!“",
        ],
        "„Prečo mi ešte nezavolali? Veď zajtra už môže byť neskoro!“",
        "sk-free-indirect-voice-c2",
    ),
    AssessmentQuestion(
        "sk-g-c2-003",
        "grammar",
        "C2",
        "Výbor poslal správu členom aj hosťom. Prílohu pribalil členom, hosťom nie. "
        "Ktoré znenie obmedzuje iba okruh príjemcov prílohy a zachováva ostatné údaje?",
        [
            "Výbor poslal len správu členom aj hosťom, prílohu dostali aj členovia.",
            "Len výbor poslal správu členom aj hosťom a členom pribalil prílohu.",
            "Výbor poslal správu aj prílohu len členom, hosťom poslal prílohu.",
            "Výbor poslal správu členom aj hosťom, prílohu však poslal len členom.",
        ],
        "Výbor poslal správu členom aj hosťom, prílohu však poslal len členom.",
        "sk-focus-particles-c2",
    ),
    AssessmentQuestion(
        "sk-g-c2-004",
        "grammar",
        "C2",
        "„Klára požiadala Vieru, aby porovnala svoj návrh s Kláriným posudkom.“ "
        "Ktoré znenie zachováva rozdelenie úloh aj autorstvo oboch textov?",
        [
            "Klára má na Vierinu žiadosť porovnať Vierin návrh s vlastným posudkom.",
            "Viera má na Klárinu žiadosť porovnať Vierin návrh s Kláriným posudkom.",
            "Viera má na Klárinu žiadosť porovnať Klárin návrh s vlastným posudkom.",
            "Klára má na Vierinu žiadosť porovnať vlastný návrh s Vieriným posudkom.",
        ],
        "Viera má na Klárinu žiadosť porovnať Vierin návrh s Kláriným posudkom.",
        "sk-reference-repair-c2",
    ),
    AssessmentQuestion(
        "sk-g-c2-005",
        "grammar",
        "C2",
        "Dana zistila, že otázkou o výdavkoch nechtiac zasiahla oboch hostí na citlivom "
        "mieste. V ďalšej otázke sa už sama ovládla. Ako to povie kolegovi?",
        [
            "„Asi som si stúpila na otlak, tak som im potom radšej stúpila na jazyk.“",
            "„Asi mi stúpili na otlak, tak som si potom radšej stúpila na jazyk.“",
            "„Asi som im stúpila na otlak, tak si potom radšej stúpili na jazyk.“",
            "„Asi som im stúpila na otlak, tak som si potom radšej stúpila na jazyk.“",
        ],
        "„Asi som im stúpila na otlak, tak som si potom radšej stúpila na jazyk.“",
        "sk-idiom-dative-c2",
    ),
    AssessmentQuestion(
        "sk-g-c2-006",
        "grammar",
        "C2",
        "„Osoby poverené kontrolou preukážu svoju totožnosť osobám podliehajúcim "
        "kontrole.“ Ktorá ústna inštrukcia vystihuje oznam bez pridania ďalšej povinnosti?",
        [
            "Ak vás prídu kontrolovať, preukážte svoju totožnosť tým, ktorí vás kontrolujú.",
            "Ak ste niekoho poverili kontrolou, preukážte mu najprv svoju totožnosť.",
            "Ak vás poverili kontrolou, preukážte svoju totožnosť tým, ktorých kontrolujete.",
            "Ak vykonávate kontrolu, vymeňte si s kontrolovanými doklady totožnosti.",
        ],
        "Ak vás poverili kontrolou, preukážte svoju totožnosť tým, ktorých kontrolujete.",
        "sk-formal-participles-c2",
    ),
    AssessmentQuestion(
        "sk-g-c2-007",
        "grammar",
        "C2",
        "„Rozhodlo sa, že posudky vypracované komisiou zverejní tajomník.“ "
        "Ktorá úprava zachová iba tie úlohy, ktoré zápis výslovne niekomu pripisuje?",
        [
            "Komisia rozhodla, že jej posudky zverejní tajomník.",
            "Komisia vypracovala posudky a podľa rozhodnutia ich zverejní tajomník.",
            "Tajomník rozhodol o zverejnení posudkov, ktoré vypracovala komisia.",
            "Komisia a tajomník rozhodli, že posudky komisie zverejní tajomník.",
        ],
        "Komisia vypracovala posudky a podľa rozhodnutia ich zverejní tajomník.",
        "sk-agent-recovery-c2",
    ),
    AssessmentQuestion(
        "sk-g-c2-008",
        "grammar",
        "C2",
        "„Sálu prenajmeme, len ak bude zabezpečený dozor. Aj potom si vyhradzujeme právo "
        "žiadosť zamietnuť.“ Ako má organizátorka opísať stav po zabezpečení dozoru?",
        [
            "Bez dozoru by sme sálu nedostali, ani teraz však prenájom nemáme istý.",
            "Sálu už máme prisľúbenú, zamietnuť môžu iba náš výber osoby na dozor.",
            "Dozor zvýšil naše šance, ale o sálu by sme sa mohli uchádzať aj bez neho.",
            "Prenájom je tým potvrdený, správca ho môže zrušiť len pri výpadku dozoru.",
        ],
        "Bez dozoru by sme sálu nedostali, ani teraz však prenájom nemáme istý.",
        "sk-conditional-commitment-c2",
    ),
    AssessmentQuestion(
        "sk-v-c2-001",
        "vocabulary",
        "C2",
        "Sprievodca zaviedol skupinu do slepej uličky a poznamenal: „Preto ma tak radi "
        "posielajú na školenia o orientácii v teréne.“ Čím zľahčil vlastné zaváhanie?",
        [
            "Dobromyseľným podpichovaním účastníkov kurzu.",
            "Sebairóniou na účet svojich odborných schopností.",
            "Uštipačnou poznámkou na adresu miestnych obyvateľov.",
            "Dvojzmyselnou narážkou na správanie skupiny.",
        ],
        "Sebairóniou na účet svojich odborných schopností.",
    ),
    AssessmentQuestion(
        "sk-v-c2-002",
        "vocabulary",
        "C2",
        "Výrok „Za týchto okolností by som za návrh nehlasoval“ vyšiel v novinách ako "
        "„Za návrh by som nehlasoval“. Poslanec namieta, že jeho postoj teraz vyzerá "
        "bezpodmienečne. Čo presne redakcii vyčíta?",
        [
            "Pripísala mu zásluhu za zamietnutie návrhu.",
            "Zamenila si ho s autorom protinávrhu.",
            "Vložila mu do úst súhlas s predloženým návrhom.",
            "Vytrhla jeho odmietnutie z kontextu.",
        ],
        "Vytrhla jeho odmietnutie z kontextu.",
    ),
    AssessmentQuestion(
        "sk-v-c2-003",
        "vocabulary",
        "C2",
        "„Ďakujeme, že ste nám konečne odpísali.“ Autorka chcela poďakovať bez toho, "
        "aby naznačila, ako dlho čakala. Čo jej najvýstižnejšie poradíš?",
        [
            "Doplň oslovenie, aby bolo jasné, komu patrí zásluha za odpoveď.",
            "Spresni dátum, aby sa odstránil dvojaký výklad lehoty.",
            "Vynechaj slovo „konečne“, dodáva vete nežiaduci podtón.",
            "Pridaj slovo „až“, aby si zmiernila hodnotenie rýchlosti odpovede.",
        ],
        "Vynechaj slovo „konečne“, dodáva vete nežiaduci podtón.",
    ),
    AssessmentQuestion(
        "sk-v-c2-004",
        "vocabulary",
        "C2",
        "„Mal som pripravený celý zoznam výhrad. Len čo však riaditeľ sám pomenoval všetky "
        "chyby a navrhol odškodnenie, môj bojovný prejav stratil zmysel.“ Čo riaditeľ urobil?",
        [
            "Vzal rečníkovi vietor z plachiet.",
            "Stúpil rečníkovi na otlak.",
            "Začal chodiť okolo horúcej kaše.",
            "Hodil rečníkovi poleno pod nohy.",
        ],
        "Vzal rečníkovi vietor z plachiet.",
    ),
    AssessmentQuestion(
        "sk-v-c2-005",
        "vocabulary",
        "C2",
        "Kolegyňa tvrdí, že odmenu treba vrátiť, lebo tak vyšiel výpočet v internetovej "
        "kalkulačke. Pod ním stojí: „Výsledok má informatívny charakter.“ Čo jej odpovieš?",
        [
            "„Ak si údaje zadala správne, výsledok už predstavuje záväznú sumu.“",
            "„Sumu treba vrátiť hneď, až potom sa dá požiadať o prepočet.“",
            "„Výpočet ti pomôže zorientovať sa, sám ti však povinnosť neukladá.“",
            "„Výpočet platí do odvolania, takže zatiaľ sa ním musíš riadiť.“",
        ],
        "„Výpočet ti pomôže zorientovať sa, sám ti však povinnosť neukladá.“",
    ),
    AssessmentQuestion(
        "sk-v-c2-006",
        "vocabulary",
        "C2",
        "V diskusii niekto tvrdí, že si o prestávku požiadala preto, aby si zmarila "
        "hlasovanie. O prestávku si naozaj požiadala, dôvodom bol pokazený mikrofón. "
        "Ktorou vetou sa ohradíš priamo proti pripísanému motívu?",
        [
            "„Nevkladajte mi do úst žiadosť, ktorú som nikdy nevyslovila.“",
            "„Nepodsúvajte mi úmysel prekaziť hlasovanie.“",
            "„Nevykladajte si moje mlčanie ako tichý súhlas.“",
            "„Nezľahčujte moje obavy z výsledku hlasovania.“",
        ],
        "„Nepodsúvajte mi úmysel prekaziť hlasovanie.“",
    ),
    AssessmentQuestion(
        "sk-v-c2-007",
        "vocabulary",
        "C2",
        "„Komisia sa ospravedlnila, no cenu dodnes ponechala človeku, ktorému ju udelila "
        "omylom.“ Čo podľa autora ešte chýba, ak žiada, aby cenu dostala skutočná víťazka?",
        [
            "Napraviť krivdu spôsobenú pôvodným rozhodnutím.",
            "Vysloviť poľutovanie nad nevhodným správaním víťazky.",
            "Prehliadnuť prešľap pri odovzdávaní ocenenia.",
            "Pripísať zásluhu za odhalenie omylu členom komisie.",
        ],
        "Napraviť krivdu spôsobenú pôvodným rozhodnutím.",
    ),
    AssessmentQuestion(
        "sk-v-c2-008",
        "vocabulary",
        "C2",
        "„Keď už som tu, rád by som reagoval na číslo, ktoré pred chvíľou uviedol pán "
        "poslanec. V správe je suma za tri roky, nie za jeden.“ Ako má predsedajúca "
        "označiť tento krátky vstup?",
        [
            "Ako predbežný prísľub doplnenia správy.",
            "Ako odvolanie vlastného výroku poslanca.",
            "Ako žiadosť o zmenu programu rokovania.",
            "Ako faktickú poznámku k vystúpeniu poslanca.",
        ],
        "Ako faktickú poznámku k vystúpeniu poslanca.",
    ),
    AssessmentQuestion(
        "sk-r-c2-001",
        "reading",
        "C2",
        "„Ubytovateľ nás ubezpečil, že izby sú ako stvorené na nerušený odpočinok. "
        "Prvú noc sme sa cez stenu naučili celý repertoár susednej kapely. Druhú už "
        "hrali na želanie. Veru, oddýchli sme si ako málokedy.“ Na čom stojí záver zápisu?",
        [
            "Na úľave, že po prvej noci majiteľ zabezpečil hosťom tichšie izby.",
            "Na vďačnosti, že hudobníci prispôsobili hlasitosť požiadavkám hostí.",
            "Na sklamaní, že sľúbený hudobný program bol až v susednej miestnosti.",
            "Na rozpore medzi sľúbeným pokojom a nechceným nočným koncertom.",
        ],
        "Na rozpore medzi sľúbeným pokojom a nechceným nočným koncertom.",
    ),
    AssessmentQuestion(
        "sk-r-c2-002",
        "reading",
        "C2",
        "„Podľa staviteľa ide o ‚citlivý zásah do pôvodnej zástavby‘. Keď som sa včera "
        "vrátila na ulicu svojho detstva, z troch domov som spoznala jedine čísla. "
        "Tie, ako mi vysvetlil strážnik, zatiaľ nestihli vymeniť.“ Ako pracuje autorka "
        "s úvodným hodnotením?",
        [
            "Prijíma ho, lebo pôvodné označenie domov ostalo na svojom mieste.",
            "Stavia ho proti vlastnej skúsenosti, ktorá spochybňuje šetrnosť úprav.",
            "Pripisuje ho strážnikovi, ktorý vysvetľuje oneskorenie stavebných prác.",
            "Spresňuje ho údajom staviteľa o zámernom zachovaní pôvodných čísel.",
        ],
        "Stavia ho proti vlastnej skúsenosti, ktorá spochybňuje šetrnosť úprav.",
    ),
    AssessmentQuestion(
        "sk-r-c2-003",
        "reading",
        "C2",
        "„Otec zavrel bránu. Kde sa zase túla ten chlapec? Veď mu to včera dvakrát "
        "pripomínal. Na druhom konci dediny zatiaľ syn držal susedovi rebrík a o "
        "meškajúcom autobuse ešte netušil.“ Čo sa mení v poslednej vete?",
        [
            "Od otcovej netrpezlivosti prechádzame k okolnostiam, ktoré otec zjavne nepozná.",
            "Syn preberá rozprávanie a vysvetľuje, prečo otcovu pripomienku ignoroval.",
            "Do otcovej spomienky vstupuje sused, ktorý ho upozornil na meškanie autobusu.",
            "Otec si sám odpovedá na otázku, keď vidí syna s rebríkom na konci dediny.",
        ],
        "Od otcovej netrpezlivosti prechádzame k okolnostiam, ktoré otec zjavne nepozná.",
    ),
    AssessmentQuestion(
        "sk-r-c2-004",
        "reading",
        "C2",
        "Obecný spravodaj vyšiel s titulkom „Kto druhému jamu kope, musí ju aj označiť“. "
        "Pod ním sa píše, že po dvoch pádoch chodcov dostali firmy nové pokyny na "
        "zabezpečenie výkopov. Ako titulok využíva známe príslovie?",
        [
            "Pôvodnú výstrahu uplatňuje na chodcov, ktorí prehliadajú značky pri výkopoch.",
            "Zodpovednosť presúva na obec, ktorá odteraz musí označiť jamy po firmách.",
            "Obraz zákernosti mení na skutočný výkop a očakávaný trest na povinnosť firmy.",
            "Naznačuje, že vinníkom nehody sa stal človek, ktorý sám spadol do jamy.",
        ],
        "Obraz zákernosti mení na skutočný výkop a očakávaný trest na povinnosť firmy.",
    ),
    AssessmentQuestion(
        "sk-r-c2-005",
        "reading",
        "C2",
        "„Prihlášky doručené do štvrtka vrátane zaradíme do prvého kola. Ostatné posúdime "
        "v druhom kole, ak zostanú voľné miesta.“ Ninu na pošte uistili, že zásielku "
        "odoslanú v stredu doručia v piatok. Čo jej povieš, ak príde podľa plánu?",
        [
            "„Prvé kolo stíhaš, na obálke bude stredajšia pečiatka.“",
            "„Do prvého kola sa nedostaneš a ďalšie posúdenie závisí od počtu voľných miest.“",
            "„V druhom kole ťa posúdia určite, od voľných miest závisí až prijatie.“",
            "„Na druhé kolo musíš podať novú prihlášku, táto po štvrtku zanikne.“",
        ],
        "„Do prvého kola sa nedostaneš a ďalšie posúdenie závisí od počtu voľných miest.“",
    ),
    AssessmentQuestion(
        "sk-r-c2-006",
        "reading",
        "C2",
        "„Prečo ste zasa odmietli pozvanie?“ — „Vlani sa ku mne list dostal až po "
        "podujatí. Tento rok som sa ospravedlnila, lebo v rovnakom čase vystupujem "
        "v Košiciach.“ Na ktorú časť otázky reaguje hosťka zmienkou o liste?",
        [
            "Na domnienku, že tento rok dala pred Košicami prednosť inému podujatiu.",
            "Na pochybnosť, či organizátori tento rok poslali pozvanie včas.",
            "Na tvrdenie, že vlani svoju neúčasť ospravedlnila pracovnými povinnosťami.",
            "Na predstavu, že už vlani mala možnosť prísť a vedome ju odmietla.",
        ],
        "Na predstavu, že už vlani mala možnosť prísť a vedome ju odmietla.",
    ),
    AssessmentQuestion(
        "sk-r-c2-007",
        "reading",
        "C2",
        "„Sľúbiť nám ihrisko sľúbili. Na jar sme dostali aj kľúč od brány. Teraz by sme "
        "ešte potrebovali, aby za tou bránou bolo kam postaviť bránky,“ povedal tréner "
        "pri pohľade na hromady sutiny. Čo uznáva a čo spochybňuje?",
        [
            "Uznáva, že ihrisko sa dá používať, pochybuje však o bezpečnosti zámku.",
            "Uznáva, že suť odstránia na jar, pochybuje však o dodaní nových bránok.",
            "Uznáva, že dostali prísľub aj kľúč, spochybňuje však reálne splnenie sľubu.",
            "Uznáva, že ihrisko je hotové, spochybňuje však právo mužstva vstúpiť dnu.",
        ],
        "Uznáva, že dostali prísľub aj kľúč, spochybňuje však reálne splnenie sľubu.",
    ),
    AssessmentQuestion(
        "sk-r-c2-008",
        "reading",
        "C2",
        "Predsedníčka na záver povedala: „Beriem späť slová o jednomyseľnej podpore. "
        "Nikto síce nehlasoval proti, dvaja sa však zdržali. Uznesenie prešlo. Na žiadosť "
        "predkladateľa príde jeho príloha na rad až v máji.“ Čo má zaznieť v hlásení?",
        [
            "Uznesenie prijali bez hlasov proti, dvaja sa zdržali. Prílohu prerokujú v máji.",
            "Uznesenie prijali spolu s prílohou, proti nej však dvaja vzniesli námietku.",
            "Po dvoch hlasoch proti uznesenie odložili a v máji ho prerokujú aj s prílohou.",
            "Uznesenie podporili všetci, dvaja sa zdržali až pri májovom termíne rokovania.",
        ],
        "Uznesenie prijali bez hlasov proti, dvaja sa zdržali. Prílohu prerokujú v máji.",
    ),
]
