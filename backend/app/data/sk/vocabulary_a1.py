"""Slovak A1 vocabulary for seven everyday situations."""

from app.data._types import VocabularyEntry, VocabularySet

A1_SETS: list[VocabularySet] = [
    VocabularySet(
        "sk_first_contact_a1",
        "A1",
        "Pozdravy, mená a prvé slová",
        "a1-unit-1",
        [
            VocabularyEntry("ahoj", "phrase", "Pozdrav medzi kamarátmi.", "Ahoj, Zuzka!"),
            VocabularyEntry(
                "dobré ráno", "phrase", "Pozdrav na začiatku dňa.", "Dobré ráno, deti!"
            ),
            VocabularyEntry(
                "dobrý deň", "phrase", "Zdvorilý pozdrav cez deň.", "Dobrý deň, pani učiteľka!"
            ),
            VocabularyEntry(
                "dobrý večer", "phrase", "Pozdrav pri stretnutí večer.", "Dobrý večer, pán Novák!"
            ),
            VocabularyEntry("dobrú noc", "phrase", "Želanie pred spaním.", "Dobrú noc, pekné sny!"),
            VocabularyEntry(
                "dovidenia", "phrase", "Zdvorilý pozdrav pri odchode.", "Ďakujem a dovidenia!"
            ),
            VocabularyEntry(
                "teší ma", "phrase", "Milá odpoveď pri zoznámení.", "Teší ma, ja som Ivana."
            ),
            VocabularyEntry("áno", "phrase", "Kladná odpoveď.", "Áno, to som ja."),
            VocabularyEntry("nie", "phrase", "Záporná odpoveď.", "Nie, ďakujem."),
            VocabularyEntry(
                "prosím", "phrase", "Slovo pri zdvorilej žiadosti.", "Ešte raz, prosím."
            ),
            VocabularyEntry("ďakujem", "phrase", "Takto vyjadrím vďaku.", "Ďakujem za pomoc."),
            VocabularyEntry(
                "nech sa páči",
                "phrase",
                "Takto niekomu niečo ponúknem alebo podám.",
                "Nech sa páči, tu je pero.",
            ),
            VocabularyEntry("prepáčte", "phrase", "Zdvorilé ospravedlnenie.", "Prepáčte, meškám."),
            VocabularyEntry(
                "nič sa nestalo",
                "phrase",
                "Odpoveď na ospravedlnenie za malú chybu.",
                "To je v poriadku, nič sa nestalo.",
            ),
            VocabularyEntry(
                "meno", "noun", "Takto nás volajú, napríklad Anna.", "Moje meno je Roman."
            ),
            VocabularyEntry("priezvisko", "noun", "Rodinné meno.", "Moje priezvisko je Kováčová."),
            VocabularyEntry(
                "volať sa", "verb", "Mať určité meno.", "Ako sa voláš? Volám sa Michal."
            ),
            VocabularyEntry(
                "Slovensko",
                "noun",
                "Krajina v strednej Európe s hlavným mestom Bratislavou.",
                "Tu na mape je Slovensko.",
            ),
            VocabularyEntry("slovenčina", "noun", "Jazyk Slovákov.", "Slovenčina je krásny jazyk."),
            VocabularyEntry(
                "po slovensky",
                "phrase",
                "V jazyku, ktorým sa hovorí na Slovensku.",
                "Ako sa to povie po slovensky?",
            ),
            VocabularyEntry(
                "jazyk", "noun", "Slová a pravidlá, ktoré používame v reči.", "Aký je to jazyk?"
            ),
            VocabularyEntry("písmeno", "noun", "Znak v abecede.", "Prvé písmeno je veľké M."),
            VocabularyEntry(
                "slovo", "noun", "Časť vety, ktorá má význam.", "Čo znamená toto slovo?"
            ),
            VocabularyEntry(
                "hláskovať",
                "verb",
                "Hovoriť slovo po jednotlivých písmenách.",
                "Môžete mi hláskovať svoje meno?",
            ),
            VocabularyEntry(
                "písať", "verb", "Zaznamenávať slová písmenami.", "Ako sa píše Žilina?"
            ),
            VocabularyEntry(
                "rozumieť", "verb", "Vedieť, čo niekto hovorí.", "Rozumiem len trochu."
            ),
            VocabularyEntry("pomaly", "adverb", "Nie rýchlo.", "Hovorte pomaly, prosím."),
            VocabularyEntry("ešte raz", "phrase", "Znova, po druhý raz.", "Skúsme to ešte raz."),
        ],
    ),
    VocabularySet(
        "sk_people_a1",
        "A1",
        "Ľudia okolo mňa",
        "a1-unit-2",
        [
            VocabularyEntry("ja", "pronoun", "Osoba, ktorá práve hovorí.", "Ja som Filip."),
            VocabularyEntry("ty", "pronoun", "Jeden človek, ktorému tykáme.", "A ty si kto?"),
            VocabularyEntry(
                "on", "pronoun", "Muž alebo chlapec, o ktorom hovoríme.", "On je môj brat."
            ),
            VocabularyEntry(
                "ona", "pronoun", "Žena alebo dievča, o ktorom hovoríme.", "Ona je z Nitry."
            ),
            VocabularyEntry("my", "pronoun", "Ja a aspoň jeden ďalší človek.", "My sme tu."),
            VocabularyEntry(
                "vy",
                "pronoun",
                "Viac oslovených ľudí alebo jedna osoba, ktorej vykáme.",
                "Vy ste pani Horská?",
            ),
            VocabularyEntry(
                "byť", "verb", "Nachádzať sa niekde alebo mať nejakú vlastnosť.", "Som doma."
            ),
            VocabularyEntry(
                "rodina", "noun", "Blízki ľudia, napríklad rodičia a deti.", "Toto je naša rodina."
            ),
            VocabularyEntry("mama", "noun", "Žena, ktorej som synom alebo dcérou.", "Mama je tu."),
            VocabularyEntry("otec", "noun", "Muž, ktorého dieťaťom som.", "Otec je zo Žiliny."),
            VocabularyEntry("rodičia", "noun", "Mama a otec.", "Rodičia sú doma."),
            VocabularyEntry("dieťa", "noun", "Malý chlapec alebo malé dievča.", "Kto je to dieťa?"),
            VocabularyEntry("syn", "noun", "Chlapec vo vzťahu k rodičom.", "Toto je náš syn."),
            VocabularyEntry(
                "dcéra", "noun", "Dievča vo vzťahu k rodičom.", "Ich dcéra sa volá Ema."
            ),
            VocabularyEntry(
                "brat",
                "noun",
                "Chlapec alebo muž, ktorý má so mnou spoločného rodiča.",
                "Môj brat je študent.",
            ),
            VocabularyEntry(
                "sestra",
                "noun",
                "Dievča alebo žena, ktorá má so mnou spoločného rodiča.",
                "Toto je moja sestra Zora.",
            ),
            VocabularyEntry(
                "stará mama", "noun", "Mama môjho otca alebo mojej mamy.", "Stará mama je z Modry."
            ),
            VocabularyEntry(
                "starý otec",
                "noun",
                "Otec môjho otca alebo mojej mamy.",
                "Starý otec je na fotke.",
            ),
            VocabularyEntry(
                "kamarát",
                "noun",
                "Chlapec alebo muž, s ktorým rád trávim čas.",
                "Maroš je môj kamarát.",
            ),
            VocabularyEntry(
                "kamarátka",
                "noun",
                "Dievča alebo žena, s ktorou rád trávim čas.",
                "Moja kamarátka je z Prešova.",
            ),
            VocabularyEntry(
                "fotka", "noun", "Obrázok z fotoaparátu alebo telefónu.", "To je pekná fotka."
            ),
            VocabularyEntry("muž", "noun", "Dospelý človek mužského pohlavia.", "Kto je ten muž?"),
            VocabularyEntry(
                "žena", "noun", "Dospelá osoba ženského pohlavia.", "Tá žena je učiteľka."
            ),
            VocabularyEntry(
                "sused", "noun", "Muž, ktorý býva vedľa nás alebo blízko nás.", "To je náš sused."
            ),
            VocabularyEntry("kolega", "noun", "Muž, s ktorým pracujem.", "Martin je môj kolega."),
            VocabularyEntry(
                "študent", "noun", "Človek, ktorý študuje napríklad na univerzite.", "Som študent."
            ),
            VocabularyEntry(
                "učiteľka", "noun", "Žena, ktorá učí v škole.", "Naša učiteľka sa volá Dana."
            ),
            VocabularyEntry(
                "odkiaľ", "adverb", "Pýtame sa na pôvod alebo na začiatok cesty.", "Odkiaľ ste?"
            ),
        ],
    ),
    VocabularySet(
        "sk_home_a1",
        "A1",
        "Bývanie, veci a činnosti doma",
        "a1-unit-3",
        [
            VocabularyEntry("dom", "noun", "Budova, v ktorej bývajú ľudia.", "Toto je náš dom."),
            VocabularyEntry(
                "byt",
                "noun",
                "Časť domu s vlastným vchodom, kde býva napríklad jedna rodina.",
                "Náš byt je malý.",
            ),
            VocabularyEntry("izba", "noun", "Miestnosť v byte alebo dome.", "Toto je moja izba."),
            VocabularyEntry("kuchyňa", "noun", "Miestnosť, kde varíme.", "Kuchyňa je tu vľavo."),
            VocabularyEntry("kúpeľňa", "noun", "Miestnosť, kde sa umývame.", "Kde je kúpeľňa?"),
            VocabularyEntry("spálňa", "noun", "Izba určená na spanie.", "V spálni sú dve postele."),
            VocabularyEntry(
                "obývačka",
                "noun",
                "Izba, kde spolu oddychujeme a vítame návštevy.",
                "Obývačka je veľká.",
            ),
            VocabularyEntry("okno", "noun", "Cez jeho sklo vidíme von.", "Okno je otvorené."),
            VocabularyEntry(
                "dvere", "noun", "Otvárame ich, keď vchádzame do izby.", "Dvere sú zatvorené."
            ),
            VocabularyEntry(
                "stôl",
                "noun",
                "Kus nábytku s doskou, pri ktorom jeme alebo píšeme.",
                "V kuchyni je stôl.",
            ),
            VocabularyEntry(
                "stolička", "noun", "Sedíme na nej pri stole.", "Tu sú štyri stoličky."
            ),
            VocabularyEntry("posteľ", "noun", "Miesto na spanie.", "Táto posteľ je moja."),
            VocabularyEntry(
                "skriňa", "noun", "Nábytok s dverami, často na oblečenie.", "Skriňa je plná."
            ),
            VocabularyEntry("lampa", "noun", "Vec, ktorá nám dáva svetlo.", "Na stole je lampa."),
            VocabularyEntry(
                "kľúč", "noun", "Malý predmet na odomykanie dverí.", "Čí je tento kľúč?"
            ),
            VocabularyEntry(
                "taška", "noun", "Nosíme v nej veci do školy alebo na nákup.", "Je to tvoja taška?"
            ),
            VocabularyEntry(
                "kniha", "noun", "Listy s textom v spoločnom obale.", "Kniha je na stole."
            ),
            VocabularyEntry("pero", "noun", "Pomôcka na písanie atramentom.", "To je moje pero."),
            VocabularyEntry(
                "telefón", "noun", "Prístroj na volanie a posielanie správ.", "Telefón zvoní."
            ),
            VocabularyEntry(
                "počítač",
                "noun",
                "Prístroj, na ktorom píšeme alebo pracujeme s údajmi.",
                "Čí je to počítač?",
            ),
            VocabularyEntry("môj", "pronoun", "Patrí mne.", "Tento kľúč je môj a ten je tvoj."),
            VocabularyEntry("bývať", "verb", "Mať niekde svoj domov.", "Bývame v Trenčíne."),
            VocabularyEntry("mať", "verb", "Niečo vlastniť.", "Máme malý byt v Nitre."),
            VocabularyEntry("hľadať", "verb", "Snažiť sa niečo nájsť.", "Hľadám svoje okuliare."),
            VocabularyEntry("čítať", "verb", "Sledovať napísané slová a rozumieť im.", "Čítam si."),
            VocabularyEntry("variť", "verb", "Pripravovať teplé jedlo.", "Dnes varí otec."),
            VocabularyEntry(
                "upratovať", "verb", "Dávať veci na miesto a robiť poriadok.", "Spolu upratujeme."
            ),
            VocabularyEntry("spať", "verb", "Odpočívať tak, že nevnímame okolie.", "Deti už spia."),
        ],
    ),
    VocabularySet(
        "sk_daily_routine_a1",
        "A1",
        "Dni, čas a bežný program",
        "a1-unit-4",
        [
            VocabularyEntry(
                "pondelok", "noun", "Prvý deň týždňa po nedeli.", "V pondelok pracujem doma."
            ),
            VocabularyEntry(
                "utorok", "noun", "Deň medzi pondelkom a stredou.", "V utorok máme kurz."
            ),
            VocabularyEntry("streda", "noun", "Tretí deň týždňa.", "V stredu mám čas."),
            VocabularyEntry(
                "štvrtok", "noun", "Deň po strede a pred piatkom.", "Vo štvrtok začíname o ôsmej."
            ),
            VocabularyEntry("piatok", "noun", "Deň pred sobotou.", "Dnes je piatok."),
            VocabularyEntry("sobota", "noun", "Prvý deň víkendu.", "V sobotu spím dlho."),
            VocabularyEntry("nedeľa", "noun", "Posledný deň týždňa.", "V nedeľu sme doma."),
            VocabularyEntry("dnes", "adverb", "V tento deň.", "Dnes sa kurz začína o siedmej."),
            VocabularyEntry("zajtra", "adverb", "V deň po dnešku.", "Zajtra je voľno."),
            VocabularyEntry("teraz", "adverb", "V tejto chvíli.", "Teraz mám prestávku."),
            VocabularyEntry("ráno", "noun", "Prvá časť dňa po noci.", "Je krásne ráno."),
            VocabularyEntry("poludnie", "noun", "Čas okolo dvanástej cez deň.", "Je poludnie."),
            VocabularyEntry(
                "popoludní", "adverb", "Po obede a pred večerom.", "Prídem o tretej popoludní."
            ),
            VocabularyEntry("večer", "noun", "Časť dňa pred nocou.", "Máme pred sebou celý večer."),
            VocabularyEntry(
                "týždeň", "noun", "Sedem dní za sebou.", "Tento týždeň mám veľa práce."
            ),
            VocabularyEntry(
                "hodina", "noun", "Čas, ktorý má šesťdesiat minút.", "Cesta trvá dve hodiny."
            ),
            VocabularyEntry(
                "minúta", "noun", "Čas, ktorý má šesťdesiat sekúnd.", "Už len päť minút!"
            ),
            VocabularyEntry(
                "čas", "noun", "Chvíľa, ktorú môžeme niečomu venovať.", "Kedy máš čas?"
            ),
            VocabularyEntry(
                "číslo", "noun", "Údaj zapísaný číslicami, napríklad 25.", "Aké je tvoje číslo?"
            ),
            VocabularyEntry(
                "rozvrh", "noun", "Plán hodín na jednotlivé dni.", "Tu je rozvrh na tento týždeň."
            ),
            VocabularyEntry(
                "stretnutie", "noun", "Chvíľa, keď sa ľudia zídu.", "Stretnutie je o piatej."
            ),
            VocabularyEntry(
                "vstávať", "verb", "Dvíhať sa z postele po spánku.", "Vstávam o šiestej."
            ),
            VocabularyEntry("raňajkovať", "verb", "Jesť prvé jedlo dňa.", "Kedy raňajkuješ?"),
            VocabularyEntry(
                "pracovať", "verb", "Venovať sa úlohám v zamestnaní.", "Pracujete aj v sobotu?"
            ),
            VocabularyEntry(
                "učiť sa", "verb", "Získavať nové vedomosti a zručnosti.", "Učím sa po slovensky."
            ),
            VocabularyEntry(
                "začínať sa", "verb", "Vstupovať do prvej časti deja.", "Kedy sa začína film?"
            ),
            VocabularyEntry("končiť sa", "verb", "Prestávať trvať.", "Kurz sa končí o pol ôsmej."),
            VocabularyEntry(
                "meškať", "verb", "Prichádzať neskôr, ako treba.", "Autobus mešká desať minút."
            ),
        ],
    ),
    VocabularySet(
        "sk_food_shopping_a1",
        "A1",
        "Jedlo, nápoje a nákupy",
        "a1-unit-5",
        [
            VocabularyEntry(
                "chlieb", "noun", "Jedlo z múky a vody pečené v peci.", "Kupujem čerstvý chlieb."
            ),
            VocabularyEntry("rožok", "noun", "Malé podlhovasté pečivo.", "Prosím si dva rožky."),
            VocabularyEntry(
                "syr", "noun", "Potravina z mlieka, napríklad oštiepok.", "Mám rád ovčí syr."
            ),
            VocabularyEntry("mäso", "noun", "Časť zvieraťa, ktorú ľudia jedia.", "Nejem mäso."),
            VocabularyEntry(
                "polievka", "noun", "Tekuté jedlo, často na začiatku obeda.", "Dám si polievku."
            ),
            VocabularyEntry(
                "jablko", "noun", "Okrúhle ovocie, často červené alebo zelené.", "Chcem jablko."
            ),
            VocabularyEntry(
                "zemiak",
                "noun",
                "Hľuza, ktorá rastie v zemi a často sa varí ako príloha.",
                "Máte aj pečené zemiaky?",
            ),
            VocabularyEntry(
                "voda",
                "noun",
                "Číra tekutina, ktorú pijeme napríklad z vodovodu.",
                "Prosím si vodu.",
            ),
            VocabularyEntry("káva", "noun", "Tmavý nápoj z pražených zŕn.", "Ráno pijem kávu."),
            VocabularyEntry(
                "čaj",
                "noun",
                "Nápoj z lístkov, bylín alebo ovocia a horúcej vody.",
                "Dáte si čaj?",
            ),
            VocabularyEntry(
                "mlieko", "noun", "Biely nápoj napríklad od kravy.", "Do kávy si dávam mlieko."
            ),
            VocabularyEntry(
                "cukor",
                "noun",
                "Sladké kryštáliky, ktorými sladíme jedlo a nápoje.",
                "Cukor nechcem, ďakujem.",
            ),
            VocabularyEntry(
                "pohár", "noun", "Nádoba na pitie, často zo skla.", "Prosím si pohár vody."
            ),
            VocabularyEntry(
                "fľaša", "noun", "Nádoba na nápoje s úzkym hrdlom.", "Tá fľaša je prázdna."
            ),
            VocabularyEntry(
                "trh",
                "noun",
                "Miesto so stánkami, kde ľudia predávajú tovar.",
                "V sobotu ideme na trh.",
            ),
            VocabularyEntry(
                "obchod", "noun", "Miesto, kde kupujeme tovar.", "Obchod je ešte otvorený."
            ),
            VocabularyEntry(
                "kaviareň", "noun", "Miesto, kde si môžeme posedieť pri káve.", "Tu je kaviareň."
            ),
            VocabularyEntry("cena", "noun", "Suma, ktorú treba zaplatiť.", "Aká je cena za kilo?"),
            VocabularyEntry(
                "euro",
                "noun",
                "Mena na Slovensku a v mnohých ďalších krajinách Európy.",
                "Jeden čaj stojí dve eurá.",
            ),
            VocabularyEntry("cent", "noun", "Stotina eura.", "Rožok stojí dvadsať centov."),
            VocabularyEntry(
                "účet",
                "noun",
                "Prehľad jedál a nápojov s cenou, ktorú treba zaplatiť.",
                "Účet, prosím.",
            ),
            VocabularyEntry(
                "malý", "adjective", "Má menšiu veľkosť, ako je bežné.", "Dám si malý čaj."
            ),
            VocabularyEntry(
                "veľký", "adjective", "Má väčšiu veľkosť, ako je bežné.", "Chcem veľkú kávu."
            ),
            VocabularyEntry("studený", "adjective", "Má nízku teplotu.", "Tá voda je studená."),
            VocabularyEntry(
                "jesť", "verb", "Dávať si do úst jedlo a prehĺtať ho.", "Na obed jem polievku."
            ),
            VocabularyEntry("piť", "verb", "Prijímať ústami tekutinu.", "Čo piješ? Pijem vodu."),
            VocabularyEntry("stáť", "verb", "Mať určitú cenu.", "Koľko stojí kilo jabĺk?"),
            VocabularyEntry(
                "platiť", "verb", "Dávať peniaze za tovar alebo službu.", "Platím kartou."
            ),
        ],
    ),
    VocabularySet(
        "sk_city_transport_a1",
        "A1",
        "Mesto, cesta a doprava",
        "a1-unit-6",
        [
            VocabularyEntry(
                "mesto",
                "noun",
                "Väčšie sídlo s ulicami a množstvom budov.",
                "Košice sú veľké mesto.",
            ),
            VocabularyEntry("centrum", "noun", "Stredná časť mesta.", "Ako sa dostanem do centra?"),
            VocabularyEntry(
                "ulica", "noun", "Cesta v meste, pri ktorej stoja domy.", "Je to Dlhá ulica?"
            ),
            VocabularyEntry(
                "námestie",
                "noun",
                "Voľný priestor v meste medzi budovami.",
                "Ideme na Hlavné námestie.",
            ),
            VocabularyEntry(
                "park",
                "noun",
                "Miesto so stromami a chodníkmi na prechádzky.",
                "Za školou je park.",
            ),
            VocabularyEntry(
                "pošta", "noun", "Miesto, kde posielame listy a balíky.", "Hľadám poštu."
            ),
            VocabularyEntry(
                "most",
                "noun",
                "Stavba, po ktorej prejdeme napríklad ponad rieku.",
                "Vidíte ten most cez Dunaj?",
            ),
            VocabularyEntry(
                "stanica",
                "noun",
                "Miesto, odkiaľ odchádzajú napríklad vlaky.",
                "Čakám na stanici.",
            ),
            VocabularyEntry(
                "zastávka",
                "noun",
                "Miesto, kde ľudia nastupujú do autobusu alebo električky.",
                "Kde je najbližšia zastávka?",
            ),
            VocabularyEntry(
                "vlak",
                "noun",
                "Dopravný prostriedok na železnici, často s viacerými vozňami.",
                "Vlak do Popradu ide o deviatej.",
            ),
            VocabularyEntry(
                "autobus",
                "noun",
                "Veľké vozidlo, ktoré vozí ľudí po cestách.",
                "Tento autobus ide do mesta.",
            ),
            VocabularyEntry(
                "električka",
                "noun",
                "Mestské vozidlo na elektrický pohon, ktoré jazdí po koľajniciach.",
                "Na stanicu ide električka.",
            ),
            VocabularyEntry(
                "lístok", "noun", "Doklad, s ktorým môžeme cestovať.", "Mám lístok do Trnavy."
            ),
            VocabularyEntry(
                "mapa",
                "noun",
                "Obrázok, ktorý ukazuje polohu miest a ciest.",
                "Na mape vidím dve stanice.",
            ),
            VocabularyEntry("tu", "adverb", "Na tomto mieste.", "Tu je vchod."),
            VocabularyEntry("tam", "adverb", "Na inom mieste, ďalej od nás.", "Vidíš tam park?"),
            VocabularyEntry("rovno", "adverb", "Priamo pred seba, bez odbočenia.", "Choďte rovno."),
            VocabularyEntry("vľavo", "adverb", "Na ľavej strane.", "Pošta je vľavo."),
            VocabularyEntry("vpravo", "adverb", "Na pravej strane.", "Vpravo je obchod."),
            VocabularyEntry("doľava", "adverb", "Na ľavú stranu.", "Tu odbočte doľava."),
            VocabularyEntry("doprava", "adverb", "Na pravú stranu.", "Na rohu odboč doprava."),
            VocabularyEntry("doma", "adverb", "Tam, kde bývam.", "Dnes som doma."),
            VocabularyEntry("domov", "adverb", "Na miesto, kde bývam.", "Večer idem domov."),
            VocabularyEntry(
                "pešo", "adverb", "Po vlastných nohách.", "Ideme pešo alebo autobusom?"
            ),
            VocabularyEntry(
                "ísť", "verb", "Pohybovať sa z miesta na miesto.", "Kam ideš? Idem na poštu."
            ),
            VocabularyEntry(
                "čakať",
                "verb",
                "Zostať niekde, kým niekto alebo niečo príde.",
                "Čakám na električku.",
            ),
            VocabularyEntry(
                "nastúpiť", "verb", "Vojsť do vozidla na začiatku cesty.", "Kde mám nastúpiť?"
            ),
            VocabularyEntry(
                "vystúpiť", "verb", "Vyjsť z vozidla na konci cesty.", "Mám vystúpiť už tu?"
            ),
        ],
    ),
    VocabularySet(
        "sk_help_health_a1",
        "A1",
        "Telo, zdravie a pomoc",
        "a1-unit-7",
        [
            VocabularyEntry(
                "hlava", "noun", "Horná časť tela, na ktorej je tvár.", "Bolí ma hlava."
            ),
            VocabularyEntry("oko", "noun", "Časť tela, ktorou vidíme.", "Ľavé oko mám červené."),
            VocabularyEntry("ucho", "noun", "Časť tela, ktorou počujeme.", "Bolí ma pravé ucho."),
            VocabularyEntry(
                "zub", "noun", "Tvrdá časť v ústach, ktorou hryzieme.", "Bolí ma jeden zub."
            ),
            VocabularyEntry(
                "brucho",
                "noun",
                "Predná časť tela medzi hrudníkom a nohami.",
                "Po jedle ma bolí brucho.",
            ),
            VocabularyEntry(
                "ruka", "noun", "Časť tela, ktorou držíme veci.", "Nemôžem hýbať rukou."
            ),
            VocabularyEntry(
                "noha",
                "noun",
                "Časť tela, ktorú používame pri chôdzi a behu.",
                "Po ceste ma bolia nohy.",
            ),
            VocabularyEntry(
                "lekár", "noun", "Človek, ktorý vyšetruje a lieči chorých.", "Je tu lekár?"
            ),
            VocabularyEntry(
                "lekáreň", "noun", "Miesto, kde kupujeme lieky.", "Kde je najbližšia lekáreň?"
            ),
            VocabularyEntry(
                "nemocnica",
                "noun",
                "Budova, kde sa pacienti liečia aj cez noc.",
                "Tento autobus ide k nemocnici.",
            ),
            VocabularyEntry(
                "sanitka",
                "noun",
                "Vozidlo na prevoz chorých alebo zranených ľudí.",
                "Zavolajte sanitku, prosím!",
            ),
            VocabularyEntry(
                "liek", "noun", "Prípravok proti chorobe či bolesti.", "Potrebujem liek na kašeľ."
            ),
            VocabularyEntry(
                "horúčka", "noun", "Vysoká telesná teplota pri chorobe.", "Mám horúčku."
            ),
            VocabularyEntry(
                "kašeľ",
                "noun",
                "Prudké vytláčanie vzduchu z pľúc, často pri chorobe.",
                "Mám suchý kašeľ.",
            ),
            VocabularyEntry(
                "pomoc",
                "noun",
                "To, čo urobíme pre človeka v ťažkej situácii.",
                "Ďakujem vám za pomoc.",
            ),
            VocabularyEntry("hladný", "adjective", "Potrebuje sa najesť.", "Som hladný."),
            VocabularyEntry(
                "smädný", "adjective", "Potrebuje sa napiť.", "Som smädná, prosím si vodu."
            ),
            VocabularyEntry(
                "unavený", "adjective", "Má málo síl a potrebuje oddych.", "Po práci som unavená."
            ),
            VocabularyEntry("chorý", "adjective", "Nie je zdravý.", "Syn je chorý a zostáva doma."),
            VocabularyEntry(
                "je mi zima", "phrase", "Cítim chlad.", "Je mi zima, kde je môj sveter?"
            ),
            VocabularyEntry(
                "je mi zle", "phrase", "Necítim sa dobre.", "Je mi zle, potrebujem si sadnúť."
            ),
            VocabularyEntry("bolieť", "verb", "Vyvolávať nepríjemný pocit v tele.", "Čo ťa bolí?"),
            VocabularyEntry("chcieť", "verb", "Želať si niečo.", "Chcem ísť domov."),
            VocabularyEntry(
                "môcť", "verb", "Mať možnosť alebo dovolenie niečo urobiť.", "Môžem vojsť?"
            ),
            VocabularyEntry(
                "musieť", "verb", "Mať povinnosť niečo urobiť.", "Musím ísť k lekárovi."
            ),
            VocabularyEntry(
                "potrebovať", "verb", "Bez niečoho sa nezaobísť.", "Potrebujem čistú vodu."
            ),
            VocabularyEntry(
                "pomôcť", "verb", "Urobiť niečo, čo druhému uľahčí situáciu.", "Môžem vám pomôcť?"
            ),
            VocabularyEntry(
                "zavolať", "verb", "Spojiť sa s niekým telefonicky.", "Môžete zavolať lekára?"
            ),
        ],
    ),
]
