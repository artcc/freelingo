"""Standard Slovak C1 placement questions."""

from app.data._types import AssessmentQuestion

C1_QUESTIONS: list[AssessmentQuestion] = [
    AssessmentQuestion(
        "sk-g-c1-001",
        "grammar",
        "C1",
        "Po návrate z výletu nájdeš na stole ešte teplý čaj. Sestra poznamená: "
        "„Otec tu musel byť len pred chvíľou.“ Čo vyjadruje tvar „musel“ v tejto situácii?",
        [
            "Otec mal podľa dohody krátko pred vaším návratom čakať doma.",
            "Sestra z teploty čaju usudzuje, že otec bol nedávno doma.",
            "Sestra od niekoho počula, že sa otec na chvíľu zastavil doma.",
            "Otca prinútili okolnosti, aby sa z výletu vrátil domov skôr.",
        ],
        "Sestra z teploty čaju usudzuje, že otec bol nedávno doma.",
        "sk-inference-c1",
    ),
    AssessmentQuestion(
        "sk-g-c1-002",
        "grammar",
        "C1",
        "„Po odovzdaní stavby obci zhotoviteľom nasledovala kontrola priestorov "
        "hasičmi.“ Ktorá veta zachováva poradie úkonov aj úlohy účastníkov?",
        [
            "Obec odovzdala stavbu zhotoviteľovi a hasiči potom skontrolovali priestory.",
            "Hasiči skontrolovali priestory a zhotoviteľ potom odovzdal stavbu obci.",
            "Zhotoviteľ odovzdal stavbu hasičom a obec potom skontrolovala priestory.",
            "Zhotoviteľ odovzdal stavbu obci a hasiči potom skontrolovali priestory.",
        ],
        "Zhotoviteľ odovzdal stavbu obci a hasiči potom skontrolovali priestory.",
        "sk-nominalisation-roles-c1",
    ),
    AssessmentQuestion(
        "sk-g-c1-003",
        "grammar",
        "C1",
        "„Ateliér sprístupníme verejnosti iba vtedy, ak nám vlastník dá písomný súhlas.“ "
        "Písomný súhlas sme práve dostali. Čo môžeš na základe uvedenej vety oznámiť záujemcom?",
        [
            "Potrebný súhlas už máme, otvorenie však ešte treba potvrdiť.",
            "Odoslaním súhlasu vlastník zaručil, že ateliér sprístupníme.",
            "Súhlas bol potrebný iba na to, aby sme určili dátum otvorenia.",
            "Ateliér sme mohli otvoriť aj na základe ústneho prísľubu.",
        ],
        "Potrebný súhlas už máme, otvorenie však ešte treba potvrdiť.",
        "sk-necessary-condition-c1",
    ),
    AssessmentQuestion(
        "sk-g-c1-004",
        "grammar",
        "C1",
        "Na porade zaznie: „Čo keby sme vyhodnotenie presunuli na pondelok?“ "
        "Ktorou odpoveďou prijmeš návrh s podmienkou, ktorú má splniť celý tím?",
        [
            "S pondelkom som rátala, keď som vám v piatok posielala výsledky.",
            "Ak sa zhodneme na pondelku, do piatka vám pripravím prehľad.",
            "Za mňa áno, ak všetci do piatka odovzdáme svoje podklady.",
            "Súhlasím, že o presune by sme mali všetci rozhodnúť do piatka.",
        ],
        "Za mňa áno, ak všetci do piatka odovzdáme svoje podklady.",
        "sk-tentative-co-keby-c1",
    ),
    AssessmentQuestion(
        "sk-g-c1-005",
        "grammar",
        "C1",
        "Pokyn pre uchádzačov znie: „Kópiu overovať nemusíte. Originál však nesmiete "
        "poslať poštou.“ Ktorá rada verne tlmočí obe časti pokynu?",
        [
            "Poštou pošli overenú kópiu, originál môžeš priložiť podľa uváženia.",
            "Kópiu radšej nedávaj overiť a originál pošli v samostatnej obálke.",
            "Overenie kópie je na tebe, originál do zásielky v žiadnom prípade nedávaj.",
            "Ak kópiu nedáš overiť, musíš k nej do zásielky priložiť aj originál.",
        ],
        "Overenie kópie je na tebe, originál do zásielky v žiadnom prípade nedávaj.",
        "sk-modal-scope-c1",
    ),
    AssessmentQuestion(
        "sk-g-c1-006",
        "grammar",
        "C1",
        "Jana zvyčajne sprevádza turistov po meste, horské túry prenecháva kolegom. "
        "Ktorá veta vyzdvihuje ako nečakaný práve cieľ výletu?",
        [
            "Jana včera zaviedla turistov dokonca aj na Kriváň.",
            "Dokonca aj Jana včera zaviedla turistov na Kriváň.",
            "Jana včera zaviedla na Kriváň dokonca aj turistov.",
            "Jana zaviedla turistov na Kriváň dokonca aj včera.",
        ],
        "Jana včera zaviedla turistov dokonca aj na Kriváň.",
        "sk-scalar-particles-c1",
    ),
    AssessmentQuestion(
        "sk-g-c1-007",
        "grammar",
        "C1",
        "V spomienkach vydaných vlani sa píše: „Keď som v roku 1998 odchádzala z dediny, "
        "ani vo sne mi nenapadlo, že o dva roky budem v tunajšej škole učiť.“ "
        "Ako treba chápať slová „budem učiť“?",
        [
            "Autorka pri odchode rátala s návratom do školy na dva roky.",
            "Autorka očakáva nástup do školy dva roky po vydaní spomienok.",
            "Autorka pri odchode spomínala na dva roky práce v miestnej škole.",
            "Autorka sa obzerá za nečakaným vývojom dva roky po odchode.",
        ],
        "Autorka sa obzerá za nečakaným vývojom dva roky po odchode.",
        "sk-future-in-past-c1",
    ),
    AssessmentQuestion(
        "sk-g-c1-008",
        "grammar",
        "C1",
        "Rodičia ti povedali: „Poproste trénerku, nech nám pošle rozpis ešte "
        "dnes.“ Teraz telefonuješ trénerke, ktorej vykáš. Ako jej prosbu odovzdáš?",
        [
            "Rodičia ma prosia, aby som vám dnes poslala ich rozpis.",
            "Rodičia vás prosia, aby ste im ešte dnes poslali rozpis.",
            "Prosili ste rodičov, aby vám ešte dnes poslali rozpis.",
            "Rodičia vás prosia, aby ste mi ešte dnes poslali rozpis.",
        ],
        "Rodičia vás prosia, aby ste im ešte dnes poslali rozpis.",
        "sk-reported-requests-c1",
    ),
    AssessmentQuestion(
        "sk-v-c1-001",
        "vocabulary",
        "C1",
        "Dve redakcie píšu o poruche na trati, obe však preberajú správu od toho istého "
        "cestujúceho. Čo by redaktorke poskytlo nezávislé potvrdenie udalosti?",
        [
            "Doplnenie presného času do pôvodného príspevku cestujúceho.",
            "Zverejnenie prekladu príspevku v zahraničnom denníku.",
            "Rozhovor druhej redakcie s autorom pôvodného príspevku.",
            "Záznam o zásahu od technikov, ktorí poruchu odstránili.",
        ],
        "Záznam o zásahu od technikov, ktorí poruchu odstránili.",
    ),
    AssessmentQuestion(
        "sk-v-c1-002",
        "vocabulary",
        "C1",
        "Obec ti odpísala: „Vaše podanie sme postúpili okresnému úradu.“ "
        "Čo sa už s tvojou vecou stalo?",
        [
            "Okresný úrad ju po posúdení vrátil obci na doplnenie.",
            "Obec ju odovzdala inému úradu, ktorý sa ňou má zaoberať.",
            "Obec ju vybavila a okresný úrad dostal kópiu rozhodnutia.",
            "Okresný úrad požiadal obec, aby rozhodla v jeho mene.",
        ],
        "Obec ju odovzdala inému úradu, ktorý sa ňou má zaoberať.",
    ),
    AssessmentQuestion(
        "sk-v-c1-003",
        "vocabulary",
        "C1",
        "Prenajímateľ si v zmluve vyhradil právo raz za štvrťrok skontrolovať sklad. "
        "Ako túto časť zmluvy vysvetlíš kolegovi?",
        [
            "Prenajímateľ sa zaviazal vykonať každú štvrťročnú kontrolu osobne.",
            "Prenajímateľ musí o každej kontrole najprv hlasovať s nájomcami.",
            "Prenajímateľ môže možnosť kontroly v danom štvrťroku aj nevyužiť.",
            "Prenajímateľ prenechal rozhodovanie o vykonaní kontroly nájomcovi.",
        ],
        "Prenajímateľ môže možnosť kontroly v danom štvrťroku aj nevyužiť.",
    ),
    AssessmentQuestion(
        "sk-v-c1-004",
        "vocabulary",
        "C1",
        "Kolega pri obede povie: „Keď bude treba, rád vám pomôžem so sťahovaním.“ "
        "Ktorou odpoveďou ho hneď chytíš za slovo?",
        [
            "Výborne, tak s tebou v sobotu o deviatej počítame pri dodávke.",
            "To si cením, ale najprv zistím, či nám niekoho nepošle firma.",
            "To je od teba milé, lenže nábytok sme už presťahovali včera.",
            "Vďaka, keby si sa raz sťahoval ty, tiež ti radi pomôžeme.",
        ],
        "Výborne, tak s tebou v sobotu o deviatej počítame pri dodávke.",
    ),
    AssessmentQuestion(
        "sk-v-c1-005",
        "vocabulary",
        "C1",
        "Na schôdzi bolo 18 z 30 členov. Návrh podporilo desať, päť bolo proti "
        "a traja sa zdržali. Ktorou formuláciou presne vystihneš výsledok?",
        [
            "Za návrh hlasovala nadpolovičná väčšina všetkých členov.",
            "Návrh získal nadpolovičnú väčšinu hlasov prítomných členov.",
            "Podpora návrhu dosiahla presne polovicu všetkých prítomných.",
            "Proti návrhu sa vyslovili všetci ôsmi, ktorí ho nepodporili.",
        ],
        "Návrh získal nadpolovičnú väčšinu hlasov prítomných členov.",
    ),
    AssessmentQuestion(
        "sk-v-c1-006",
        "vocabulary",
        "C1",
        "„Prvé týždne sa nič nedialo. Po náleze listu však pátranie nabralo nečakaný "
        "spád.“ Ktoré pokračovanie najlepšie rozvíja posledné spojenie?",
        [
            "Za dva dni sme našli troch svedkov a stopa nás zaviedla až do Viedne.",
            "Ďalší mesiac sme podľa pôvodného plánu prepisovali záznamy z archívu.",
            "Na rozbor papiera sme si vopred vyhradili dostatočnú časovú rezervu.",
            "S odstupom času sme si na obsah listu spomínali čoraz nejasnejšie.",
        ],
        "Za dva dni sme našli troch svedkov a stopa nás zaviedla až do Viedne.",
    ),
    AssessmentQuestion(
        "sk-v-c1-007",
        "vocabulary",
        "C1",
        "Rybári chcú pri rieke pokoj, vodáci ľahší prístup k vode. Obe skupiny žiadajú "
        "odstránenie odpadu. Ako sprostredkovateľ chceš začať styčným bodom. Čo povieš?",
        [
            "Najskôr si povedzme, kde by sa dali bezpečne spúšťať člny.",
            "Začnime tým, v ktorých hodinách potrebuje byť na brehu ticho.",
            "Skúsme sa najprv dohodnúť na spoločnom čistení brehov.",
            "Najprv si ujasnime, čí spôsob využitia rieky má prednosť.",
        ],
        "Skúsme sa najprv dohodnúť na spoločnom čistení brehov.",
    ),
    AssessmentQuestion(
        "sk-v-c1-008",
        "vocabulary",
        "C1",
        "Autorka odhadla účasť podľa počtu rezervácií a dodala: „Tento údaj berte "
        "s rezervou.“ Ako má redaktor s číslom naložiť?",
        [
            "Pripočítať k nemu voľné miesta odložené pre hostí.",
            "Použiť ho ako presný počet ľudí, ktorí naozaj prišli.",
            "Uviesť ho ako dolnú hranicu skutočnej návštevnosti.",
            "Pri zverejnení upozorniť, že sa môže od účasti líšiť.",
        ],
        "Pri zverejnení upozorniť, že sa môže od účasti líšiť.",
    ),
    AssessmentQuestion(
        "sk-r-c1-001",
        "reading",
        "C1",
        "„Do knižnice prišlo v máji o tretinu viac ľudí ako v apríli,“ uviedla vedúca. "
        "Na otázku, či za tým stojí nové detské oddelenie, odpovedala: „Možno. V máji "
        "však k nám po prvý raz zavítali aj celé triedy v rámci povinných exkurzií. "
        "V štatistike ich osobitne nevedieme.“ Ktorý titulok zodpovedá jej vyjadreniu?",
        [
            "Školské exkurzie zvýšili v máji návštevnosť knižnice o tretinu",
            "Po odrátaní školských tried zostala návštevnosť na aprílovej úrovni",
            "Návštevnosť stúpla, podiel nového oddelenia na raste zostáva nejasný",
            "Nové oddelenie prilákalo o tretinu viac detí aj mimo školských exkurzií",
        ],
        "Návštevnosť stúpla, podiel nového oddelenia na raste zostáva nejasný",
    ),
    AssessmentQuestion(
        "sk-r-c1-002",
        "reading",
        "C1",
        "„Žiadateľov, ktorí k prihláške priložili potvrdenie vydané pred januárom tohto "
        "roka, vyzývame na predloženie nového dokladu. Od tejto požiadavky upúšťame "
        "v prípade osôb, ktorých údaje sme medzičasom overili v registri.“ Jana má "
        "potvrdenie z vlaňajšieho decembra. Úrad jej včera potvrdil úspešné overenie "
        "údajov v registri. Čo pre ňu z výzvy vyplýva?",
        [
            "Vďaka overeniu sa na ňu povinnosť dodať nový doklad nevzťahuje.",
            "Musí doložiť januárové potvrdenie spolu s výpisom z registra.",
            "Výnimku získa, až keď sama predloží údaje z registra úradu.",
            "Musí predložiť nový doklad, lebo overenie prebehlo až po podaní.",
        ],
        "Vďaka overeniu sa na ňu povinnosť dodať nový doklad nevzťahuje.",
    ),
    AssessmentQuestion(
        "sk-r-c1-003",
        "reading",
        "C1",
        "Pekáreň píše kaviarni: „Ak si pečivo vyzdvihnete sami, ponecháme vám vlaňajšie "
        "ceny. Pri odbere nad päťdesiat kusov denne vám ho za rovnakú cenu aj dovezieme. "
        "V sobotu však rozvoz nezabezpečujeme.“ Kaviareň potrebuje v piatok presne "
        "päťdesiat a v sobotu šesťdesiat kusov. Ako si podľa ponuky zachová pôvodné ceny?",
        [
            "V piatok využije rozvoz, v sobotu si pečivo vyzdvihne sama.",
            "V piatok si príde po pečivo, v sobotu využije rozvoz.",
            "Objedná si rozvoz na oba dni podľa priemerného denného odberu.",
            "V oba dni si objednané pečivo vyzdvihne priamo v pekárni.",
        ],
        "V oba dni si objednané pečivo vyzdvihne priamo v pekárni.",
    ),
    AssessmentQuestion(
        "sk-r-c1-004",
        "reading",
        "C1",
        "„Tak ja sa už radšej do ničoho miešať nebudem,“ povedal Robo po porade. "
        "„Ale veď bez teba by sme tú chybu ani nenašli,“ odvetila Lea. „Nabudúce "
        "mi len daj vedieť skôr, nech stihnem opraviť aj vytlačené podklady.“ "
        "Čo chce Lea svojou odpoveďou dosiahnuť?",
        [
            "Presvedčiť Roba, aby opravu podkladov nabudúce prevzal sám.",
            "Povzbudiť Roba, aby na chyby upozorňoval s väčším predstihom.",
            "Požiadať Roba, aby ďalšie chyby oznámil až po skončení porady.",
            "Naznačiť Robovi, že kontrolu pred tlačou odteraz zabezpečí sama.",
        ],
        "Povzbudiť Roba, aby na chyby upozorňoval s väčším predstihom.",
    ),
    AssessmentQuestion(
        "sk-r-c1-005",
        "reading",
        "C1",
        "Organizátori zverejnili výsledky ankety: „Zo sto oslovených sa vrátilo "
        "šesťdesiat dotazníkov. V štyridsiatich sa uvádza záujem o večerný kurz. "
        "V ďalších desiatich zostala táto otázka bez odpovede.“ Ktoré zhrnutie "
        "môže organizátor použiť bez domýšľania názorov účastníkov?",
        [
            "Večerný kurz odmietla pätina ľudí, ktorým sme dotazník poslali.",
            "Záujem prejavili dve tretiny ľudí, ktorí odpovedali na túto otázku.",
            "Večerný kurz by si zvolila väčšina zo všetkých sto oslovených.",
            "Záujem o večerný kurz uviedli dve tretiny tých, čo dotazník vrátili.",
        ],
        "Záujem o večerný kurz uviedli dve tretiny tých, čo dotazník vrátili.",
    ),
    AssessmentQuestion(
        "sk-r-c1-006",
        "reading",
        "C1",
        "„V nedeľu ráno stojím pred stanicou a vo vrecku nahmatám cudzí kľúč. Hneď "
        "sa mi vybaví piatková skúška. Po nej sme si s Mišom omylom vymenili bundy. "
        "V sobotu som z domu ani nevyšla. A teraz mi už o päť minút ide vlak a Mišo "
        "mi nedvíha telefón.“ Ktorý okamih označuje rozprávačka slovom „teraz“?",
        [
            "Piatkový večer krátko po tom, čo si s Mišom vymenili bundy.",
            "Sobotné dopoludnie, keď sa rozhodla, že cez deň zostane doma.",
            "Nedeľné ráno po nájdení kľúča, kým ešte čaká na odchod vlaku.",
            "Chvíľu po návrate z cesty, keď si spätne vybavuje udalosti víkendu.",
        ],
        "Nedeľné ráno po nájdení kľúča, kým ešte čaká na odchod vlaku.",
    ),
    AssessmentQuestion(
        "sk-r-c1-007",
        "reading",
        "C1",
        "Zápis zo schôdze: „Obyvatelia súhlasia s letným kinom do desiatej za predpokladu, "
        "že usporiadateľ zabezpečí upratovanie. Ten potvrdil čas skončenia a navrhol, "
        "aby sa o upratovanie striedavo starali jednotlivé vchody. K tomuto bodu sa "
        "vrátime po porade domových zástupcov.“ Čo má sprostredkovateľ ešte vyriešiť?",
        [
            "Či obyvatelia prijmú desiatu hodinu za čas skončenia podujatia.",
            "Kto prevezme upratovanie, od ktorého závisí súhlas obyvateľov.",
            "V akom poradí sa vchody vystriedajú pri už schválenom upratovaní.",
            "Ktorý zástupca oznámi usporiadateľovi jeho potvrdenú povinnosť upratať.",
        ],
        "Kto prevezme upratovanie, od ktorého závisí súhlas obyvateľov.",
    ),
    AssessmentQuestion(
        "sk-r-c1-008",
        "reading",
        "C1",
        "Múzeum napísalo sprievodcom: „Vzhľadom na opravu schodiska prosíme, aby ste "
        "skupiny po prehliadke odvádzali cez nádvorie. Pokyn sa netýka návštevníkov, "
        "ktorí potrebujú výťah. Tým zostáva k dispozícii bočný východ pri šatni.“ "
        "Ktorým oznamom sprievodkyňa na záver prehliadky zachová zmysel pokynu?",
        [
            "Vyjdeme cez nádvorie. Kto potrebuje výťah, môže využiť východ pri šatni.",
            "Vyjdeme popri šatni. Na nádvorie pôjdu tí, ktorí potrebujú výťah.",
            "Kto prišiel cez nádvorie, vráti sa tadiaľ. Ostatní pôjdu popri šatni.",
            "Zídeme po schodisku na nádvorie. Pri šatni sa stretneme s ostatnými.",
        ],
        "Vyjdeme cez nádvorie. Kto potrebuje výťah, môže využiť východ pri šatni.",
    ),
]
