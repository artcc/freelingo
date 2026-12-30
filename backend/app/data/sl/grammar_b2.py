"""Slovenian B2 grammar: alternatives, aspect, voice and connected discourse."""

from app.data._types import GrammarExample, GrammarMistake, GrammarTopic

B2_GRAMMAR_TOPICS: list[GrammarTopic] = [
    GrammarTopic(
        "sl-past-counterfactual-b2",
        "Če bi prej vedeli za nevihto …",
        "B2",
        "Pogojnik",
        "Zamislimo si drugačen razplet dogodka, ki je že za nami.",
        "Včeraj nas je med filmom pregnal dež. Ko rečem »Če bi prej vedeli za nevihto, "
        "bi film predvajali v dvorani«, se oziram nazaj. V pisnih besedilih srečamo tudi "
        "pretekli pogojnik »če bi bili vedeli«. V pogovoru čas pogosto razberemo iz sobesedila.",
        structure="če bi (bili) vedeli …, bi …",
        rules=[
            "V pogojnem odvisniku in v glavnem stavku uporabimo vsakokrat svoj bi.",
            "V preteklem pogojniku se oba deležnika ujemata z osebkom: ona bi bila vedela.",
        ],
        examples=[
            GrammarExample("Če bi včeraj začeli pol ure prej, bi še ujeli konec filma."),
            GrammarExample("Če bi bila opazila opozorilo, bi vas bila takoj poklicala."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Če bi smo to vedeli, bi ostali doma.",
                "Če bi to vedeli, bi ostali doma.",
                "V prvi osebi množine za bi ne dodamo oblike smo.",
            ),
        ],
        related=["sl-mixed-conditions-b2", "sl-brez-condition-b2"],
    ),
    GrammarTopic(
        "sl-mixed-conditions-b2",
        "Lanska odločitev, današnja posledica",
        "B2",
        "Pogojne povedi",
        "Preteklo možnost povežemo z zamišljenim stanjem v sedanjosti.",
        "Lani nismo kupili projektorja in ga še zdaj najemamo. V povedi »Če bi ga lani "
        "kupili, bi ga danes že imeli« se čas med stavkoma spremeni, čeprav sta oba "
        "glagola v pogojniku.",
        structure="če bi takrat …, bi zdaj …",
        rules=[
            "Čas pogoja in čas posledice določimo ločeno s prislovi, kot sta takrat in zdaj.",
            "Tudi kadar govorimo o sedanjosti, za bi uporabimo deležnik na -l.",
        ],
        examples=[
            GrammarExample("Če bi jeseni obnovili streho, bi zdaj vrteli filme tudi v dežju."),
            GrammarExample("Danes bi imeli več sedežev, če bi lani najeli večje dvorišče."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Če bi takrat sprejela ponudbo, bi zdaj vodim kino.",
                "Če bi takrat sprejela ponudbo, bi zdaj vodila kino.",
                "Zdaj izraža sedanji čas, oblika bi vodila pa zamišljeno možnost.",
            ),
        ],
        related=["sl-past-counterfactual-b2", "sl-hypothetical-concession-b2"],
    ),
    GrammarTopic(
        "sl-brez-condition-b2",
        "Brez vaše pomoči nam ne bi uspelo",
        "B2",
        "Pogojne povedi",
        "S predložno zvezo izpostavimo pogoj, od katerega je bil odvisen uspeh.",
        "»Brez vaše pomoči« lahko ob pogojniku razširimo v »če nam ne bi pomagali«. "
        "S tem se lahko komu zahvalimo in hkrati pojasnimo, zakaj je bil njegov "
        "prispevek odločilen.",
        structure="brez + rodilnik + pogojnik",
        rules=[
            "Za brez uporabimo rodilnik: brez dovoljenja, brez obeh tehnikov.",
            "Pri razširitvi v odvisnik zanikanje iz zveze z brez izrazimo z ne.",
        ],
        examples=[
            GrammarExample("Brez sosede, ki nam je posodila platno, bi morali večer odpovedati."),
            GrammarExample("Brez vajinega ozvočenja v zadnji vrsti ne bi ničesar slišali."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Brez vajino pomoč ne bi našli filma.",
                "Brez vajine pomoči ne bi našli filma.",
                "V rodilniku sta tako svojilni zaimek kot samostalnik.",
            ),
        ],
        related=["sl-past-counterfactual-b2", "sl-mixed-conditions-b2"],
    ),
    GrammarTopic(
        "sl-aspect-result-b2",
        "Merili smo pretok. Smo ga tudi izmerili?",
        "B2",
        "Glagolski vid",
        "Ločimo čas, ki smo ga porabili za delo, od časa do doseženega cilja.",
        "»Pol ure smo merili pretok« pove, koliko časa smo se ukvarjali z meritvijo. "
        "Morda smo morali odnehati. »V pol ure smo izmerili pretok« pa pove, da smo "
        "v tem času prišli do rezultata.",
        structure="koliko časa? meriti pol ure · v kolikšnem času? izmeriti v pol ure",
        rules=[
            "Z nedovršnikom meriti lahko opišemo potek, ne da bi navedli izid.",
            "Z dovršnikom izmeriti predstavimo dejanje kot celoto z doseženo mejo.",
        ],
        examples=[
            GrammarExample("Ves dopoldan sva iskali izvir, pa ga nisva našli."),
            GrammarExample("Po zemljevidu sva izvir našli v desetih minutah."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Pretok smo izmerili, vendar nam ga ni uspelo izmeriti.",
                "Pretok smo merili, vendar nam ga ni uspelo izmeriti.",
                "Če ista meritev ni uspela, v prvem delu opišemo le poskus.",
            ),
        ],
        related=["sl-phase-verbs-b2", "sl-dokler-ne-b2"],
    ),
    GrammarTopic(
        "sl-phase-verbs-b2",
        "Začeti, nehati in nadaljevati",
        "B2",
        "Glagolski vid",
        "Povemo, kdaj se je dejavnost začela, prekinila ali znova stekla.",
        "Ko začne deževati, lahko nehamo zbirati vzorce. Za glagoloma začeti in nehati "
        "poimenujemo dejavnost v njenem poteku. Po prekinitvi lahko rečemo, da smo "
        "nadaljevali zbiranje ali da smo spet začeli zbirati vzorce.",
        structure="začeti / nehati + nedovršni nedoločnik · nadaljevati + samostalnik",
        rules=[
            "Za začeti in nehati praviloma izberemo nedovršnik: začeti zapisovati.",
            "Ob nadaljevati lahko dejavnost poimenujemo z glagolnikom: nadaljevati merjenje.",
        ],
        examples=[
            GrammarExample("Ko je voda začela naraščati, smo nehali jemati vzorce."),
            GrammarExample("Naslednje jutro smo nadaljevali pregledovanje struge."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Ob osmih smo začeli izmeriti globino.",
                "Ob osmih smo začeli meriti globino.",
                "Začetek merjenja izrazimo z nedovršnikom meriti.",
            ),
        ],
        related=["sl-aspect-result-b2", "sl-verbal-nouns-b2"],
    ),
    GrammarTopic(
        "sl-dokler-ne-b2",
        "Dokler dežuje ali dokler ne neha deževati?",
        "B2",
        "Časovni odvisniki",
        "Razlikujemo med trajanjem okoliščine in dogodkom, ki določa konec čakanja.",
        "»Dokler dežuje« označuje obdobje dežja. V zvezi »dokler dež ne poneha« "
        "gledamo proti koncu tega obdobja. Če čakamo, dokler dež ne poneha, "
        "pričakujemo prav to, da bo ponehal.",
        structure="dokler + potek · dokler ne + dogodek na časovni meji",
        rules=[
            "Ob hkratnem trajanju pogosto uporabimo nedovršnik: dokler voda narašča.",
            "Mejo čakanja navadno izrazimo z zvezo dokler ne in dovršnikom: dokler voda ne upade.",
        ],
        examples=[
            GrammarExample("Dokler je sijalo sonce, smo vzorce hranili v senci."),
            GrammarExample("Počakajva, dokler se blato ne usede na dno."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Čakali smo dokler se voda ni zbistrila.",
                "Čakali smo, dokler se voda ni zbistrila.",
                "Časovni odvisnik od glavnega stavka ločimo z vejico.",
            ),
        ],
        related=["sl-aspect-result-b2", "sl-phase-verbs-b2"],
    ),
    GrammarTopic(
        "sl-passive-participle-b2",
        "Vloga je bila sprejeta",
        "B2",
        "Trpnik",
        "V ospredje postavimo vlogo, potrdilo ali drug predmet obravnave.",
        "Iz povedi »Komisija je pregledala prijave« lahko naredimo poved »Prijave so "
        "bile pregledane«. Prijave postanejo osebek. Oblika glagola biti in trpni "
        "deležnik se ravnata po novem osebku.",
        structure="osebek + biti + deležnik na -n ali -t",
        rules=[
            "Deležnik se z osebkom ujema v spolu in številu: potrdilo je izdano.",
            "Pri dveh vlogah uporabimo dvojino: vlogi sta bili sprejeti.",
        ],
        examples=[
            GrammarExample("Vsa dokazila bodo pregledana do petka."),
            GrammarExample("Oba kandidata sta bila obveščena o spremembi urnika."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Dve prijavi sta bili zavrnjene.",
                "Dve prijavi sta bili zavrnjeni.",
                "Ob ženskem osebku v dvojini ima tudi zavrnjeni končnico -i.",
            ),
        ],
        related=["sl-passive-agent-b2", "sl-participial-modifiers-b2"],
    ),
    GrammarTopic(
        "sl-passive-agent-b2",
        "Kdo je odobril podaljšanje?",
        "B2",
        "Trpnik in tvornik",
        "Izberemo obliko, ki jasno pokaže odgovornost za odločitev.",
        "Iz obvestila »Rok je bil podaljšan« še ne izvemo, kdo ga je podaljšal. "
        "Če iz zapisnika vemo, da je o tem odločila komisija, lahko povemo neposredno: "
        "»Komisija je podaljšala rok.«",
        structure="rok je bil podaljšan → komisija je podaljšala rok",
        rules=[
            "V tvorniku vršilca izrazimo z osebkom, predmet dejanja pa tu s tožilnikom.",
            "Če vršilec ni znan, ga ne pripišemo osebi, ki je odločitev samo sporočila.",
        ],
        examples=[
            GrammarExample("Včeraj so bila izdana potrdila. Kdo jih je izdal?"),
            GrammarExample("Potrdila je izdala šola, mentorica nam jih je le izročila."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Mentorica je razložila, da je komisijo odobrila izjemo.",
                "Mentorica je razložila, da je komisija odobrila izjemo.",
                "Komisija odloča, zato je v odvisniku v imenovalniku.",
            ),
        ],
        related=["sl-passive-participle-b2", "sl-reflexive-passive-b2"],
    ),
    GrammarTopic(
        "sl-reflexive-passive-b2",
        "Kako se preverja znanje?",
        "B2",
        "Trpnik s se",
        "Opišemo običajen postopek, pri katerem izvajalec ni v ospredju.",
        "»Naloge se ocenjujejo sproti« pojasnjuje način dela. Če nas zanima, kdo ocenjuje, "
        "lahko vprašamo »Kdo ocenjuje naloge?«. V povedi »Kandidati se predstavijo« "
        "pa kandidati sami nekaj naredijo, zato se tu nima trpnega pomena.",
        structure="kaj se preverja? · katere spretnosti se preverjajo?",
        rules=[
            "V trpni zgradbi s se postavimo osebek v imenovalnik: preverja se izgovarjava.",
            "Glagol uskladimo z osebkom: preverjata se branje in pisanje.",
        ],
        examples=[
            GrammarExample("Praktično znanje se preverja v delavnici."),
            GrammarExample("Kako se pri vas ocenjujejo skupinski izdelki?"),
        ],
        common_mistakes=[
            GrammarMistake(
                "Pri izpitu se preverja tri spretnosti.",
                "Pri izpitu se preverjajo tri spretnosti.",
                "V knjižni trpni zgradbi ob osebku tri spretnosti uporabimo množino.",
            ),
        ],
        related=["sl-passive-participle-b2", "sl-passive-agent-b2"],
    ),
    GrammarTopic(
        "sl-participial-modifiers-b2",
        "Drevesa, posajena ob poti",
        "B2",
        "Deležniki",
        "Iz kratkega opisa razberemo, kaj so z drevesi že naredili.",
        "Zvezo »lani obrezane jablane« lahko razširimo v »jablane, ki smo jih lani "
        "obrezali«, če vemo, da je to opravila naša skupina. Deležnik sam ne pove, "
        "kdo je drevesa obrezal.",
        structure="obrezane jablane · jablane, obrezane lani, …",
        rules=[
            "Deležnik ob samostalniku se z njim ujema tudi v sklonu: na obrezanih jablanah.",
            "Razširjeno dodatno pojasnilo za samostalnikom sredi povedi obdamo z vejicama.",
        ],
        examples=[
            GrammarExample("Ob poti smo pregledali na novo posajene hruške."),
            GrammarExample("Drevesi, poškodovani v neurju, bosta potrebovali oporo."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Na lani posajene jablane že rastejo plodovi.",
                "Na lani posajenih jablanah že rastejo plodovi.",
                "Na vprašanje kje odgovorimo z mestnikom celotne zveze.",
            ),
        ],
        related=["sl-passive-participle-b2", "sl-active-participle-b2"],
    ),
    GrammarTopic(
        "sl-active-participle-b2",
        "Cvetoča drevesa in zoreči plodovi",
        "B2",
        "Deležniki",
        "Prepoznamo, kdo ali kaj opravlja dejanje, opisano z deležnikom na -č.",
        "»Cvetoča češnja« je češnja, ki cveti. Pri zvezi »posekana češnja« pa je "
        "nekdo posekal drevo. Z razširitvijo v stavek s ki si pomagamo, kadar je "
        "opis v priročniku preveč zgoščen.",
        structure="zoreči plodovi → plodovi, ki zorijo",
        rules=[
            "Pri deležniku na -č je opisani samostalnik navadno osebek stavka s ki.",
            "Končnico prilagodimo samostalniku: cvetoč travnik, cvetoča veja, cvetoče drevo.",
        ],
        examples=[
            GrammarExample("Na cvetočih vejah so se že zgodaj zjutraj zbirale čebele."),
            GrammarExample("Pod težo zorečih hrušk se je veja upognila."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Čebele obiskujejo cvetoči drevesa.",
                "Čebele obiskujejo cvetoča drevesa.",
                "Drevesa so srednjega spola, zato v množini uporabimo cvetoča.",
            ),
        ],
        related=["sl-participial-modifiers-b2", "sl-verbal-nouns-b2"],
    ),
    GrammarTopic(
        "sl-verbal-nouns-b2",
        "Od obiranja sadja do navodil za delo",
        "B2",
        "Glagolniki",
        "Zgoščen zapis opravila pretvorimo v navodilo z jasnim izvajalcem.",
        "Na seznamu opravil piše »pobiranje odpadlih jabolk«. Ko delo razdelimo, "
        "povemo, kdo naj ga opravi: »Vidva poberita odpadla jabolka.« Ob tem izberemo "
        "tudi glagolski vid glede na to, ali poudarimo potek ali cilj.",
        structure="pobiranje jabolk → pobirati jabolka / pobrati jabolka",
        rules=[
            "Predmet glagola je ob glagolniku pogosto v rodilniku: obrezovanje vej.",
            "V trdilnem navodilu z obrezati uporabimo tožilnik: obrežite veje.",
        ],
        examples=[
            GrammarExample("Po obiranju sliv nas čaka še čiščenje zabojev."),
            GrammarExample("Ko oberete slive, očistite še zaboje."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Za zalivanje vseh sadike potrebujemo deževnico.",
                "Za zalivanje vseh sadik potrebujemo deževnico.",
                "Ob vseh potrebujemo rodilnik množine sadik.",
            ),
        ],
        related=["sl-aspect-result-b2", "sl-phase-verbs-b2"],
    ),
    GrammarTopic(
        "sl-causal-argument-b2",
        "Zakaj to predlagam in kaj iz tega sledi?",
        "B2",
        "Utemeljevanje",
        "Isti podatek uporabimo kot pojasnilo ali kot izhodišče za sklep.",
        "V povedi »Predlagam več zbirnih mest, saj so pred blagajno dolge vrste« "
        "najprej slišimo predlog, nato razlog. Če začnemo z opisom vrst, lahko "
        "predlog uvedemo z zato.",
        structure="predlog, saj razlog · razlog, zato predlog",
        rules=[
            "S saj v drugem delu pojasnimo trditev iz prvega dela.",
            "Z zato napovemo posledico ali sklep, ki ga izpeljemo iz povedanega.",
        ],
        examples=[
            GrammarExample("Vračanje lončkov je zamudno, saj ima prodajalec le en zaboj."),
            GrammarExample("Do stojnice je daleč, zato predlagam še eno pri izhodu."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Kupec naj shrani račun saj ga bo potreboval ob vračilu.",
                "Kupec naj shrani račun, saj ga bo potreboval ob vračilu.",
                "Pred pojasnilom, ki ga uvaja saj, napišemo vejico.",
            ),
        ],
        related=["sl-purpose-result-b2", "sl-corrective-contrast-b2"],
    ),
    GrammarTopic(
        "sl-purpose-result-b2",
        "Da bi dosegli cilj ali tako da smo ga dosegli?",
        "B2",
        "Namen in posledica",
        "Ločimo namen ukrepa od učinka, ki smo ga dejansko opazili.",
        "Če povemo, da smo postavili kažipote, da bi ljudje našli zbirno mesto, "
        "še ne vemo, ali so ga našli. Z nadaljevanjem »tako da so ga vsi našli« "
        "že poročamo o izidu.",
        structure="…, da bi … · …, tako da …",
        rules=[
            "Na vprašanje s kakšnim namenom lahko odgovorimo z odvisnikom z da bi.",
            "Ko tako da kot celota uvaja posledico, stoji vejica pred tako.",
        ],
        examples=[
            GrammarExample("Da bi skrajšali vrsto, smo odprli še drugo blagajno."),
            GrammarExample("Zmanjkalo je kozarcev, tako da smo morali pijačo ponuditi v lončkih."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Prišlo je do okvare tako, da smo morali ustaviti prodajo.",
                "Prišlo je do okvare, tako da smo morali ustaviti prodajo.",
                "Ustavitev prodaje je posledica okvare. Veznika tako da tu ne razdelimo.",
            ),
        ],
        related=["sl-causal-argument-b2", "sl-aspect-result-b2"],
    ),
    GrammarTopic(
        "sl-corrective-contrast-b2",
        "Ne višja cena, temveč vračljiva kavcija",
        "B2",
        "Utemeljevanje",
        "Popravimo napačno razlago in natančno povemo, kaj smo želeli predlagati.",
        "Če nekdo razume kavcijo kot podražitev, lahko odgovorimo: »Ne govorim o višji "
        "ceni, ampak o kavciji.« Ponovljeni predlog o jasno poveže oba dela z govorim.",
        structure="ne …, ampak … · ne …, temveč …",
        rules=[
            "Zanikanje postavimo tako, da je jasno, kateri del izjave popravljamo.",
            "Če oba dela dopolnjujeta isti glagol, v obeh upoštevamo njegovo vezavo.",
        ],
        examples=[
            GrammarExample("Ne gre za prepoved prodaje, temveč za spremembo embalaže."),
            GrammarExample("Lonček oddajte pri izhodu, ne pri blagajni."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Ne govorim o plastiki, ampak o steklo.",
                "Ne govorim o plastiki, ampak o steklu.",
                "Za o je tudi v drugem delu potreben mestnik.",
            ),
        ],
        related=["sl-causal-argument-b2", "sl-sicer-vendar-b2"],
    ),
    GrammarTopic(
        "sl-factual-concession-b2",
        "Čeprav imam bralnik, še vedno berem na papirju",
        "B2",
        "Dopuščanje",
        "Predstavimo dejstvo, ob katerem bi poslušalec pričakoval drugačen izid.",
        "»Čeprav sem povečala črke, me oči še vedno bolijo« pove, da sem velikost "
        "črk res spremenila. Isto razmerje lahko izrazim tudi s samostalniško zvezo "
        "»kljub povečavi«.",
        structure="čeprav + stavek · kljub + dajalnik",
        rules=[
            "S čeprav uvedemo odvisnik z osebno glagolsko obliko.",
            "Za kljub uporabimo dajalnik: kljub novi različici, kljub težavam.",
        ],
        examples=[
            GrammarExample(
                "Čeprav sem knjigo že vrnil, jo aplikacija še prikazuje na moji polici."
            ),
            GrammarExample("Kljub slabemu signalu mi je uspelo prenesti roman."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Kljub nove posodobitve se stran počasi nalaga.",
                "Kljub novi posodobitvi se stran počasi nalaga.",
                "Kljub zahteva dajalnik, ne rodilnika.",
            ),
        ],
        related=["sl-hypothetical-concession-b2", "sl-sicer-vendar-b2"],
    ),
    GrammarTopic(
        "sl-hypothetical-concession-b2",
        "Tudi če bi bila izposoja daljša …",
        "B2",
        "Dopuščanje",
        "Povemo, kaj bi ostalo enako celo ob morebitni spremembi.",
        "»Tudi če bi lahko knjigo obdržala še en teden, je ne bi prebrala do konca« "
        "pušča podaljšanje odprto. Govorka presoja, kaj bi se zgodilo v tem primeru. "
        "S »čeprav so mi rok podaljšali« bi podaljšanje predstavila kot dejstvo.",
        structure="tudi če bi …, bi …",
        rules=[
            "S tudi če vključimo še okoliščino, ki bi lahko spremenila izid.",
            "Za zamišljen primer lahko v obeh delih povedi uporabimo pogojnik.",
        ],
        examples=[
            GrammarExample("Tudi če bi bil bralnik cenejši, bi si ga najprej izposodil."),
            GrammarExample("Strip bi raje brala na papirju, tudi če bi imela barvni zaslon."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Tudi, če bi imel več časa, knjige ne bi dokončal.",
                "Tudi če bi imel več časa, knjige ne bi dokončal.",
                "Kadar tudi poudarja celoten pogoj, ga od če ne ločimo z vejico.",
            ),
        ],
        related=["sl-factual-concession-b2", "sl-mixed-conditions-b2"],
    ),
    GrammarTopic(
        "sl-sicer-vendar-b2",
        "Bralnik je sicer lahek, vendar …",
        "B2",
        "Protivnost",
        "Priznamo tehten razlog in nato opozorimo na njegovo omejitev.",
        "»Zaslon je sicer velik, vendar je na soncu slabo berljiv« prizna prednost "
        "zaslona in usmeri pozornost k težavi. Pri presoji je za govorca pomembnejše "
        "to, kar sledi vendar.",
        structure="… sicer …, vendar … / … sicer …, a …",
        rules=[
            "Sicer umestimo v del povedi, v katerem priznamo sogovornikov argument.",
            "Drugi del uvedemo z vendar ali a in ga ločimo z vejico.",
        ],
        examples=[
            GrammarExample("Izbira je sicer velika, vendar na novosti dolgo čakamo."),
            GrammarExample(
                "Aplikacija sicer deluje tudi brez povezave, a knjigo moraš prej prenesti."
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Besedilo je sicer ostro vendar so črke premajhne.",
                "Besedilo je sicer ostro, vendar so črke premajhne.",
                "Pred vendar, ki uvaja nasprotni argument, stoji vejica.",
            ),
        ],
        related=["sl-factual-concession-b2", "sl-corrective-contrast-b2"],
    ),
    GrammarTopic(
        "sl-clause-reference-b2",
        "Kar, česar in s čimer po celotni trditvi",
        "B2",
        "Povezovanje besedila",
        "Navežemo se na celotno predhodno sporočilo in dodamo komentar.",
        "V povedi »Kolesa so pošla že ob sedmih, kar nas je presenetilo« nas je "
        "presenetilo to, da je koles tako zgodaj zmanjkalo. Zaimek kar povzema celoten dogodek. "
        "Če želimo opisati samo kolesa, lahko rečemo »kolesa, ki so bila na postaji«.",
        structure="…, kar nas veseli · …, česar nismo vedeli · …, s čimer se strinjamo",
        rules=[
            "Sklon zaimka določa njegova vloga v nadaljevanju povedi.",
            "Ob predlogu s uporabimo orodnik čimer, ob zanikanem vedeti pa rodilnik česar.",
        ],
        examples=[
            GrammarExample("Postajo so prestavili pred šolo, česar starši niso pričakovali."),
            GrammarExample("Podaljšali so čas izposoje, s čimer so olajšali vožnjo do obrobja."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Podražili so izposojo, s kar se ne strinjam.",
                "Podražili so izposojo, s čimer se ne strinjam.",
                "Glagol strinjati se v tej zvezi zahteva s in orodnik.",
            ),
        ],
        related=["sl-parallel-contrast-b2", "sl-modal-inference-b2"],
    ),
    GrammarTopic(
        "sl-parallel-contrast-b2",
        "Medtem ko: hkratnost ali primerjava?",
        "B2",
        "Povezovanje besedila",
        "Prepoznamo, kdaj medtem ko izraža čas in kdaj poudarja razliko.",
        "»Medtem ko sem čakal, je začelo deževati« opisuje sočasna dogodka. V povedi "
        "»Lani smo se vozili predvsem zjutraj, medtem ko letos prevladujejo večerne "
        "vožnje« primerjamo različni obdobji.",
        structure="prvi podatek, medtem ko drugi podatek",
        rules=[
            "Pri primerjavi jasno poimenujemo skupini, kraja ali obdobji, ki ju primerjamo.",
            "Večbesednega veznika medtem ko ne ločimo z vejico.",
        ],
        examples=[
            GrammarExample("Medtem ko sem odklepala kolo, mi je prijatelj pridržal torbo."),
            GrammarExample("Ob šoli je več izposoj, medtem ko ob tržnici prevladujejo vračila."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Pozimi število voženj upade, medtem, ko poleti naraste.",
                "Pozimi število voženj upade, medtem ko poleti naraste.",
                "Meja med stavkoma je pred celotnim veznikom medtem ko.",
            ),
        ],
        related=["sl-clause-reference-b2", "sl-sicer-vendar-b2"],
    ),
    GrammarTopic(
        "sl-modal-inference-b2",
        "Morda, verjetno ali očitno?",
        "B2",
        "Sklepanje",
        "Izberemo izraz, ki pokaže, koliko opore ima naša razlaga v podatkih.",
        "Če na postaji ni koles, lahko rečemo »Morda je v bližini prireditev«. Če "
        "vidimo še množico pred dvorano, postane ta razlaga verjetnejša. Z očitno "
        "pokažemo, da se nam zdijo znaki prepričljivi, čeprav se še lahko motimo.",
        structure="morda … · verjetno … · očitno … · iz tega še ne sledi, da …",
        rules=[
            "Z morda nakažemo možnost, z verjetno pa damo eni razlagi prednost pred drugimi.",
            "Z zvezo iz tega še ne sledi, da opozorimo na mejo med podatkom in sklepom.",
        ],
        examples=[
            GrammarExample("Stojala so mokra. Ponoči je verjetno deževalo."),
            GrammarExample("Izposoj je manj. Iz tega še ne sledi, da je v mestu manj kolesarjev."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Morda, so uporabniki izbrali drugo postajo.",
                "Morda so uporabniki izbrali drugo postajo.",
                "Morda se tu nanaša na vso trditev in ga od nje ne ločimo z vejico.",
            ),
        ],
        related=["sl-clause-reference-b2", "sl-causal-argument-b2"],
    ),
]
