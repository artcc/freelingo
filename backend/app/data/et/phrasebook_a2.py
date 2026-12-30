"""Estonian A2 phrases for seven everyday situations."""

from app.data._types import PhrasebookCategory, PhrasebookEntry

A2_CATEGORIES: list[PhrasebookCategory] = [
    PhrasebookCategory(
        "et-train-journey-a2",
        "A2",
        "Jaamas ja rongis",
        "🚆",
        [
            PhrasebookEntry(
                "Palun üks täispilet ja üks sooduspilet Tartusse.",
                "Ostad kassast piletid endale ja koolilapsele.",
                "neutral",
                "a2-unit-1",
            ),
            PhrasebookEntry(
                "Kas see rong peatub ka Jõgeval?",
                "Kontrollid enne sõitu, kas saad õiges kohas maha tulla.",
                "neutral",
                "a2-unit-1",
            ),
            PhrasebookEntry(
                "Vabandage, kust väljub järgmine rong Tallinna?",
                "Küsid jaama töötajalt teed õige rongi juurde.",
                "formal",
                "a2-unit-1",
            ),
            PhrasebookEntry(
                "Olen juba jaamas. Kas sa oled veel ootesaalis?",
                "Otsid enne rongi väljumist oma sõpra.",
                "informal",
                "a2-unit-1",
            ),
            PhrasebookEntry(
                "Vabandage, kas see koht teie kõrval on vaba?",
                "Küsid teiselt reisijalt enne istumist luba.",
                "formal",
                "a2-unit-1",
            ),
            PhrasebookEntry(
                "Tulen rongist maha Elvas, mitte Tartus.",
                "Täpsustad sõbrale, millisesse jaama sulle vastu tulla.",
                "informal",
                "a2-unit-1",
            ),
        ],
    ),
    PhrasebookCategory(
        "et-market-stalls-a2",
        "A2",
        "Taluturul leti ääres",
        "🍓",
        [
            PhrasebookEntry(
                "Kas need maasikad on teie oma talust?",
                "Küsid müüjalt, kus marjad kasvasid.",
                "formal",
                "a2-unit-2",
            ),
            PhrasebookEntry(
                "Kas see hind on kilo või karbi kohta?",
                "Hinnasildil on summa, aga kogust pole näha.",
                "neutral",
                "a2-unit-2",
            ),
            PhrasebookEntry(
                "Palun mulle pool kilo neid väiksemaid tomateid.",
                "Valid mitme tomatisordi hulgast ühe ja ütled koguse.",
                "neutral",
                "a2-unit-2",
            ),
            PhrasebookEntry(
                "Kas ma võin enne ostmist natuke juustu maitsta?",
                "Tahad enne valiku tegemist proovida tundmatut juustu.",
                "neutral",
                "a2-unit-2",
            ),
            PhrasebookEntry(
                "Mul on oma kott kaasas, aitäh.",
                "Müüja pakub sulle ostude jaoks kilekotti.",
                "neutral",
                "a2-unit-2",
            ),
            PhrasebookEntry(
                "Ma lähen veel kalaleti juurde. Mida ma sulle toon?",
                "Küsid kaaslaselt, kas ta soovib turult veel midagi.",
                "informal",
                "a2-unit-2",
            ),
        ],
    ),
    PhrasebookCategory(
        "et-weekend-away-a2",
        "A2",
        "Jutud nädalavahetusest maal",
        "🏡",
        [
            PhrasebookEntry(
                "Kuidas teil maal läks? Kas ilm oli ilus?",
                "Küsid sõbralt tema pere nädalavahetuse kohta.",
                "informal",
                "a2-unit-3",
            ),
            PhrasebookEntry(
                "Jõudsime reede õhtul kohale alles pimedas.",
                "Räägid, millal teie sõit lõppes.",
                "neutral",
                "a2-unit-3",
            ),
            PhrasebookEntry(
                "Hommikul korjasime marju ja pärast lõunat käisime ujumas.",
                "Räägid sõbrale, mida te ilusa ilmaga maal tegite.",
                "neutral",
                "a2-unit-3",
            ),
            PhrasebookEntry(
                "Tahtsin muru niita, aga siis hakkas vihma sadama.",
                "Selgitad pererahvale, miks jäi üks töö tegemata.",
                "neutral",
                "a2-unit-3",
            ),
            PhrasebookEntry(
                "Ei, me ei käinudki saunas. Jõudsime järve äärest liiga hilja tagasi.",
                "Vastad sõbra küsimusele õhtuste plaanide kohta.",
                "informal",
                "a2-unit-3",
            ),
            PhrasebookEntry(
                "Aitäh, et meid külla kutsusite! Meil oli teie juures väga tore.",
                "Tänad võõrustajaid pärast külaskäiku.",
                "neutral",
                "a2-unit-3",
            ),
        ],
    ),
    PhrasebookCategory(
        "et-doctors-visit-a2",
        "A2",
        "Pereõe ja arstiga rääkimine",
        "🩺",
        [
            PhrasebookEntry(
                "Tere! Soovin perearsti juurde aega broneerida.",
                "Helistad perearstikeskusse ja ütled kõne põhjuse.",
                "formal",
                "a2-unit-4",
            ),
            PhrasebookEntry(
                "Mul hakkas eile kurk valutama ja öösel tõusis palavik.",
                "Kirjeldad pereõele, millal haigusnähud tekkisid.",
                "neutral",
                "a2-unit-4",
            ),
            PhrasebookEntry(
                "Mul käib püsti tõustes pea ringi.",
                "Selgitad arstile, millal tunned peapööritust.",
                "neutral",
                "a2-unit-4",
            ),
            PhrasebookEntry(
                "Kas saan tulla pärast kolme? Enne seda olen tööl.",
                "Pakutud vastuvõtuaeg ei sobi ja otsid hilisemat aega.",
                "neutral",
                "a2-unit-4",
            ),
            PhrasebookEntry(
                "Kas ma pean enne vereproovi andmist söömata olema?",
                "Kontrollid, kuidas hommikuseks uuringuks valmistuda.",
                "neutral",
                "a2-unit-4",
            ),
            PhrasebookEntry(
                "Palun öelge veel kord, kui tihti ma seda ravimit võtma pean.",
                "Palud arstil ravimi võtmise juhiseid korrata.",
                "formal",
                "a2-unit-4",
            ),
        ],
    ),
    PhrasebookCategory(
        "et-parcel-locker-a2",
        "A2",
        "Pakiautomaadi kasutamine ja abi küsimine",
        "📦",
        [
            PhrasebookEntry(
                "Kui palju maksab paki saatmine otse koju?",
                "Enne tellimist uurid kullerteenuse hinda.",
                "neutral",
                "a2-unit-5",
            ),
            PhrasebookEntry(
                "Ma alles pakin kingitust. Millisesse pakiautomaati ma selle saadan?",
                "Küsid sõbralt enne paki saatmist õiget sihtkohta.",
                "informal",
                "a2-unit-5",
            ),
            PhrasebookEntry(
                "Panin paki teele ja saatsin sulle jälgimisnumbri.",
                "Annad sõbrale teada, et saadetis on juba teel.",
                "informal",
                "a2-unit-5",
            ),
            PhrasebookEntry(
                "Sain saabumisteate, aga sõnumis ei olnud uksekoodi.",
                "Selgitad klienditeenindajale, miks sa pakki kätte ei saa.",
                "neutral",
                "a2-unit-5",
            ),
            PhrasebookEntry(
                "Sisestasin koodi kaks korda, aga kapi uks ei avanenud.",
                "Kirjeldad telefoni teel pakiautomaadi juures tekkinud tõrget.",
                "neutral",
                "a2-unit-5",
            ),
            PhrasebookEntry(
                "Kas saate mu paki hoiuaega paari päeva võrra pikendada?",
                "Oled reisil ja ei jõua pakile õigel ajal järele.",
                "formal",
                "a2-unit-5",
            ),
        ],
    ),
    PhrasebookCategory(
        "et-library-visit-a2",
        "A2",
        "Raamatukogus abi küsimine ja juhiste andmine",
        "📚",
        [
            PhrasebookEntry(
                "Palun aidake mul lugejaks registreeruda.",
                "Pöördud esimest korda laenutusleti töötaja poole.",
                "formal",
                "a2-unit-6",
            ),
            PhrasebookEntry(
                "Ma ei mäleta pealkirja. Kuidas ma saan autori järgi otsida?",
                "Küsid abi raamatu leidmiseks e-kataloogist.",
                "neutral",
                "a2-unit-6",
            ),
            PhrasebookEntry(
                "Kui kõik eksemplarid on väljas, pange mind palun järjekorda.",
                "Tahad saada raamatut siis, kui mõni lugeja selle tagastab.",
                "formal",
                "a2-unit-6",
            ),
            PhrasebookEntry(
                "Kas seda ajakirja võib koju kaasa võtta või ainult siin lugeda?",
                "Kontrollid enne lahkumist ajakirja laenutamise reegleid.",
                "neutral",
                "a2-unit-6",
            ),
            PhrasebookEntry(
                "Ära unusta raamatut homme tagasi viia.",
                "Tuletad sõbrale meelde, et laenutähtaeg saab läbi.",
                "informal",
                "a2-unit-6",
            ),
            PhrasebookEntry(
                "Kui raamatukogu on kinni, pane raamat ukse kõrval olevasse kasti.",
                "Õpetad kaaslasele, kuidas raamat pärast sulgemist tagastada.",
                "informal",
                "a2-unit-6",
            ),
        ],
    ),
    PhrasebookCategory(
        "et-island-holiday-a2",
        "A2",
        "Ühise saarereisi plaanimine",
        "⛴️",
        [
            PhrasebookEntry(
                "Mis sa arvad, kas läheme nädalavahetusel Hiiumaale?",
                "Pakud sõbrale välja ühise reisi.",
                "informal",
                "a2-unit-7",
            ),
            PhrasebookEntry(
                "Mulle sobib laupäeva hommik paremini kui reede õhtu.",
                "Valid kahe pakutud väljumisaja vahel.",
                "neutral",
                "a2-unit-7",
            ),
            PhrasebookEntry(
                "Saame pool tundi enne praami väljumist sadama kohvikus kokku.",
                "Lepid kaaslastega kokku kohtumisaja ja -koha.",
                "neutral",
                "a2-unit-7",
            ),
            PhrasebookEntry(
                "Millisel toal on kõige parem vaade merele?",
                "Küsid külalistemajast enne toa valimist lisateavet.",
                "neutral",
                "a2-unit-7",
            ),
            PhrasebookEntry(
                "Mina ostan praamipiletid. Kas sina saad öömaja broneerida?",
                "Jagad sõbraga reisi ettevalmistusi.",
                "informal",
                "a2-unit-7",
            ),
            PhrasebookEntry(
                "Kui tuul on liiga tugev, lükkame sõidu nädala võrra edasi.",
                "Selgitad teistele, mida teete halva ilma korral.",
                "neutral",
                "a2-unit-7",
            ),
        ],
    ),
]
