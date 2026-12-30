"""Slovak A2 phrases for seven everyday situations."""

from app.data._types import PhrasebookCategory, PhrasebookEntry

A2_CATEGORIES: list[PhrasebookCategory] = [
    PhrasebookCategory(
        "sk-changing-trains-a2",
        "A2",
        "Na stanici a vo vlaku",
        "🚆",
        [
            PhrasebookEntry(
                "Prosím si jeden spiatočný lístok do Trenčína aj s miestenkou.",
                "Pri pokladnici si kupuješ lístok a chceš mať isté miesto na sedenie.",
                "neutral",
                "a2-unit-1",
            ),
            PhrasebookEntry(
                "Máte aj priamy spoj alebo musím prestúpiť?",
                "Pri hľadaní spojenia dávaš prednosť ceste bez prestupu.",
                "formal",
                "a2-unit-1",
            ),
            PhrasebookEntry(
                "Z ktorého nástupišťa odchádza rýchlik do Žiliny?",
                "Na tabuli ešte nie je číslo nástupišťa.",
                "neutral",
                "a2-unit-1",
            ),
            PhrasebookEntry(
                "Prepáčte, sedíte na mojom mieste. Mám miestenku na číslo dvanásť.",
                "Vo vozni je tvoje miesto obsadené a ukazuješ svoj doklad.",
                "formal",
                "a2-unit-1",
            ),
            PhrasebookEntry(
                "V Trnave máme na prestup len päť minút. Stíhame to?",
                "S kamarátkou kontrolujete čas na cestu k ďalšiemu vlaku.",
                "informal",
                "a2-unit-1",
            ),
            PhrasebookEntry(
                "Už som vo vlaku, ale meškáme dvadsať minút.",
                "Dávaš vedieť človeku, ktorý ťa čaká na stanici.",
                "neutral",
                "a2-unit-1",
            ),
        ],
    ),
    PhrasebookCategory(
        "sk-overnight-stay-a2",
        "A2",
        "V penzióne a po návrate z výletu",
        "🛎️",
        [
            PhrasebookEntry(
                "Dobrý večer, rezervovali sme si izbu na meno Kováč.",
                "Na recepcii pri príchode oznamuješ meno hosťa.",
                "formal",
                "a2-unit-2",
            ),
            PhrasebookEntry(
                "Sú raňajky v cene alebo sa platia zvlášť?",
                "Pred zaplatením pobytu si overuješ cenu jedla.",
                "neutral",
                "a2-unit-2",
            ),
            PhrasebookEntry(
                "Môžeme si u vás nechať batožinu až do večera?",
                "Izbu už odovzdávate, ale vlak odchádza až večer.",
                "formal",
                "a2-unit-2",
            ),
            PhrasebookEntry(
                "V izbe sme nechali nabíjačku. Našli ste ju?",
                "Po odchode z penziónu telefonuješ na recepciu.",
                "formal",
                "a2-unit-2",
            ),
            PhrasebookEntry(
                "Ako bolo v Tatrách? Išli ste aj lanovkou?",
                "Pýtaš sa kamarátky na rodinný výlet.",
                "informal",
                "a2-unit-2",
            ),
            PhrasebookEntry(
                "Do múzea sme už nešli, ale hrad sme si pozreli.",
                "Po návrate hovoríš, čo ste na výlete stihli.",
                "neutral",
                "a2-unit-2",
            ),
        ],
    ),
    PhrasebookCategory(
        "sk-medical-visit-a2",
        "A2",
        "U lekárky a pri výbere liekov",
        "🩺",
        [
            PhrasebookEntry(
                "Dobrý deň, som objednaná na odber krvi na ôsmu.",
                "Pri príchode do ambulancie oznamuješ sestričke čas a dôvod návštevy.",
                "formal",
                "a2-unit-3",
            ),
            PhrasebookEntry(
                "Mám ísť najprv k vám alebo rovno k lekárke?",
                "Pri dverách si overuješ u sestričky ďalší krok.",
                "formal",
                "a2-unit-3",
            ),
            PhrasebookEntry(
                "Od pondelka ma bolí hrdlo a včera som mal aj zimnicu.",
                "Pri vyšetrení opisuješ, kedy sa začali jednotlivé ťažkosti.",
                "neutral",
                "a2-unit-3",
            ),
            PhrasebookEntry(
                "Včera jej bolo zle, ale dnes už normálne raňajkovala.",
                "Lekárke vysvetľuješ, ako sa zmenil stav dcéry.",
                "neutral",
                "a2-unit-3",
            ),
            PhrasebookEntry(
                "Máte niečo na suchý kašeľ aj bez receptu?",
                "V lekárni hľadáš voľne dostupný prípravok.",
                "formal",
                "a2-unit-3",
            ),
            PhrasebookEntry(
                "Koľko kvapiek mám užiť naraz a ako často?",
                "Pri preberaní lieku si overuješ dávku a čas užívania.",
                "neutral",
                "a2-unit-3",
            ),
        ],
    ),
    PhrasebookCategory(
        "sk-getting-ready-a2",
        "A2",
        "Chystáme sa do práce a do školy",
        "⏰",
        [
            PhrasebookEntry(
                "Už si hore? O pol hodiny nám ide autobus.",
                "Ráno kontroluješ, či sa súrodenec zobudil.",
                "informal",
                "a2-unit-4",
            ),
            PhrasebookEntry(
                "Ešte som v kúpeľni, práve si čistím zuby.",
                "Niekto doma čaká, kým bude kúpeľňa voľná.",
                "informal",
                "a2-unit-4",
            ),
            PhrasebookEntry(
                "Kde si si včera nechal okuliare?",
                "Pred odchodom pomáhaš bratovi s hľadaním okuliarov.",
                "informal",
                "a2-unit-4",
            ),
            PhrasebookEntry(
                "Desiatu máš v taške, dala som ti tam aj vodu.",
                "Dieťa už stojí pri dverách a hľadá jedlo do školy.",
                "informal",
                "a2-unit-4",
            ),
            PhrasebookEntry(
                "Už som oblečený, len si ešte obujem topánky.",
                "Kamarát ťa čaká pred domom a pýta sa, či si pripravený.",
                "informal",
                "a2-unit-4",
            ),
            PhrasebookEntry(
                "Prepáčte, že meškám. Ráno som zaspala a potom mi ušiel autobus.",
                "Po neskorom príchode sa ospravedlňuješ vedúcej.",
                "formal",
                "a2-unit-4",
            ),
        ],
    ),
    PhrasebookCategory(
        "sk-counter-a2",
        "A2",
        "Pri priehradke na úrade a na pošte",
        "✉️",
        [
            PhrasebookEntry(
                "Musím si vziať poradové číslo aj na prevzatie dokladu?",
                "Pri vchode zisťuješ, kam ísť po hotový preukaz.",
                "neutral",
                "a2-unit-5",
            ),
            PhrasebookEntry(
                "Ukážte mi, prosím, kam mám napísať adresu trvalého pobytu.",
                "Na tlačive je viac miest na adresu a žiadaš o pomoc.",
                "formal",
                "a2-unit-5",
            ),
            PhrasebookEntry(
                "Poslednú kolónku nevypĺňajte, prosím. Tá je pre nás.",
                "Ako pracovník úradu vysvetľuješ, ktorá časť zostane prázdna.",
                "formal",
                "a2-unit-5",
            ),
            PhrasebookEntry(
                "Nezabudni priložiť kópiu a dolu sa podpíš.",
                "Kamarát sa chystá podať žiadosť a kontrolujete prílohy.",
                "informal",
                "a2-unit-5",
            ),
            PhrasebookEntry(
                "Tento list, prosím, doporučene a ten druhý obyčajne.",
                "Na pošte posielaš dve obálky rôznym spôsobom.",
                "neutral",
                "a2-unit-5",
            ),
            PhrasebookEntry(
                "Môžete mi, prosím, povedať, dokedy si môžem vyzdvihnúť balík?",
                "Telefonicky si overuješ posledný deň na prevzatie zásielky.",
                "formal",
                "a2-unit-5",
            ),
        ],
    ),
    PhrasebookCategory(
        "sk-trying-on-a2",
        "A2",
        "Skúšanie oblečenia a obuvi",
        "👟",
        [
            PhrasebookEntry(
                "Máte tieto topánky aj o číslo väčšie?",
                "Po vyskúšaní pýtaš od predavača ďalšiu veľkosť.",
                "formal",
                "a2-unit-6",
            ),
            PhrasebookEntry(
                "Pravá topánka mi sedí, ale ľavá ma trochu tlačí.",
                "Pri skúšaní vysvetľuješ, v čom je problém.",
                "neutral",
                "a2-unit-6",
            ),
            PhrasebookEntry(
                "Ktorá bunda je teplejšia, táto alebo tá vo výklade?",
                "Hľadáš oblečenie na zimu a porovnávaš dva modely.",
                "neutral",
                "a2-unit-6",
            ),
            PhrasebookEntry(
                "V ktorých sa ti chodí najlepšie?",
                "Kamarátka skúša už tretí pár tenisiek.",
                "informal",
                "a2-unit-6",
            ),
            PhrasebookEntry(
                "Je to už cena po zľave?",
                "Na cenovke vidíš iba jednu sumu, hoci je výpredaj.",
                "neutral",
                "a2-unit-6",
            ),
            PhrasebookEntry(
                "Sveter je mi malý. Môžem ho vymeniť za väčší?",
                "V obchode sa pýtaš na výmenu darčeka.",
                "neutral",
                "a2-unit-6",
            ),
        ],
    ),
    PhrasebookCategory(
        "sk-weekend-invitation-a2",
        "A2",
        "Pozvanie na víkend a zmena programu",
        "🎟️",
        [
            PhrasebookEntry(
                "V sobotu pôjdeme na jarmok. Nepridáš sa?",
                "Pozývaš kamaráta na spoločný výlet.",
                "informal",
                "a2-unit-7",
            ),
            PhrasebookEntry(
                "Rada prídem. Mám niečo priniesť?",
                "Prijímaš pozvanie na opekačku a ponúkaš pomoc.",
                "neutral",
                "a2-unit-7",
            ),
            PhrasebookEntry(
                "Vďaka za pozvanie, ale v piatok budem pracovať až do večera.",
                "Odmietaš pozvanie na popoludnie a vysvetľuješ dôvod.",
                "informal",
                "a2-unit-7",
            ),
            PhrasebookEntry(
                "Vyhovuje vám viac sobota ráno alebo nedeľa po obede?",
                "Ponúkaš známym dva termíny stretnutia.",
                "neutral",
                "a2-unit-7",
            ),
            PhrasebookEntry(
                "Lístky kúpim ja. Vyzdvihneš ma potom na stanici?",
                "S kamarátom si delíte úlohy pred cestou na koncert.",
                "informal",
                "a2-unit-7",
            ),
            PhrasebookEntry(
                "Premietanie presunuli na ôsmu. Stretneme sa o štvrť na osem?",
                "Po zmene začiatku filmu navrhuješ nový čas stretnutia.",
                "neutral",
                "a2-unit-7",
            ),
        ],
    ),
]
