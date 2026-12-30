"""Slovenian A1 grammar, spelling and pronunciation."""

from app.data._types import GrammarExample, GrammarMistake, GrammarTopic

A1_GRAMMAR_TOPICS: list[GrammarTopic] = [
    GrammarTopic(
        "sl-alphabet-a1",
        "Slovenska abeceda: od A do Ž",
        "A1",
        "Pisava in izgovor",
        "Preberemo vseh 25 črk in črkujemo ime in priimek.",
        "Slovenščino pišemo od leve proti desni. Primerjaj velike in male črke:\n\n"
        "A a, B b, C c, Č č, D d, E e, F f, G g, H h, I i, J j, K k, L l,\n"
        "M m, N n, O o, P p, R r, S s, Š š, T t, U u, V v, Z z, Ž ž.\n\n"
        "Črke č, š in ž imajo strešico. V abecedi ima vsaka svoje mesto. "
        "Priimek Čuš črkujemo tako: Č – u – š.",
        structure="c, č · s, š · z, ž",
        rules=[
            "Ime, priimek in ime kraja začni z veliko črko: Špela Žagar, Črnomelj.",
            "Strešico napiši tudi na veliko črko: Žiga → ŽIGA.",
            "V tujih imenih lahko vidiš tudi črke q, w, x in y.",
        ],
        examples=[
            GrammarExample("Špela", note="Pet črk: Š – p – e – l – a."),
            GrammarExample("BREŽICE", note="Tudi na tabli z velikimi črkami pišemo Ž."),
        ],
        common_mistakes=[GrammarMistake("CRNOMELJ", "ČRNOMELJ", "Ime kraja se začne s črko Č.")],
        related=["sl-sounds-a1"],
    ),
    GrammarTopic(
        "sl-sounds-a1",
        "Kako zvenijo c, č, s, š, z in ž?",
        "A1",
        "Pisava in izgovor",
        "Poslušamo podobne glasove in poiščemo naglašeni zlog.",
        "Pri c izgovori t in s skupaj kot en glas: cesta. Pri č podobno poveži t in š: "
        "čaj. Zdaj počasi izgovori sok in šok. Pri š so ustnice malo bolj naprej. "
        "Položi prste na vrat. Pri ž v besedi žoga čutiš tresenje, pri š v šola pa ne.\n\n"
        "V besedi je en zlog navadno izrazitejši. V besedi máma je to prvi zlog, "
        "v besedi imé drugi. Znak nad samoglasnikom tu samo kaže naglas.",
        structure="cesta – čaj · sok – šok · zob – žoga",
        rules=[
            "Loči s in z ter š in ž. Pri z in ž glasilki nihata.",
            "Naglas ni vedno na istem mestu. Novo besedo poslušaj in jo ponovi.",
            "V navadnem besedilu pišemo mama in ime brez naglasnih znamenj.",
        ],
        examples=[
            GrammarExample("Čaj ali sok?", note="Najprej izgovori č, nato v besedi sok še s."),
            GrammarExample("Živa šiva.", note="Živa je ime. Šiva pove, kaj Živa dela."),
        ],
        common_mistakes=[
            GrammarMistake("šola in zoga", "šola in žoga", "Žoga se začne z glasom ž.")
        ],
        related=["sl-alphabet-a1"],
    ),
    GrammarTopic(
        "sl-pronouns-biti-a1",
        "Jaz sem, midva sva, mi smo",
        "A1",
        "Glagoli in zaimki",
        "Z glagolom biti se predstavimo sami, v paru ali v skupini.",
        "Za eno osebo uporabljamo ednino, za dve dvojino, za tri ali več pa množino. "
        "Primerjaj: Sem Jan. Z Evo sva tu. Z Evo in Nejcem smo tu.\n\n"
        "Ednina: jaz sem, ti si, on, ona ali ono je.\n"
        "Dvojina: midva ali midve sva, vidva ali vidve sta, onadva ali onidve sta.\n"
        "Množina: mi ali me smo, vi ali ve ste, oni, one ali ona so.",
        structure="sem – si – je · sva – sta – sta · smo – ste – so",
        rules=[
            "Dve ženski zase rečeta midve, dva moška ali moški in ženska pa midva.",
            "Če je jasno, o kom govoriš, lahko zaimek izpustiš: Sem Maja.",
            "Prijatelja tikaš: Si tu? Neznano odraslo osebo navadno vikaš: Ste tu?",
        ],
        examples=[
            GrammarExample("Midve sva Ana in Pia.", note="Ana predstavi sebe in Pio."),
            GrammarExample("Gospod Kos, ste vi na vrsti?", note="Vikamo eno osebo."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Midva smo tu.", "Midva sva tu.", "Za dve osebi v prvi osebi rečemo sva."
            )
        ],
        related=["sl-dual-a1", "sl-present-a1"],
    ),
    GrammarTopic(
        "sl-gender-a1",
        "Spol samostalnika: en brat, ena sestra, eno mesto",
        "A1",
        "Samostalniki",
        "Ločimo moški, ženski in srednji spol.",
        "Pri novi besedi si zapomni tudi spol. Pomaga ti beseda ob njej. Primerjaj: "
        "en brat, ena sestra, eno mesto. Spol imajo tudi besede za stvari, na primer "
        "stol, miza in okno.\n\n"
        "Zadnja črka je dober namig, vendar ni dovolj. Beseda oče je moškega spola, "
        "beseda noč pa ženskega.",
        structure="en stol · ena miza · eno okno",
        rules=[
            "Samostalnik moškega spola se pogosto konča na soglasnik: brat, sin.",
            "Veliko samostalnikov ženskega spola se konča na -a: sestra, mama.",
            "Za srednji spol sta značilni končnici -o in -e: okno, sonce.",
        ],
        examples=[
            GrammarExample("Tu je ena hiša.", note="Hiša je ženskega spola."),
            GrammarExample("Tam je eno kolo.", note="Kolo je srednjega spola."),
        ],
        common_mistakes=[
            GrammarMistake("ena okno", "eno okno", "Ob besedi okno uporabimo obliko eno.")
        ],
        related=["sl-nominative-a1", "sl-adjective-agreement-a1"],
    ),
    GrammarTopic(
        "sl-nominative-a1",
        "Imenovalnik: kdo ali kaj je to?",
        "A1",
        "Skloni",
        "Poimenujemo osebo ali stvar in povemo, kdo kaj dela.",
        "V slovarju najdeš samostalnik v imenovalniku. To obliko uporabiš, ko pokažeš "
        "na sliko in poveš: To je babica. To je hiša.\n\n"
        "Tudi oseba, ki nekaj dela, je navadno v imenovalniku. V povedi »Babica bere« "
        "vprašaj: Kdo bere? Odgovor je babica.",
        structure="Kdo je to? To je stric. · Kaj je to? To je fotografija.",
        rules=[
            "Po osebi vprašaj s kdo, po stvari s kaj.",
            "Ko poveš, kaj je nekdo po poklicu, uporabi imenovalnik: Sara je učiteljica.",
        ],
        examples=[
            GrammarExample("Oče je doma.", note="Kdo je doma? Oče."),
            GrammarExample("To je naša šola.", note="Kaj je to? Šola."),
        ],
        common_mistakes=[
            GrammarMistake("To je sestro.", "To je sestra.", "Osebo poimenujemo v imenovalniku.")
        ],
        related=["sl-gender-a1", "sl-dual-a1", "sl-accusative-a1"],
    ),
    GrammarTopic(
        "sl-dual-a1",
        "Ena sestra, dve sestri, tri sestre",
        "A1",
        "Slovnična števila",
        "V imenovalniku povežemo samostalnik z oblikami je, sta in so.",
        "Poglej, koliko oseb je na sliki. En brat je doma. Dva brata sta doma. "
        "Trije bratje so doma. Pri dveh osebah se spremenita samostalnik in glagol.\n\n"
        "Primerjaj še stvari: en stol, dva stola, trije stoli; ena miza, dve mizi, "
        "tri mize; eno okno, dve okni, tri okna.",
        structure="sestra je · sestri sta · sestre so",
        rules=[
            "V teh primerih uporabimo dva za moški spol, dve za ženski in srednji spol.",
            "Tudi dve imeni, povezani z in, zahtevata dvojino: Ana in Rok sta tu.",
            "Ko govoriš o sebi in še eni osebi, reci sva: Ana in jaz sva tu.",
        ],
        examples=[
            GrammarExample("To sta moja starša.", note="Govorim o dveh osebah."),
            GrammarExample("Tri okna so odprta.", note="Pri treh oknih uporabimo množino."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Dve sestri so tu.", "Dve sestri sta tu.", "Za dve sestri uporabimo sta."
            )
        ],
        related=["sl-pronouns-biti-a1", "sl-nominative-a1", "sl-quantities-a1"],
    ),
    GrammarTopic(
        "sl-present-a1",
        "Sedanjik: delam, delava, delamo",
        "A1",
        "Glagoli",
        "Povemo, kaj delamo zdaj in kaj delamo vsak dan.",
        "V slovarju piše delati. Ko govoriš o sebi, rečeš delam. Če govoriš o sebi in še "
        "eni osebi, rečeš delava. Za večjo skupino uporabiš delamo.\n\n"
        "Ednina: delam, delaš, dela. Dvojina: delava, delata, delata. "
        "Množina: delamo, delate, delajo. Podobno gre pri glagolu kuhati: kuham, "
        "kuhaš, kuha, kuhava, kuhata, kuhata, kuhamo, kuhate, kuhajo.",
        structure="jaz delam · midve delava · me delamo",
        rules=[
            "Za vidva in onadva je oblika enaka: vidva delata, onadva delata.",
            "Ob glagolu si zapomni še prvo osebo: delati – delam, brati – berem.",
            "Sedanjik uporabimo tudi za navado: Vsak večer berem.",
        ],
        examples=[
            GrammarExample("Zdaj kuhava.", note="Kuham jaz in še ena oseba."),
            GrammarExample("Otroci se igrajo.", note="Glagol je v množini."),
        ],
        common_mistakes=[
            GrammarMistake("Vidve kuhate.", "Vidve kuhata.", "Ob zaimku vidve uporabimo dvojino.")
        ],
        related=["sl-pronouns-biti-a1", "sl-dual-a1", "sl-negation-a1"],
    ),
    GrammarTopic(
        "sl-possessives-a1",
        "Čigav je ključ? Moj, najin ali naš?",
        "A1",
        "Zaimki",
        "Povemo, komu pripada predmet, in vprašamo po lastniku.",
        "Če je ključ samo tvoj, rečeš: »To je moj ključ.« Če ga imata skupaj s sestro, "
        "rečeš: »To je najin ključ.« Če ga uporablja vsa družina, lahko rečeš: "
        "»To je naš ključ.«\n\n"
        "Oblika je odvisna tudi od predmeta: moj ključ, moja torba, moje kolo. "
        "Enako izbiramo pri vprašanjih: čigav ključ, čigava torba, čigavo kolo.",
        structure="jaz → moj · midva, midve → najin · mi, me → naš",
        rules=[
            "Za enega sogovornika, ki ga tikaš, uporabi tvoj, tvoja ali tvoje.",
            "Za dva sogovornika uporabi vajin, za skupino ali ob vikanju pa vaš.",
            "Primerjaj še: Markova soba je njegova, Anina soba je njena.",
        ],
        examples=[
            GrammarExample("Je to tvoja postelja?", note="Postelja je ženskega spola."),
            GrammarExample("To je najino stanovanje.", note="Tu živiva dva. Stanovanje je eno."),
        ],
        common_mistakes=[GrammarMistake("moj kolo", "moje kolo", "Kolo je srednjega spola.")],
        related=["sl-gender-a1", "sl-dual-a1", "sl-questions-a1"],
    ),
    GrammarTopic(
        "sl-questions-a1",
        "Ali si doma? Kje si?",
        "A1",
        "Vprašanja",
        "Ločimo vprašanje za potrditev od vprašanja po podatku.",
        "Če želiš preveriti, ali je prijatelj doma, vprašaj »Ali si doma?« "
        "V pogovoru lahko rečeš tudi »Si doma?« Odgovor je lahko samo ja ali ne.\n\n"
        "Če želiš izvedeti kaj več, začni z vprašalnico: Kje si? Kdo je tam? "
        "Kaj delaš? Kako si?",
        structure="Ali + glagol …? · vprašalnica + glagol …?",
        rules=[
            "Za kraj uporabi kje, za osebo kdo, za dejavnost pa kaj delaš.",
            "V vprašanju »Kje je ključ?« postavi glagol takoj za vprašalnico.",
            "Na koncu zapisanega vprašanja stoji vprašaj.",
        ],
        examples=[
            GrammarExample("Ali je soba prosta? – Ja.", note="Preverjam, ali je soba prosta."),
            GrammarExample("Kje je kuhinja? – Tam.", note="Sprašujem po prostoru."),
        ],
        common_mistakes=[
            GrammarMistake("Kje ključ je?", "Kje je ključ?", "Za besedo kje postavi glagol je.")
        ],
        related=["sl-possessives-a1", "sl-negation-a1", "sl-direction-a1"],
    ),
    GrammarTopic(
        "sl-numbers-a1",
        "Številke na telefonu in na vratih",
        "A1",
        "Števniki",
        "Štejemo do dvajset in beremo telefonske številke.",
        "Začni z nič. Štej: ena, dve, tri, štiri, pet, šest, sedem, osem, devet, deset. "
        "Nadaljuj: enajst, dvanajst, trinajst, štirinajst, petnajst, šestnajst, "
        "sedemnajst, osemnajst, devetnajst, dvajset.\n\n"
        "Telefonsko številko lahko poveš po števkah. Za začetek 031 reci nič, tri, ena. "
        "Pri številki sobe 12 navadno rečeš dvanajst.",
        structure="04 → nič, štiri · 14 → štirinajst · 20 → dvajset",
        rules=[
            "Ko bereš števko 1 samo zase, reci ena. Pred samostalnikom izberi en, ena ali eno.",
            "Pri narekovanju telefonske številke preberi tudi ničlo na začetku.",
        ],
        examples=[
            GrammarExample("Soba številka osem.", note="Na vratih piše 8."),
            GrammarExample("Koda je dve, nič, pet.", note="Vsako števko kode 205 povem posebej."),
        ],
        common_mistakes=[
            GrammarMistake("dva najst", "dvanajst", "Število 12 pišemo z eno besedo.")
        ],
        related=["sl-time-a1", "sl-quantities-a1"],
    ),
    GrammarTopic(
        "sl-time-a1",
        "Koliko je ura? Ob kateri uri?",
        "A1",
        "Čas",
        "Preberemo uro in se dogovorimo za dan in čas srečanja.",
        "Na vprašanje »Koliko je ura?« odgovori »Ura je osem.« Če poveš, kdaj se "
        "nekaj začne, reci »Tečaj je ob osmih.« Nauči se celih izrazov: ob enih, "
        "ob dveh, ob treh, ob štirih, ob petih, ob šestih, ob sedmih, ob osmih, "
        "ob devetih, ob desetih.\n\n"
        "Pri pol ure gledamo naslednjo polno uro: ob pol devetih pomeni ob 8.30 "
        "ali ob 20.30. Dodaj zjutraj ali zvečer, če čas ni jasen.",
        structure="Ura je pet. · Tečaj je ob petih. · Ob pol šestih je odmor.",
        rules=[
            "Za dan srečanja reci v ponedeljek, v sredo ali v soboto.",
            "Dan in uro lahko povežeš: v sredo ob šestih zvečer.",
        ],
        examples=[
            GrammarExample("Danes delam ob dveh.", note="Povem, kdaj delam."),
            GrammarExample("Ura je pol osmih zjutraj.", note="Na uri je 7.30."),
        ],
        common_mistakes=[
            GrammarMistake("Tečaj je ob pet.", "Tečaj je ob petih.", "Za 5.00 rečemo ob petih.")
        ],
        related=["sl-numbers-a1", "sl-questions-a1"],
    ),
    GrammarTopic(
        "sl-negation-a1",
        "Ne delam, nisem, nimam",
        "A1",
        "Glagoli",
        "Zanikamo trditev in popravimo podatek o urniku.",
        "Pri večini glagolov postavimo ne pred glagol: delam – ne delam, "
        "kuhava – ne kuhava, berejo – ne berejo.\n\n"
        "Glagol biti ima posebne oblike: nisem, nisi, ni; nisva, nista, nista; "
        "nismo, niste, niso. Tudi pri imeti uporabimo eno besedo: imam – nimam, "
        "imaš – nimaš, ima – nima.",
        structure="Danes delam. → Danes ne delam. · Sem doma. → Nisem doma.",
        rules=[
            "Kratek odgovor ne loči z vejico od cele povedi: Ne, danes ne delam.",
            "Za dve osebi reci nisva ali nista: Midve nisva doma.",
            "Izraz nimam časa si zapomni kot celoto.",
        ],
        examples=[
            GrammarExample("V petek ne delava.", note="Oba imava prost dan."),
            GrammarExample("Ne, danes ni sreda.", note="Popravim napačen dan."),
        ],
        common_mistakes=[
            GrammarMistake("Jaz ne sem doma.", "Jaz nisem doma.", "Namesto »ne sem« reci »nisem«.")
        ],
        related=["sl-pronouns-biti-a1", "sl-present-a1", "sl-modals-a1"],
    ),
    GrammarTopic(
        "sl-accusative-a1",
        "Tožilnik: koga ali kaj vidim?",
        "A1",
        "Skloni",
        "Poimenujemo osebo ali stvar, ki jo vidimo, iščemo ali kupujemo.",
        "Primerjaj: To je hruška. Kupim hruško. V prvi povedi stvar poimenujem, "
        "v drugi povem, kaj kupim. Vprašam se: Kaj kupim? Hruško.\n\n"
        "Za osebo vprašam: Koga vidim? Vidim sestro. Vidim brata. "
        "Pri moškem spolu je pomembno, ali govorimo o živem bitju ali o stvari.",
        structure="sestra → sestro · brat → brata · kruh → kruh · jabolko → jabolko",
        rules=[
            "Pri besedah ženskega spola na -a v ednini navadno zamenjaj -a z -o: voda → vodo.",
            "Pri moškem spolu primerjaj živo in neživo: vidim prijatelja, vidim stol.",
            "Pri srednjem spolu je tožilnik ednine enak imenovalniku: jem jabolko.",
        ],
        examples=[
            GrammarExample("Čakam prijateljico.", note="Koga čakam? Prijateljico."),
            GrammarExample("Pijem čaj.", note="Kaj pijem? Čaj."),
        ],
        common_mistakes=[GrammarMistake("Kupim banana.", "Kupim banano.", "Kaj kupim? Banano.")],
        related=["sl-nominative-a1", "sl-adjective-agreement-a1", "sl-direction-a1"],
    ),
    GrammarTopic(
        "sl-adjective-agreement-a1",
        "Majhen sok, majhna kava, majhno jabolko",
        "A1",
        "Pridevniki",
        "Z obliko pridevnika pokažemo, katero stvar opisujemo.",
        "Pridevnik se ujema s samostalnikom v spolu, številu in sklonu. Začni z "
        "vprašanji: Kakšen je čaj? Topel. Kakšna je juha? Topla. Kakšno je mleko? Toplo.\n\n"
        "Zdaj naroči jed: Juha je topla. – Želim toplo juho. Pri ženskem spolu "
        "se tu spremenita obe besedi.",
        structure="topel čaj → topel čaj · topla juha → toplo juho · toplo mleko → toplo mleko",
        rules=[
            "Pri opisu hrane v ednini primerjaj svež kruh, sveža hruška, sveže jabolko.",
            "V tožilniku reci: Kupim svež kruh, svežo hruško in sveže jabolko.",
            "Za dve stvari primerjaj: dva velika soka, dve veliki kavi.",
        ],
        examples=[
            GrammarExample("Prosim za veliko kavo.", note="Kakšno kavo? Veliko."),
            GrammarExample("Mleko je hladno.", note="Mleko je srednjega spola."),
        ],
        common_mistakes=[
            GrammarMistake("Pijem mrzla vodo.", "Pijem mrzlo vodo.", "Ob vodo stoji oblika mrzlo.")
        ],
        related=["sl-gender-a1", "sl-accusative-a1", "sl-quantities-a1"],
    ),
    GrammarTopic(
        "sl-quantities-a1",
        "Koliko? Naročilo in cena",
        "A1",
        "Števniki",
        "Naročimo eno, dve, tri ali štiri stvari in preverimo ceno.",
        "Pri naročilu si predstavljaj, da je pred besedami glagol želim. "
        "Rečeš lahko samo »En sendvič in eno kavo, prosim.« Za dva naročiš "
        "»Dva sendviča in dve kavi, prosim.«\n\n"
        "Ko slišiš ceno, bodi pozoren na obliko besede evro: en evro, dva evra, "
        "tri evre, štiri evre. Za višje zneske si zapomni še pet evrov in deset evrov.",
        structure="en sok, dva soka, tri sokove · eno kavo, dve kavi, tri kave",
        rules=[
            "Pri naročilu uporabi tožilnik: ena kava je na mizi, naročim pa eno kavo.",
            "Pri dveh ohrani dvojino: dve jabolki, dve banani, dva čaja.",
            "Za eno stvar vprašaj »Koliko stane?«, za dve stvari pa »Koliko staneta?«.",
        ],
        examples=[
            GrammarExample("Tri sendviče, prosim.", note="Naročam za tri osebe."),
            GrammarExample("Koliko staneta dve kavi?", note="Zanima me skupna cena."),
        ],
        common_mistakes=[
            GrammarMistake("Dva kavi, prosim.", "Dve kavi, prosim.", "Kava je ženskega spola.")
        ],
        related=["sl-numbers-a1", "sl-dual-a1", "sl-accusative-a1"],
    ),
    GrammarTopic(
        "sl-iti-a1",
        "Grem, greva, gremo",
        "A1",
        "Glagoli",
        "Z glagolom iti povemo, kdo je na poti.",
        "V slovarju poišči iti, v sedanjiku pa uporabi oblike z gre-. "
        "Ednina: grem, greš, gre. Dvojina: greva, gresta, gresta. "
        "Množina: gremo, greste, gredo. Za tretjo osebo množine lahko poleg oblike "
        "gredo slišiš tudi obliko grejo.",
        structure="Jaz grem peš. · Midva greva peš. · Mi gremo peš.",
        rules=[
            "Če gresta na pot ti in prijatelj, reci greva. Če govoriš o dveh drugih, reci gresta.",
            "Ob vikanju vprašaj: Greste tudi vi?",
            "Tudi za vozilo lahko uporabiš iti: Ta vlak gre v Kranj.",
        ],
        examples=[
            GrammarExample("Greva peš?", note="Prijatelju predlagam skupno pot."),
            GrammarExample("Avtobusa gresta naravnost.", note="Govorim o dveh avtobusih."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Mi greva peš.", "Mi gremo peš.", "Za skupino z zaimkom mi rečemo gremo."
            )
        ],
        related=["sl-present-a1", "sl-dual-a1", "sl-direction-a1"],
    ),
    GrammarTopic(
        "sl-direction-a1",
        "Kje si in kam greš?",
        "A1",
        "Smer in kraj",
        "Vprašamo po cilju poti in sledimo kratkim navodilom.",
        "Kje sprašuje po kraju: Kje si? Doma. Kam sprašuje po cilju: Kam greš? "
        "Domov. Primerjaj tudi: Postaja je na levi. Pri semaforju zaviješ levo.\n\n"
        "Za cilj poti lahko uporabiš v ali na in tožilnik. Zapomni si zveze "
        "skupaj s krajem: v mesto, v Ljubljano, v šolo, na trg, na postajo, na pošto.",
        structure="Kje? Tu, tam, doma. · Kam? Levo, desno, domov, na postajo.",
        rules=[
            "Pri cilju na -a pogosto slišiš -o: Ljubljana → v Ljubljano, postaja → na postajo.",
            "Za pot brez ovinka reci naravnost. Za spremembo smeri reci levo ali desno.",
        ],
        examples=[
            GrammarExample("Kam gre ta vlak? – V Novo mesto.", note="Sprašujem po cilju."),
            GrammarExample(
                "Najprej greš naravnost, potem zaviješ desno.", note="Pot ima dva dela."
            ),
        ],
        common_mistakes=[
            GrammarMistake("Grem na postaja.", "Grem na postajo.", "Za cilj uporabimo tožilnik.")
        ],
        related=["sl-questions-a1", "sl-accusative-a1", "sl-iti-a1"],
    ),
    GrammarTopic(
        "sl-coordination-a1",
        "In, ali, ampak",
        "A1",
        "Povezovanje povedi",
        "Povežemo dva koraka, ponudimo izbiro ali opozorimo na razliko.",
        "Z in povežeš, kar sodi skupaj: Grem na pošto in na trg. Z ali ponudiš "
        "možnosti: Greš na pošto ali na trg? Z ampak poveš nekaj, kar je v nasprotju "
        "s pričakovanjem: Postaja je blizu, ampak pot je zaprta.",
        structure="A in B · A ali B · A, ampak B",
        rules=[
            "Za vrstni red lahko dodaš najprej in potem: Najprej levo in potem desno.",
            "Pred »ampak« napiši vejico. V zvezah »levo in desno« in »levo ali desno« je ni.",
        ],
        examples=[
            GrammarExample("Greva peš ali z avtobusom?", note="Izbirava način prevoza."),
            GrammarExample("Vlak je tu, ampak vrata so zaprta.", note="Ne moremo vstopiti."),
        ],
        common_mistakes=[
            GrammarMistake("Grem peš ampak počasi.", "Grem peš, ampak počasi.", "Manjka vejica.")
        ],
        related=["sl-iti-a1", "sl-direction-a1"],
    ),
    GrammarTopic(
        "sl-modals-a1",
        "Kaj potrebujem in kaj moram narediti?",
        "A1",
        "Glagoli",
        "Izrazimo potrebo, željo ali obveznost.",
        "Če potrebuješ stvar, jo poimenuj: Potrebujem vodo. Če želiš kaj narediti, "
        "uporabi želim in nedoločnik: Želim počivati. Če je nekaj nujno, "
        "uporabi moram: Moram počivati.\n\n"
        "Primerjaj: moram iti, moraš iti, morava iti, morate iti. "
        "Prvi glagol pove, kdo nekaj mora, drugi ostane v nedoločniku.",
        structure="potrebujem + kaj · želim ali moram + nedoločnik",
        rules=[
            "Za ime stvari uporabi tožilnik: Potrebujem odejo.",
            "Za dejanje v knjižnem jeziku uporabi cel nedoločnik: moram piti, želim spati.",
            "Ko nečesa ne zmoreš, reci ne morem: Ne morem hoditi.",
        ],
        examples=[
            GrammarExample("Morava domov.", note="Ko je cilj jasen, lahko izpustimo iti."),
            GrammarExample("Želim govoriti z zdravnikom.", note="Povem, kaj želim narediti."),
        ],
        common_mistakes=[
            GrammarMistake("Moram počivam.", "Moram počivati.", "Za moram uporabi nedoločnik.")
        ],
        related=["sl-accusative-a1", "sl-negation-a1", "sl-requests-a1"],
    ),
    GrammarTopic(
        "sl-requests-a1",
        "Lahko pomagate, prosim?",
        "A1",
        "Vprašanja",
        "Prosimo za pomoč, prosimo za dovoljenje in izberemo tikanje ali vikanje.",
        "Za prošnjo uporabi lahko in glagol v sedanjiku. Prijatelja vprašaš "
        "»Lahko odpreš okno?« Neznano osebo vikaš: »Lahko odprete okno?«\n\n"
        "Če želiš dovoljenje zase, uporabi prvo osebo: Lahko odprem okno? "
        "Če sta dva, vprašaj: Lahko sedeva?",
        structure="Lahko sedem? · Lahko sedeva? · Lahko pomagate?",
        rules=[
            "Ob lahko izberi obliko glede na to, kdo naj kaj naredi: pokličem, pokličeš, pokličete.",
            "Prošnjo lahko začneš z oprostite ali ji dodaš prosim.",
        ],
        examples=[
            GrammarExample("Lahko tukaj počakam?", note="Prosim za dovoljenje zase."),
            GrammarExample("Lahko pokličete zdravnika, prosim?", note="Osebo vikam."),
        ],
        common_mistakes=[
            GrammarMistake("Lahko vi pomagati?", "Lahko vi pomagate?", "Ob vi stoji pomagate.")
        ],
        related=["sl-pronouns-biti-a1", "sl-questions-a1", "sl-modals-a1"],
    ),
    GrammarTopic(
        "sl-pain-a1",
        "Boli me glava, bolita me nogi",
        "A1",
        "Zdravje in počutje",
        "Opišemo bolečino in vprašamo drugo osebo, kako se počuti.",
        "Za svojo bolečino uporabi me. Če vprašaš prijatelja, uporabi te. "
        "Če osebo vikaš, uporabi vas: Kaj vas boli?\n\n"
        "Del telesa je v imenovalniku. Od njega je odvisna oblika glagola: "
        "Boli me zob. Bolita me dva zoba. Bolijo me zobje.",
        structure="Boli me glava. · Glava me boli. · Kaj te boli?",
        rules=[
            "Če začneš z delom telesa, postavi me takoj za njim: Desna roka me boli.",
            "Ko govoriš o obeh nogah, lahko rečeš Obe nogi me bolita.",
            "Za splošno počutje reci: Dobro se počutim ali Slabo se počutim.",
        ],
        examples=[
            GrammarExample("Ali te boli trebuh?", note="Prijatelja vprašam po bolečini."),
            GrammarExample("Že ves dan me boli grlo.", note="Povem tudi, kako dolgo traja težava."),
        ],
        common_mistakes=[GrammarMistake("Boli me glavo.", "Boli me glava.", "Kaj me boli? Glava.")],
        related=["sl-nominative-a1", "sl-dual-a1", "sl-requests-a1"],
    ),
]
