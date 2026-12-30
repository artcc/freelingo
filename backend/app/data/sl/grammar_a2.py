"""Slovenian A2 grammar in practical contexts."""

from app.data._types import GrammarExample, GrammarMistake, GrammarTopic

A2_GRAMMAR_TOPICS: list[GrammarTopic] = [
    GrammarTopic(
        "sl-locative-a2",
        "Kje čakamo? Mestnik",
        "A2",
        "Skloni",
        "S predlogoma v in na ter mestnikom povemo, kje smo.",
        "Ločimo cilj in kraj. Kam gre Nina? Na postajo. Kje je zdaj? Na postaji. "
        "V prvem odgovoru je postaja v tožilniku, v drugem v mestniku.\n\n"
        "Mestnik vedno uporabljamo s predlogom. Pri imenih krajev si zapomnimo "
        "tudi predlog: v Kopru, v Ljubljani, na Bledu.",
        structure="kje? → v / na + mestnik",
        rules=[
            "Pri besedah na -a je v ednini navadno na koncu -i: postaja → na postaji.",
            "Pri moškem in srednjem spolu je pogost -u: na vlaku, v mestu.",
        ],
        examples=[
            GrammarExample("Na peronu je veliko ljudi."),
            GrammarExample("Sva že v Celju, zdaj čakava na avtobus."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Vlak stoji na drugi tir.",
                "Vlak stoji na drugem tiru.",
                "Vlak že stoji. Na vprašanje kje odgovorimo z mestnikom.",
            )
        ],
        related=["sl-genitive-a2", "sl-instrumental-a2"],
    ),
    GrammarTopic(
        "sl-genitive-a2",
        "Od kod in do kod? Rodilnik",
        "A2",
        "Skloni",
        "S predlogi iz, s ali z in do označimo začetek in konec poti.",
        "Predlog za pot nazaj je odvisen od predloga za kraj. Če smo v mestu, "
        "gremo iz mesta. Če smo na postaji, gremo s postaje.\n\n"
        "S predlogom do povemo, kje se pot konča: do hotela, do morja, do Ljubljane. "
        "V vseh teh zvezah uporabimo rodilnik.",
        structure="od kod? → iz / s / z + rodilnik; do kod? → do + rodilnik",
        rules=[
            "Pri ženskem spolu se -a pogosto spremeni v -e: iz Gorice, do postaje.",
            "Pri moškem in srednjem spolu je pogost -a: z vlaka, iz mesta.",
            "Pred črkami c, č, f, h, k, p, s, š, t pišemo s, sicer z: s tira, z Bleda.",
        ],
        examples=[
            GrammarExample("Vlak iz Maribora vozi do Kopra."),
            GrammarExample("S postaje greva peš do hotela."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Potujem iz Ljubljani do Celju.",
                "Potujem iz Ljubljane do Celja.",
                "Po iz in do potrebujemo rodilnik. Mestnik uporabimo v zvezi v Celju.",
            )
        ],
        related=["sl-locative-a2", "sl-negative-genitive-a2"],
    ),
    GrammarTopic(
        "sl-instrumental-a2",
        "S kom in s čim? Orodnik",
        "A2",
        "Skloni",
        "S predlogom s ali z in orodnikom predstavimo sopotnika ali prevozno sredstvo.",
        "Na vprašanje S kom greš? odgovorimo s prijateljem ali z mamo. Na vprašanje "
        "S čim greš? odgovorimo z vlakom ali s kolesom.\n\n"
        "Isti predlog ima lahko drug pomen: grem z vlaka pomeni, da izstopam, "
        "grem z vlakom pa pove, kako potujem.",
        structure="s kom? s čim? → s / z + orodnik",
        rules=[
            "Predlog izberemo po prvi črki naslednje besede: z vlakom, s hitrim vlakom.",
            "V ednini so pogoste oblike na -om, -em in -o: z bratom, s stricem, s sestro.",
        ],
        examples=[
            GrammarExample("Z Evo potujeva z avtobusom."),
            GrammarExample("Ali lahko pridem na vlak s kolesom?"),
        ],
        common_mistakes=[
            GrammarMistake(
                "Potujem z sestra.",
                "Potujem s sestro.",
                "Pred črko s uporabimo s, za sopotnico pa obliko sestro.",
            )
        ],
        related=["sl-genitive-a2", "sl-dative-a2"],
    ),
    GrammarTopic(
        "sl-negative-genitive-a2",
        "Česa ni? Rodilnik pri zanikanju",
        "A2",
        "Skloni",
        "Ko zanikamo glagol, se predmet v tožilniku praviloma spremeni v rodilnik.",
        "Primerjajmo: Imam ključ. Nimam ključa. Vidim omaro. Ne vidim omare. "
        "Spremeni se tudi pridevnik: iščem belo brisačo, ne najdem bele brisače.\n\n"
        "Rodilnik uporabimo tudi, ko povemo, da nekje česa ni: V sobi je televizor. "
        "V sobi ni televizorja.",
        structure="imam kaj? → nimam česa?; v sobi je kaj? → v sobi ni česa?",
        rules=[
            "Zanikana oblika glagola imeti je nimam, nimaš, nima …",
            "Zanikanje ne spremeni sklona za predlogom: sem v sobi → nisem v sobi.",
        ],
        examples=[
            GrammarExample("V kopalnici ni tople vode."),
            GrammarExample("Ne najdem daljinskega upravljalnika."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Nimamo rezervno odejo.",
                "Nimamo rezervne odeje.",
                "Po nimamo sta pridevnik in samostalnik v rodilniku.",
            )
        ],
        related=["sl-genitive-a2", "sl-negative-imperative-a2"],
    ),
    GrammarTopic(
        "sl-past-a2",
        "Preteklik: sem čakal, sva čakali",
        "A2",
        "Glagolski časi",
        "O preteklih dogodkih govorimo z obliko glagola biti in deležnikom na -l.",
        "Pomožni glagol pove, kdo govori in koliko oseb je: sem, si, je; sva, sta, sta; "
        "smo, ste, so. Deležnik pokaže tudi spol: Rok je čakal, Ana je čakala, "
        "otrok je čakal, dekle je čakalo.\n\n"
        "Dve ženski rečeta čakali sva, dva moška ali moški in ženska pa čakala sva. "
        "V množini primerjajmo: fantje so čakali, dekleta so čakala, žene so čakale.",
        structure="včeraj + sem / si / je … + deležnik na -l",
        rules=[
            "Za uvodnim podatkom o času stoji pomožni glagol: Sinoči smo prispeli.",
            "Zanikamo pomožni glagol: nisem čakal, nisi čakala, ni čakalo, nismo čakali.",
        ],
        examples=[
            GrammarExample("Z Majo sva spali v isti sobi.", note="Govori ženska."),
            GrammarExample("Lastnik nas je čakal pred vhodom."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Petra in Tjaša sta plačala račun.",
                "Petra in Tjaša sta plačali račun.",
                "Za dve ženski uporabimo dvojinsko obliko plačali.",
            )
        ],
        related=["sl-irregular-past-a2", "sl-future-a2"],
    ),
    GrammarTopic(
        "sl-irregular-past-a2",
        "Kje si bil in kam si šel?",
        "A2",
        "Glagolski časi",
        "Glagoli biti, iti in priti imajo v pretekliku posebne oblike.",
        "Za kraj uporabimo bil, bila ali bilo: Bil sem doma. Za pot uporabimo šel, "
        "šla ali šlo: Šla sem v hotel. Za prihod dodamo pri-: prišel, prišla, prišlo.\n\n"
        "Tudi pri glagolu biti potrebujemo oba dela: danes sem tu, včeraj sem bil doma.",
        structure="sem bil / bila; sem šel / šla; sem prišel / prišla",
        rules=[
            "Pri šel in prišel glas e v drugih oblikah izgine: šla, šli, prišli, prišle.",
            "Pri vprašanju s kam ali kdaj sledi pomožni glagol: Kdaj ste prišli?",
        ],
        examples=[
            GrammarExample("Ko sva prišla, je bila soba že odprta."),
            GrammarExample("Po večerji so šle gostje na sprehod."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Nina je prišela ob osmih.",
                "Nina je prišla ob osmih.",
                "Ženska oblika za prišel je prišla.",
            )
        ],
        related=["sl-past-a2", "sl-future-a2"],
    ),
    GrammarTopic(
        "sl-dative-a2",
        "Komu pišem in h komu grem? Dajalnik",
        "A2",
        "Skloni",
        "Z dajalnikom povemo, kdo nekaj dobi ali komu kaj sporočimo.",
        "V povedi Sestra pošlje zdravniku izvid sta dva podatka. Kaj pošlje? Izvid. "
        "Komu ga pošlje? Zdravniku. Pred prejemnikom tu ni predloga.\n\n"
        "Za pot do osebe uporabimo k ali h in dajalnik: grem k zdravnici, grem h kirurgu.",
        structure="komu? → dajalnik; h komu? → k / h + dajalnik",
        rules=[
            "V ednini imamo pogosto -u ali -i: bolniku, otroku, zdravnici.",
            "Pred k in g uporabimo h: h kolegici, h gospodu Novaku. Drugje pišemo k.",
        ],
        examples=[
            GrammarExample("Farmacevtka je očetu razložila navodila."),
            GrammarExample("Jutri grem k zobozdravniku."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Nesem izvid k zdravnika.",
                "Nesem izvid k zdravniku.",
                "Za predlogom k je zdravnik v dajalniku.",
            )
        ],
        related=["sl-dative-pronouns-a2", "sl-pain-a2"],
    ),
    GrammarTopic(
        "sl-dative-pronouns-a2",
        "Mi, ti, mu, ji: kratke oblike v dajalniku",
        "A2",
        "Zaimki",
        "Kadar je prejemnik že znan, lahko namesto imena uporabimo kratek zaimek.",
        "Zdravnica piše Roku. Piše mu. Zdravnica piše Evi. Piše ji. Če govoriš o sebi, "
        "uporabiš mi, za sogovornika pa ti.\n\n"
        "Za poudarek ali samostojen odgovor uporabimo dolgo obliko: Komu je dala recept? "
        "Meni. Po predlogu prav tako uporabimo dolgo obliko: k meni, k njemu, k njej.",
        structure="sestra + mi / ti / mu / ji + pošlje izvid",
        rules=[
            "V povedi s časom na začetku stoji kratka oblika takoj za njim: Danes mi piše.",
            "V pretekliku primerjajmo: Dal sem ji recept. Zdravnik ji je dal recept.",
        ],
        examples=[
            GrammarExample("Mi lahko pokažete, kako odprem škatlico?"),
            GrammarExample("Jure je klical. Poslala sem mu naslov ambulante."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Maja čaka na izvid. Danes jo ga pošljem.",
                "Maja čaka na izvid. Danes ji ga pošljem.",
                "Maja je prejemnica. Na vprašanje komu odgovorimo z ji.",
            )
        ],
        related=["sl-dative-a2", "sl-reflexive-si-a2"],
    ),
    GrammarTopic(
        "sl-pain-a2",
        "Boli me grlo, slabo mi je",
        "A2",
        "Počutje",
        "Pri bolečini uporabimo me, pri opisu slabosti pa mi.",
        "Pri glagolu boleti je del telesa osebek. Od njega je odvisna oblika glagola: "
        "boli me zob, bolita me obe nogi, bolijo me zobje. Oseba je v tožilniku: "
        "me, te, ga, jo.\n\n"
        "Pri zvezah slabo je in hladno je osebo izrazimo z dajalnikom: Slabo mi je. "
        "Ali ti je hladno?",
        structure="kaj boli koga? → boli me glava; komu je slabo? → slabo mi je",
        rules=[
            "Pri vprašanju o bolečini rečemo Kaj vas boli? ali Kaj te boli?",
            "Za začetek težave uporabimo od: od včeraj, od ponedeljka, od jutra.",
        ],
        examples=[
            GrammarExample("Že tri dni me boli desno uho."),
            GrammarExample("Včeraj ji je bilo slabo, danes pa jo boli glava."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Boli mi hrbet.",
                "Boli me hrbet.",
                "Glagol boleti zahteva odgovor na vprašanje koga: mene oziroma me.",
            )
        ],
        related=["sl-dative-pronouns-a2", "sl-past-a2"],
    ),
    GrammarTopic(
        "sl-reflexive-se-a2",
        "Preoblečem se in se oprham",
        "A2",
        "Povratni glagoli",
        "S se lahko povemo, da nekaj naredimo sami s sabo.",
        "Primerjajmo: Oče obleče otroka. Otrok se obleče sam. V drugi povedi je "
        "otrok tisti, ki oblači, in tisti, ki dobi oblačila.\n\n"
        "Pri nekaterih glagolih je se del glagola. Skupaj se naučimo na primer "
        "smejati se in bati se. Oblika se je enaka za vse osebe.",
        structure="preoblečem se → najprej se preoblečem → včeraj sem se preoblekel",
        rules=[
            "Če začnemo z glagolom v sedanjiku, sledi se: Tuširam se.",
            "V pretekliku pazimo na vrstni red: jaz sem se, ti si se, ona se je.",
        ],
        examples=[
            GrammarExample("Pred plavanjem se vedno oprham."),
            GrammarExample("Po treningu se je Lan hitro preoblekel."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Nika je se preoblekla.",
                "Nika se je preoblekla.",
                "V tretji osebi ednine stoji se pred pomožnim glagolom je.",
            )
        ],
        related=["sl-reflexive-si-a2", "sl-reflexive-future-a2"],
    ),
    GrammarTopic(
        "sl-reflexive-si-a2",
        "Umijem se ali si umijem roke?",
        "A2",
        "Povratni glagoli",
        "S si povemo, da nekaj naredimo zase ali na svojem delu telesa.",
        "Umijem se pomeni, da umijem sebe. V povedi Umijem si roke že imamo odgovor "
        "na vprašanje kaj: roke. Beseda si pove, da so roke moje.\n\n"
        "Primerjajmo še: Otroku posušim lase. Posušim mu lase. Sebi posušim lase. "
        "Posušim si lase.",
        structure="umiti se; umiti si + kaj?; izposoditi si + kaj?",
        rules=[
            "Kratka oblika za sebi je si: kupim si karto, izposodim si brisačo.",
            "V povedi Si si že umil roke? je prvi si pomožni glagol, drugi pomeni sebi.",
        ],
        examples=[
            GrammarExample("Pred vstopom v bazen si umijem noge."),
            GrammarExample("V garderobi sva si posušili lase."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Po plavanju se obrišem obraz.",
                "Po plavanju si obrišem obraz.",
                "Obrišem se lahko stoji samo. Ob besedi obraz uporabimo si.",
            )
        ],
        related=["sl-reflexive-se-a2", "sl-dative-pronouns-a2"],
    ),
    GrammarTopic(
        "sl-aspect-a2",
        "Glagolski vid: plavati in preplavati",
        "A2",
        "Glagolski vid",
        "Nedovršni glagol pokaže potek ali ponavljanje, dovršni pa dejanje kot celoto.",
        "Plavala sem dvajset minut pove, kako dolgo je trajala dejavnost. "
        "Preplavala sem deset dolžin pove, kaj sem dosegla. Obe povedi sta v pretekliku, "
        "vendar na plavanje gledamo različno.\n\n"
        "Podobno ločimo iskal sem ključ in našel sem ključ. Prva poved še ne pove, "
        "ali imam ključ zdaj pri sebi.",
        structure="kaj sem delal? → iskal sem; kaj sem naredil? → našel sem",
        rules=[
            "Za navado pogosto uporabimo nedovršnik: Ob petkih plavam eno uro.",
            "Pare se učimo skupaj: oblačiti se – obleči se, sušiti – posušiti.",
        ],
        examples=[
            GrammarExample("Dolgo sem odpirala omarico, a je nisem odprla."),
            GrammarExample("Med odmorom je Jure pojedel celo jabolko."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Začela sva odpreti omarico.",
                "Začela sva odpirati omarico.",
                "Za glagolom začeti dejavnost izrazimo z nedovršnikom.",
            )
        ],
        related=["sl-past-a2", "sl-future-a2"],
    ),
    GrammarTopic(
        "sl-imperative-a2",
        "Velelnik: podpiši, podpišita, podpišite",
        "A2",
        "Navodila",
        "Z velelnikom povemo, kaj naj kdo naredi, ali predlagamo skupno dejanje.",
        "Prijatelju rečemo Počakaj tukaj. Dvema prijateljema rečemo Počakajta tukaj. "
        "Skupini ali osebi, ki jo vikamo, rečemo Počakajte tukaj.\n\n"
        "Če sodelujemo tudi sami, uporabimo dvojino ali množino: Pojdiva na pošto. "
        "Poglejmo še naslov.",
        structure="ti: izpolni; vidva / vidve: izpolnita; vi / ve: izpolnite",
        rules=[
            "Pri številnih glagolih izhajamo iz sedanjika: čakam → čakaj, pišem → piši.",
            "Nekaj oblik si zapomnimo posebej: dati → daj, iti → pojdi, biti → bodi.",
        ],
        examples=[
            GrammarExample("Na hrbtno stran napiši svoj naslov."),
            GrammarExample("Prosim, pokažite mi osebni dokument."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Vidve počakajte pri vhodu.",
                "Vidve počakajta pri vhodu.",
                "Zaimek vidve zahteva dvojino na -ta.",
            )
        ],
        related=["sl-negative-imperative-a2", "sl-reflexive-si-a2"],
    ),
    GrammarTopic(
        "sl-negative-imperative-a2",
        "Ne odpiraj in ne pozabi",
        "A2",
        "Navodila",
        "Z nikalnim velelnikom kaj prepovemo ali koga na kaj spomnimo.",
        "Pred velelnik postavimo ne. Za prepoved pogosto uporabimo nedovršni glagol: "
        "Ne odpirajte paketa. Pri opozorilu na en dogodek lahko uporabimo tudi "
        "dovršni glagol: Ne pozabi potrdila!\n\n"
        "Predmet se pri zanikanju spremeni: Podpišite obrazec. Ne podpisujte obrazca.",
        structure="ne + velelnik + rodilnik predmeta",
        rules=[
            "Besedo ne pišemo ločeno od velelnika: ne čakaj, ne čakajta, ne čakajte.",
            "Pri povratnem glagolu pazimo na se: Ne podpisujte se tukaj.",
        ],
        examples=[
            GrammarExample("Ne lepi znamke čez naslov."),
            GrammarExample("Ne zavrzite potrdila o oddaji."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Ne izpolnjujte zadnjo rubriko.",
                "Ne izpolnjujte zadnje rubrike.",
                "Zanikani glagol zahteva rodilnik: česa ne izpolnjujte?",
            )
        ],
        related=["sl-imperative-a2", "sl-negative-genitive-a2"],
    ),
    GrammarTopic(
        "sl-modal-verbs-a2",
        "Moram, smem ali lahko?",
        "A2",
        "Naklonski izrazi",
        "Ločimo obveznost, dovoljenje in možnost.",
        "Moram plačati pomeni, da je plačilo obvezno. Smem plačati s kartico? "
        "je vprašanje o dovoljenju. Ali lahko plačam s kartico? je pogosto vprašanje "
        "o tem, ali je takšno plačilo mogoče.\n\n"
        "Ni mi treba plačati pomeni, da plačilo ni obvezno. Ne smem plačati pomeni, "
        "da nimam dovoljenja. Ne morem plačati pomeni, da imam oviro.",
        structure="moram / smem + nedoločnik; lahko + osebna glagolska oblika",
        rules=[
            "Za moram in smem stoji nedoločnik: moram podpisati, smem odpreti.",
            "Pri lahko se glagol spreminja z osebo: lahko oddam, lahko oddava, lahko oddamo.",
        ],
        examples=[
            GrammarExample("Ali moram na kuverto napisati tudi svoj naslov?"),
            GrammarExample("Paketa vam ni treba odpreti."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Ali lahko prevzeti paket?",
                "Ali lahko prevzamem paket?",
                "Ko sprašujem zase, ob lahko uporabim prvo osebo ednine.",
            )
        ],
        related=["sl-dative-pronouns-a2", "sl-negative-imperative-a2"],
    ),
    GrammarTopic(
        "sl-comparison-a2",
        "Primernik: lažji kot, cenejši od",
        "A2",
        "Stopnjevanje",
        "S primernikom pridevnika primerjamo dve stvari.",
        "Manjše kolo je lažje kot večje. Za kot lahko ponovimo ime stvari ali ga "
        "izpustimo, če že vemo, o čem govorimo. Primerjamo lahko tudi s predlogom od: "
        "To kolo je lažje od tistega.\n\n"
        "Primernik se ujema s samostalnikom: lažji okvir, lažja čelada, lažje kolo.",
        structure="A je cenejši kot B; A je cenejši od + rodilnik",
        rules=[
            "Nekatere oblike se naučimo v paru: velik – večji, majhen – manjši, dober – boljši.",
            "Pri nekaterih pridevnikih uporabimo bolj: bolj udoben, bolj uporaben.",
        ],
        examples=[
            GrammarExample("Ta sedež je širši od prejšnjega."),
            GrammarExample("Modra čelada je za pet evrov dražja kot bela."),
        ],
        common_mistakes=[
            GrammarMistake(
                "To kolo je bolj lažje.",
                "To kolo je lažje.",
                "Lažje je že primernik, zato ne dodamo besede bolj.",
            )
        ],
        related=["sl-superlative-a2", "sl-adverb-comparison-a2"],
    ),
    GrammarTopic(
        "sl-superlative-a2",
        "Presežnik: najcenejša možnost",
        "A2",
        "Stopnjevanje",
        "S presežnikom izberemo stvar, ki ima med vsemi največ neke lastnosti.",
        "Če primerjamo tri cene, je ena ponudba lahko cenejša od druge, tretja pa je "
        "najcenejša od vseh. Naj- dodamo primerniku: poceni – cenejši – najcenejši.\n\n"
        "Pri stopnjevanju z bolj zamenjamo bolj z najbolj: bolj udoben – najbolj udoben.",
        structure="naj- + primernik; najbolj + pridevnik",
        rules=[
            "Naj- pišemo skupaj s primernikom: najkrajši, najdaljši, najboljši.",
            "Besedo najbolj pišemo ločeno od pridevnika: najbolj primerna pot.",
        ],
        examples=[
            GrammarExample("Katero od teh treh koles je najlažje?"),
            GrammarExample("Za otroka je najvarnejša pot ob reki."),
        ],
        common_mistakes=[
            GrammarMistake(
                "To je naj boljši model.",
                "To je najboljši model.",
                "Naj- in boljši sestavljata eno besedo.",
            )
        ],
        related=["sl-comparison-a2", "sl-adverb-comparison-a2"],
    ),
    GrammarTopic(
        "sl-adverb-comparison-a2",
        "Kako se peljem? Hitreje, počasneje, bolje",
        "A2",
        "Stopnjevanje",
        "S prislovom primerjamo način vožnje ali drugega dejanja.",
        "Pridevnik opisuje stvar: Kolo je hitro. Prislov opisuje dejanje: Vozim hitro. "
        "Če primerjamo vožnji, rečemo: Danes vozim hitreje kot včeraj.\n\n"
        "Pri prislovu se oblika zaradi osebe ali števila ne spremeni: on vozi počasneje, "
        "onidve vozita počasneje, fantje vozijo počasneje.",
        structure="kako? → hitro – hitreje – najhitreje; dobro – bolje – najbolje",
        rules=[
            "Pri gibanju primerjamo tudi razdaljo: daleč – dlje – najdlje.",
            "Pri dejanju ločimo bolje in bolj: bolje vidim, bolj me boli.",
        ],
        examples=[
            GrammarExample("S tem kolesom pridem dlje kot s starim."),
            GrammarExample("Na ravni cesti se Nina pelje najhitreje."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Nina se pelje hitrejša kot prej.",
                "Nina se pelje hitreje kot prej.",
                "Na vprašanje kako se pelje odgovorimo s prislovom hitreje.",
            )
        ],
        related=["sl-comparison-a2", "sl-superlative-a2"],
    ),
    GrammarTopic(
        "sl-future-a2",
        "Prihodnjik: bom kupil, bova šli",
        "A2",
        "Glagolski časi",
        "Prihodnje dejanje izrazimo z obliko bom in deležnikom na -l.",
        "Uporabimo bom, boš, bo; bova, bosta, bosta; bomo, boste, bodo. Deležnik "
        "je enak kot v pretekliku: Včeraj sva šli v kino. Jutri bova šli na koncert.\n\n"
        "Pri glagolu biti za kraj ali lastnost zadostuje oblika bom: Zvečer bom doma. "
        "Dvorana bo polna.",
        structure="bom / boš / bo … + deležnik; ne bom / ne boš / ne bo … + deležnik",
        rules=[
            "Prihodnjik tvorimo pri obeh vidih: gledali bomo film, pogledali bomo napovednik.",
            "Besedo ne pišemo ločeno: ne bom zamudila, ne bova čakali, ne bodo prišli.",
        ],
        examples=[
            GrammarExample("Kdo bo kupil vstopnice za petek?"),
            GrammarExample("Z bratom bova prišla malo prej."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Jutri bom kupiti vstopnico.",
                "Jutri bom kupila vstopnico.",
                "Govorka uporabi žensko obliko deležnika kupila namesto nedoločnika.",
            )
        ],
        related=["sl-past-a2", "sl-aspect-a2", "sl-reflexive-future-a2"],
    ),
    GrammarTopic(
        "sl-reflexive-future-a2",
        "Kje se bomo dobili?",
        "A2",
        "Besedni red",
        "V prihodnjiku postavimo kratko obliko se ali si pred bom, boš, bo …",
        "Če poved začnemo s časom ali krajem, za njim stojita najprej se ali si in "
        "nato pomožni glagol: V petek se bomo dobili. Pred kinom si bomo kupili sok.\n\n"
        "Primerjajmo preteklik in prihodnjik: Včeraj smo se dobili na trgu. "
        "Jutri se bomo dobili pri vhodu.",
        structure="kdaj / kje + se / si + bom / boš / bo … + deležnik",
        rules=[
            "Tudi v vprašanju ostane ta vrstni red: Kje se bova srečala?",
            "Pri zanikanju stoji ne tik pred pomožnim glagolom: Danes se ne bomo videli.",
        ],
        examples=[
            GrammarExample("Po filmu se bom odpeljala domov."),
            GrammarExample("Kateri film si bosta ogledala v soboto?"),
        ],
        common_mistakes=[
            GrammarMistake(
                "Jutri bomo se dobili na trgu.",
                "Jutri se bomo dobili na trgu.",
                "Za besedo jutri pride najprej se in nato bomo.",
            )
        ],
        related=["sl-reflexive-se-a2", "sl-reflexive-si-a2", "sl-future-a2"],
    ),
    GrammarTopic(
        "sl-future-time-a2",
        "Ob osmih, čez eno uro ali do osmih?",
        "A2",
        "Časovni izrazi",
        "Pri dogovoru ločimo uro začetka, čas do dogodka in rok.",
        "Ura je sedem. Film bo ob osmih, torej čez eno uro. Če moramo vstopnice "
        "prevzeti do osmih, jih lahko prevzamemo tudi prej.\n\n"
        "Trajanje izrazimo brez čez: Čakala bom eno uro. Če rečem Prišla bom čez eno "
        "uro, povem, koliko časa bo minilo do mojega prihoda.",
        structure="ob kateri uri? → ob osmih; čez koliko časa? → čez eno uro; do kdaj? → do petka",
        rules=[
            "Za dan dogodka uporabimo v in tožilnik: v petek, v soboto, v nedeljo.",
            "Za rok uporabimo do in rodilnik: do petka, do sobote, do nedelje.",
        ],
        examples=[
            GrammarExample("V soboto se dobimo ob pol osmih.", note="To je ob 7.30 ali 19.30."),
            GrammarExample("Čez deset minut bo konec odmora."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Vstopnice hranimo do soboto.",
                "Vstopnice hranimo do sobote.",
                "Pri roku za predlogom do uporabimo rodilnik.",
            )
        ],
        related=["sl-genitive-a2", "sl-future-a2"],
    ),
]
