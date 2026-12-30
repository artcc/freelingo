"""Slovak A2 placement questions: eight items per skill."""

from app.data._types import AssessmentQuestion

A2_QUESTIONS: list[AssessmentQuestion] = [
    AssessmentQuestion(
        "sk-g-a2-001",
        "grammar",
        "A2",
        "„Kde čakáte na vlak?“ „Na ___, hneď pri schodoch.“",
        ["druhé nástupište", "druhého nástupišťa", "druhom nástupišti", "druhým nástupišťom"],
        "druhom nástupišti",
        "sk-locative-a2",
    ),
    AssessmentQuestion(
        "sk-g-a2-002",
        "grammar",
        "A2",
        "„Odkiaľ ide ten autobus?“ „Zo ___ priamo do centra.“",
        ["stanice", "stanicu", "stanicou", "stanici"],
        "stanice",
        "sk-genitive-a2",
    ),
    AssessmentQuestion(
        "sk-g-a2-003",
        "grammar",
        "A2",
        "Zuzana píše o včerajšom výlete: „Brat bol v múzeu, ale ja ___ na hrad.“",
        ["som išiel", "si išla", "sme išli", "som išla"],
        "som išla",
        "sk-irregular-past-a2",
    ),
    AssessmentQuestion(
        "sk-g-a2-004",
        "grammar",
        "A2",
        "„Čo si dal sestre na cestu?“ „Dal som ___ vodu a niečo na jedenie.“",
        ["ju", "jej", "ňou", "ona"],
        "jej",
        "sk-dative-pronouns-a2",
    ),
    AssessmentQuestion(
        "sk-g-a2-005",
        "grammar",
        "A2",
        "Marek opisuje svoje ráno: „Najprv som sa osprchoval, potom ___ vyčistil zuby.“",
        ["som sa", "som si", "si som", "sa som"],
        "som si",
        "sk-reflexive-order-a2",
    ),
    AssessmentQuestion(
        "sk-g-a2-006",
        "grammar",
        "A2",
        "Na úrade vykáte jednému mužovi. Posledná kolónka má zostať prázdna. "
        "Ktorý pokyn mu dáte?",
        [
            "Poslednú kolónku vyplň.",
            "Poslednú kolónku vyplňte.",
            "Poslednú kolónku nevypĺňaj.",
            "Poslednú kolónku nevypĺňajte.",
        ],
        "Poslednú kolónku nevypĺňajte.",
        "sk-negative-imperative-a2",
    ),
    AssessmentQuestion(
        "sk-g-a2-007",
        "grammar",
        "A2",
        "„Ktorá taška stojí menej?“ „Tá zelená je o päť eur ___ ako modrá.“",
        ["lacnejšia", "lacnejšie", "lacnejší", "najlacnejšia"],
        "lacnejšia",
        "sk-comparison-a2",
    ),
    AssessmentQuestion(
        "sk-g-a2-008",
        "grammar",
        "A2",
        "„Čo budete zajtra robiť, kým budeme nakupovať?“ „My ___ na vás pred obchodom.“",
        ["budeme počkať", "budú čakať", "budeme čakať", "budete čakať"],
        "budeme čakať",
        "sk-future-a2",
    ),
    AssessmentQuestion(
        "sk-v-a2-001",
        "vocabulary",
        "A2",
        "Lístok na vlak už mám. Chcem mať isté aj konkrétne sedadlo pri okne. " "Čo si ešte kúpim?",
        ["Spiatočný lístok.", "Cestovný poriadok.", "Jednosmerný lístok.", "Miestenku."],
        "Miestenku.",
    ),
    AssessmentQuestion(
        "sk-v-a2-002",
        "vocabulary",
        "A2",
        "„Autobus odišiel načas o ôsmej. Na zastávku sme prišli dve minúty po ôsmej.“ "
        "Čo sa stalo?",
        ["Stihli sme spoj.", "Zmeškali sme spoj.", "Zrušili nám spoj.", "Spoj mal meškanie."],
        "Zmeškali sme spoj.",
    ),
    AssessmentQuestion(
        "sk-v-a2-003",
        "vocabulary",
        "A2",
        "V penzióne máme v cene pobytu raňajky a večeru. Obed si platíme zvlášť. "
        "Akú stravu máme?",
        ["Polpenziu.", "Plnú penziu.", "Len raňajky.", "Len večeru."],
        "Polpenziu.",
    ),
    AssessmentQuestion(
        "sk-v-a2-004",
        "vocabulary",
        "A2",
        "„Sedím na stoličke, ale mám pocit, že sa celá izba krúti.“ "
        "Ktorý príznak opisuje pacient?",
        ["Zimnicu.", "Nádchu.", "Závrat.", "Suchý kašeľ."],
        "Závrat.",
    ),
    AssessmentQuestion(
        "sk-v-a2-005",
        "vocabulary",
        "A2",
        "„Po sprche mám mokré vlasy. Chcem ich rýchlo vysušiť teplým vzduchom.“ "
        "Čo hľadám v kúpeľni?",
        ["Hrebeň.", "Fén.", "Osušku.", "Sprchový gél."],
        "Fén.",
    ),
    AssessmentQuestion(
        "sk-v-a2-006",
        "vocabulary",
        "A2",
        "Posielaš doporučený list. Čo si necháš ako doklad o tom, že si ho na pošte odovzdal?",
        ["Poradové číslo.", "Poštovú známku.", "Podací lístok.", "Prázdnu obálku."],
        "Podací lístok.",
    ),
    AssessmentQuestion(
        "sk-v-a2-007",
        "vocabulary",
        "A2",
        "„Posledný modrý kabát sme predali ráno. Ďalšie dostaneme až v pondelok.“ "
        "Ako opíše predavačka dnešný stav?",
        [
            "Modré kabáty sú v zľave.",
            "Modré kabáty sú na sklade.",
            "Modré kabáty sú vo výklade.",
            "Modré kabáty sú vypredané.",
        ],
        "Modré kabáty sú vypredané.",
    ),
    AssessmentQuestion(
        "sk-v-a2-008",
        "vocabulary",
        "A2",
        "Kamarát ťa pozval na večeru. Chceš mu už teraz potvrdiť účasť. Čo mu napíšeš?",
        [
            "Ďakujem, určite prídem.",
            "Ďakujem, ešte ti dám vedieť.",
            "Škoda, tentoraz to nestihnem.",
            "Možno sa mi podarí prísť.",
        ],
        "Ďakujem, určite prídem.",
    ),
    AssessmentQuestion(
        "sk-r-a2-001",
        "reading",
        "A2",
        "Oznam na stanici: „Dnes vlaky do Martina odchádzajú z druhej koľaje "
        "namiesto štvrtej. Časy odchodov ostávajú rovnaké.“ "
        "Máš lístok do Martina na 15.10. Čo urobíš?",
        [
            "Pôjdem k druhej koľaji na pôvodný čas.",
            "Počkám pri štvrtej koľaji do 15.10.",
            "Pri druhej koľaji počkám na neskorší spoj.",
            "Pri štvrtej koľaji nastúpim do skoršieho vlaku.",
        ],
        "Pôjdem k druhej koľaji na pôvodný čas.",
    ),
    AssessmentQuestion(
        "sk-r-a2-002",
        "reading",
        "A2",
        "Pokyny z penziónu: „Izbu, prosím, uvoľnite do desiatej. Kufre vám na recepcii "
        "odložíme aj po odovzdaní kľúča, najdlhšie do šiestej večer.“ "
        "O jedenástej chceš ísť bez kufra na prehliadku mesta. Čo môžeš urobiť?",
        [
            "Nechať kufor v izbe do obeda.",
            "Odovzdať kľúč až po prehliadke.",
            "Prísť si po kufor o siedmej večer.",
            "Vziať si kufor z recepcie o piatej popoludní.",
        ],
        "Vziať si kufor z recepcie o piatej popoludní.",
    ),
    AssessmentQuestion(
        "sk-r-a2-003",
        "reading",
        "A2",
        "„V utorok robíme od siedmej do ôsmej len odbery krvi. Od ôsmej do desiatej "
        "prijímame pacientov bez objednania. Potom vyšetríme iba objednaných.“ "
        "Peter má kašeľ a nemá dohodnutý termín. Kedy môže prísť v utorok?",
        ["O 7.15.", "O 7.45.", "O 9.15.", "O 10.30."],
        "O 9.15.",
    ),
    AssessmentQuestion(
        "sk-r-a2-004",
        "reading",
        "A2",
        "„Mami, desiatu som si vzal, ale na stole som nechal zošit na matematiku. "
        "Otec mi ho cestou do práce prinesie pred školu. Nemusíš sem chodiť. Tomáš“ "
        "Prečo mama nemusí ísť do školy?",
        [
            "Tomáš už má zošit v taške.",
            "Zabudnutú vec prinesie otec.",
            "Matematika dnes nebude.",
            "Tomáš si po zošit príde domov.",
        ],
        "Zabudnutú vec prinesie otec.",
    ),
    AssessmentQuestion(
        "sk-r-a2-005",
        "reading",
        "A2",
        "„Na prízemí si vezmite číslo. Tlačivá sú na prvom poschodí pri schodoch. "
        "Vyplnenú žiadosť odovzdajte v miestnosti číslo 12 na druhom poschodí.“ "
        "Už máš číslo aj hotovú žiadosť. Kam pôjdeš teraz?",
        [
            "K automatu na prízemí.",
            "Ku schodom na prvom poschodí.",
            "Do miestnosti číslo 12 na prízemí.",
            "Do kancelárie na druhom poschodí.",
        ],
        "Do kancelárie na druhom poschodí.",
    ),
    AssessmentQuestion(
        "sk-r-a2-006",
        "reading",
        "A2",
        "„V predajni stojí batoh 35 eur. Na internete stojí 32 eur a za dopravu "
        "zaplatíš ďalších 5 eur.“ Kde zaplatíš za jeden batoh menej a o koľko?",
        [
            "V predajni o dve eurá.",
            "Na internete o dve eurá.",
            "V predajni o tri eurá.",
            "Na internete o tri eurá.",
        ],
        "V predajni o dve eurá.",
    ),
    AssessmentQuestion(
        "sk-r-a2-007",
        "reading",
        "A2",
        "Je 16.00. Lenka píše: „O hodinu prídem pred kino. Do začiatku filmu budeme "
        "mať ešte pol hodiny na kávu.“ Kedy sa podľa Lenky začne film?",
        ["O 16.30.", "O 17.30.", "O 17.00.", "O 18.00."],
        "O 17.30.",
    ),
    AssessmentQuestion(
        "sk-r-a2-008",
        "reading",
        "A2",
        "„V sobotu má celý deň pršať, preto opekačku presunieme na nedeľu. "
        "Miesto aj čas ostávajú: pri jazere o tretej. V sobotu večer môžeme ísť "
        "do kina. Kto má chuť?“ Čo sa v pláne opekačky zmenilo?",
        [
            "Bude večer namiesto popoludnia.",
            "Bude na inom mieste pri vode.",
            "Bude o deň neskôr.",
            "Namiesto nej bude iba kino.",
        ],
        "Bude o deň neskôr.",
    ),
]
