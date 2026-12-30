"""Estonian B1 phrases for interviews, activities and everyday arrangements."""

from app.data._types import PhrasebookCategory, PhrasebookEntry

B1_CATEGORIES: list[PhrasebookCategory] = [
    PhrasebookCategory(
        "et-job-interview-b1",
        "B1",
        "Töövestlusel oma kogemustest rääkimine",
        "💼",
        [
            PhrasebookEntry(
                "Olen seni töötanud peamiselt väikestes pereettevõtetes.",
                "Teed vestluse alguses oma töökogemusest lühikese kokkuvõtte.",
                "neutral",
                "b1-unit-1",
            ),
            PhrasebookEntry(
                "Viimases töökohas vastutasin tellimuste eest alates esimesest kõnest kuni tarneni.",
                "Kirjeldad, milline osa tööst oli sinu korraldada.",
                "neutral",
                "b1-unit-1",
            ),
            PhrasebookEntry(
                "Seda programmi pole ma veel kasutanud, aga kahe sarnasega olen tuttav.",
                "Selgitad, kui hästi sa tööks vajalikku tarkvara tunned.",
                "neutral",
                "b1-unit-1",
            ),
            PhrasebookEntry(
                "Kas toon mõne näite oma senisest tööst?",
                "Pakud vestluse juhile võimalust mõne ülesande kohta rohkem kuulda.",
                "formal",
                "b1-unit-1",
            ),
            PhrasebookEntry(
                "Kui kaks kolleegi korraga haigeks jäid, tegin töögraafiku ümber.",
                "Tood näite olukorrast, kus pidid kiiresti uue lahenduse leidma.",
                "neutral",
                "b1-unit-1",
            ),
            PhrasebookEntry(
                "Millal annate teada, kes pääseb järgmisse vooru?",
                "Uurid töövestluse lõpus, millal vastust oodata.",
                "formal",
                "b1-unit-1",
            ),
        ],
    ),
    PhrasebookCategory(
        "et-museum-shift-b1",
        "B1",
        "Muuseumis tööpäeva alustamine",
        "🏛️",
        [
            PhrasebookEntry(
                "Olen täna esimest korda saalivalvurina tööl. Kust ma võtme saan?",
                "Tutvustad end kolleegile ja küsid, kuidas saali pääseda.",
                "neutral",
                "b1-unit-2",
            ),
            PhrasebookEntry(
                "Mis ajaks peavad töölehed valmis olema?",
                "Täpsustad enne koolirühma saabumist ülesande tähtaega.",
                "neutral",
                "b1-unit-2",
            ),
            PhrasebookEntry(
                "Palun näidake kassas ka õpilaspiletit, siis saate soodustust.",
                "Selgitad külastajale, kuidas osta odavam pilet.",
                "formal",
                "b1-unit-2",
            ),
            PhrasebookEntry(
                "Minge otse trepini ja pöörake seal vasakule.",
                "Juhatad külalise esikust riidehoiu poole.",
                "formal",
                "b1-unit-2",
            ),
            PhrasebookEntry(
                "Ringkäik kestab poole kolmeni, pärast seda on teil aega ise ringi vaadata.",
                "Annad rühmale teada, millal lõpeb ühine programm.",
                "neutral",
                "b1-unit-2",
            ),
            PhrasebookEntry(
                "Kas jääd korraks minu asemele? Ma saadan lapsed bussini.",
                "Palud tuttavat kolleegi mõneks minutiks saali valvama.",
                "informal",
                "b1-unit-2",
            ),
        ],
    ),
    PhrasebookCategory(
        "et-canoe-rental-b1",
        "B1",
        "Kanuu laenutamine ja jõele minek",
        "🛶",
        [
            PhrasebookEntry(
                "Meid on viis. Kas saame ühe kahe- ja ühe kolmekohalise kanuu?",
                "Uurid laenutuses, kuidas kogu seltskond paatidesse mahuks.",
                "neutral",
                "b1-unit-3",
            ),
            PhrasebookEntry(
                "Kas rendihinna sees on ka sõit tagasi alguspunkti?",
                "Kontrollid enne matka, kas tagasisõidu eest tuleb eraldi maksta.",
                "neutral",
                "b1-unit-3",
            ),
            PhrasebookEntry(
                "See vest jääb mulle suureks. Kas teil on väiksemat?",
                "Palud laenutustöötajalt paremini istuvat päästevesti.",
                "formal",
                "b1-unit-3",
            ),
            PhrasebookEntry(
                "Pane oma telefon ka minu veekindlasse kotti, seal on veel ruumi.",
                "Pakud sõbrale võimalust telefoni vee eest kaitsta.",
                "informal",
                "b1-unit-3",
            ),
            PhrasebookEntry(
                "Ma pole varem ilma matkajuhita sõitnud. Kas võin teiega kaasa tulla?",
                "Küsid kogenud seltskonnalt, kas saad nendega liituda.",
                "neutral",
                "b1-unit-3",
            ),
            PhrasebookEntry(
                "Ootame teised vana silla juures ära ja sõidame siis koos edasi.",
                "Teed kaaslasele ettepaneku, kus ülejäänud rühmaga kokku saada.",
                "informal",
                "b1-unit-3",
            ),
        ],
    ),
    PhrasebookCategory(
        "et-rehearsal-room-b1",
        "B1",
        "Prooviaja kokkuleppimine ja koos harjutamine",
        "🎸",
        [
            PhrasebookEntry(
                "Mulle sobiks kolmapäev pärast kuut. Kuidas teil sellega on?",
                "Pakud bändikaaslastele uut prooviaega.",
                "informal",
                "b1-unit-4",
            ),
            PhrasebookEntry(
                "Kas saaksite meile teada anda, kui mõni varasem aeg vabaneb?",
                "Palud prooviruumi haldajal teavitada sind võimalikust muudatusest.",
                "formal",
                "b1-unit-4",
            ),
            PhrasebookEntry(
                "Kui sa mu kodust peale võtaksid, saaksin ka võimendi kaasa võtta.",
                "Selgitad sõbrale, miks vajad proovi jõudmiseks küüti.",
                "informal",
                "b1-unit-4",
            ),
            PhrasebookEntry(
                "Kas tohiksime täna veerand tundi kauemaks jääda?",
                "Küsid ruumi eest vastutavalt inimeselt luba proovi pikendada.",
                "formal",
                "b1-unit-4",
            ),
            PhrasebookEntry(
                "Võtaks korraks tempo maha, ma ei jõua siin akorde vahetada.",
                "Palud teistel keerulist kohta aeglasemalt mängida.",
                "informal",
                "b1-unit-4",
            ),
            PhrasebookEntry(
                "Mängime viimase loo veel korra algusest lõpuni läbi.",
                "Teed enne proovi lõppu ettepaneku kogu pala korrata.",
                "neutral",
                "b1-unit-4",
            ),
        ],
    ),
    PhrasebookCategory(
        "et-radio-studio-b1",
        "B1",
        "Raadiostuudios ja pärast saadet",
        "🎙️",
        [
            PhrasebookEntry(
                "Enne kui alustame, öelge palun oma nimi, et saaksin heli kontrollida.",
                "Palud stuudiokülalisel heliprooviks midagi öelda.",
                "formal",
                "b1-unit-5",
            ),
            PhrasebookEntry(
                "Meil on nüüd liinil kuulaja Viljandist. Tere, olete eetris!",
                "Annad helistajale märku, et ta võib oma küsimuse esitada.",
                "neutral",
                "b1-unit-5",
            ),
            PhrasebookEntry(
                "Vabandust, ühendus katkes. Kuhu me jutuga jäime?",
                "Jätkad telefonivestlust pärast lühikest pausi.",
                "neutral",
                "b1-unit-5",
            ),
            PhrasebookEntry(
                "Meil on veel minut aega. Mida te kuulajatele lõpetuseks öelda soovite?",
                "Annad külalisele saate lõpus viimast korda sõna.",
                "formal",
                "b1-unit-5",
            ),
            PhrasebookEntry(
                "Kui ma stuudiosse jõudsin, oli saatejuht juba esimese loo käima pannud.",
                "Räägid sõbrale, mis ajaks sa kohale jõudsid.",
                "informal",
                "b1-unit-5",
            ),
            PhrasebookEntry(
                "Ma polnud oma häält varem salvestiselt kuulnudki.",
                "Selgitad pärast saadet, miks enda kuulamine sulle üllatus oli.",
                "informal",
                "b1-unit-5",
            ),
        ],
    ),
    PhrasebookCategory(
        "et-bike-workshop-b1",
        "B1",
        "Rikke kirjeldamine ja remondi tellimine",
        "🔧",
        [
            PhrasebookEntry(
                "Tagaratta juurest kostab sõidu ajal imelikku klõbinat.",
                "Kirjeldad mehaanikule heli, mille põhjust sa veel ei tea.",
                "neutral",
                "b1-unit-6",
            ),
            PhrasebookEntry(
                "Kas ma võin teile näidata, millise käiguga kett maha tuleb?",
                "Pakud võimalust teha töökoja juures lühike proovisõit.",
                "formal",
                "b1-unit-6",
            ),
            PhrasebookEntry(
                "See on seesama kumm, mida te eelmisel nädalal paikasite.",
                "Juhid tähelepanu sellele, et probleem on kordunud.",
                "formal",
                "b1-unit-6",
            ),
            PhrasebookEntry(
                "Kas täna on tööl ka meister, kellega ma eile telefonis rääkisin?",
                "Soovid jätkata juttu inimesega, kes on murega juba kursis.",
                "formal",
                "b1-unit-6",
            ),
            PhrasebookEntry(
                "Kui remont läheb üle viiekümne euro, helistage mulle enne töö alustamist.",
                "Lepid töökojaga kokku, kui suure kulu peab sinuga eraldi kooskõlastama.",
                "formal",
                "b1-unit-6",
            ),
            PhrasebookEntry(
                "Kust ma ratta pärast remonti kätte saan?",
                "Kontrollid, kas rattale tuleb järele minna samasse kohta.",
                "neutral",
                "b1-unit-6",
            ),
        ],
    ),
    PhrasebookCategory(
        "et-neighbour-meeting-b1",
        "B1",
        "Naabritele teadete ja palvete edastamine",
        "🏘️",
        [
            PhrasebookEntry(
                "Ühistu teatas, et homme hommikul on külm vesi kaks tundi ära.",
                "Annad naabrile teada veekatkestusest, et ta saaks selleks valmistuda.",
                "neutral",
                "b1-unit-7",
            ),
            PhrasebookEntry(
                "Naaber palus mul uurida, kas külalised võivad ka hoovis parkida.",
                "Küsid koosolekul parkimiskorra kohta teise elaniku nimel.",
                "neutral",
                "b1-unit-7",
            ),
            PhrasebookEntry(
                "Ühistu palus meil reede õhtuks rattad keldrist ära viia.",
                "Tuletad kodustele enne keldri koristamist tähtaega meelde.",
                "neutral",
                "b1-unit-7",
            ),
            PhrasebookEntry(
                "Vabandage, kas saaksite puurimise enne lapse lõunaund ära lõpetada?",
                "Palud remonti tegeval naabril tööaega veidi muuta.",
                "formal",
                "b1-unit-7",
            ),
            PhrasebookEntry(
                "Ma sain vist valesti aru. Kas sel nädalal on meie või teie kord?",
                "Täpsustad naabriga trepikoja koristusjärjekorda.",
                "neutral",
                "b1-unit-7",
            ),
            PhrasebookEntry(
                "Ma panen teate üles. Kas sa räägiksid veel esimese korruse rahvaga?",
                "Jagad naabriga ülesanded, et info jõuaks kõigi elanikeni.",
                "informal",
                "b1-unit-7",
            ),
        ],
    ),
]
