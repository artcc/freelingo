"""Standard Slovenian C1 phrases for public and personal exchanges."""

from app.data._types import PhrasebookCategory, PhrasebookEntry

C1_CATEGORIES: list[PhrasebookCategory] = [
    PhrasebookCategory(
        "sl-find-interview-c1",
        "C1",
        "Pogovor za krajevni radio o najdbi v strugi",
        "🎙️",
        [
            PhrasebookEntry(
                "Si ga sam potegnil iz vode ali si ga videl šele na bregu?",
                "Pred snemanjem preverjaš, kateremu delu zgodbe je bil prijatelj priča.",
                "informal",
                "c1-unit-1",
            ),
            PhrasebookEntry(
                "Po čem sklepate, da je bil čoln narejen prav v teh krajih?",
                "Sogovornico prosiš, naj pojasni razloge za svojo oceno izvora.",
                "formal",
                "c1-unit-1",
            ),
            PhrasebookEntry(
                "Po pripovedovanju ribičev naj bi iz peska že pred leti štrlel kos lesa.",
                "Poslušalcem preneseš podatek, ki ga ni v uradnem poročilu.",
                "neutral",
                "c1-unit-1",
            ),
            PhrasebookEntry(
                "Letnico bi za zdaj vzel z rezervo, saj izvidov še nimamo.",
                "Voditelj želi v napovedi navesti natančno starost najdbe.",
                "neutral",
                "c1-unit-1",
            ),
            PhrasebookEntry(
                "Ali vas smemo navesti kot vir ali naj ta podatek še preverimo v muzeju?",
                "Pred objavo se s strokovnjakinjo dogovarjaš o navedbi njenega imena.",
                "formal",
                "c1-unit-1",
            ),
        ],
    ),
    PhrasebookCategory(
        "sl-loan-request-c1",
        "C1",
        "Izposoja starih fotografij za razstavo",
        "🖼️",
        [
            PhrasebookEntry(
                "V imenu društva se na vas obračam s prošnjo za izposojo treh fotografij.",
                "V uvodu uradnega dopisa pojasniš, koga zastopaš in kaj potrebuješ.",
                "formal",
                "c1-unit-2",
            ),
            PhrasebookEntry(
                "Bi nam bili pripravljeni dati na vpogled tudi hrbtno stran posnetkov?",
                "Kustosinjo prosiš za dostop do rokopisnih pripisov.",
                "formal",
                "c1-unit-2",
            ),
            PhrasebookEntry(
                "Če prav razumem, ob prevzemu oba podpiševa zapisnik?",
                "Med pogovorom preverjaš, kako v praksi poteka predaja gradiva.",
                "neutral",
                "c1-unit-2",
            ),
            PhrasebookEntry(
                "Bi ti bilo odveč, če bi te prosila še za seznam imen na fotografiji?",
                "Znanca, ki je že priskrbel posnetke, prosiš za dodatno uslugo.",
                "informal",
                "c1-unit-2",
            ),
            PhrasebookEntry(
                "Saj se že dolgo poznava. Bi vas motilo, če bi se tikala?",
                "Po več skupnih projektih predlagaš manj uraden način nagovarjanja.",
                "neutral",
                "c1-unit-2",
            ),
        ],
    ),
    PhrasebookCategory(
        "sl-exhibition-terms-c1",
        "C1",
        "Usklajevanje stroškov gostujoče razstave",
        "🤝",
        [
            PhrasebookEntry(
                "Pri najemnini smo že na spodnji meji. Bi vam kaj pomagalo obročno plačilo?",
                "Namesto dodatnega popusta ponudiš ugodnejši način plačila.",
                "formal",
                "c1-unit-3",
            ),
            PhrasebookEntry(
                "Če prevzamete prevoz v obe smeri, bomo mi poskrbeli za montažo.",
                "Na predlog o delitvi stroškov odgovoriš s konkretno zavezo.",
                "neutral",
                "c1-unit-3",
            ),
            PhrasebookEntry(
                "Ali za potrditev termina zadošča naročilnica ali potrebujete tudi polog?",
                "Pred odhodom želiš izvedeti, kaj vse je potrebno za dokončno rezervacijo.",
                "formal",
                "c1-unit-3",
            ),
            PhrasebookEntry(
                "Pri varovanju vam žal ne moremo priti naproti. To je zahteva zavarovalnice.",
                "Pojasniš, zakaj pri eni od postavk ni prostora za pogajanja.",
                "formal",
                "c1-unit-3",
            ),
            PhrasebookEntry(
                "Velja, razen če nam zaradi poplav spet zaprejo cesto. Kaj storimo v tem primeru?",
                "S sogovornikom želiš vnaprej rešiti morebitni zaplet pri dostavi.",
                "neutral",
                "c1-unit-3",
            ),
        ],
    ),
    PhrasebookCategory(
        "sl-team-repair-c1",
        "C1",
        "Nesporazum med postavljanjem razstave",
        "🧰",
        [
            PhrasebookEntry(
                "Saj nisi mogla vedeti, da so načrt vmes spremenili.",
                "Pomiriš kolegico, ki si očita napačno razporeditev stojal.",
                "informal",
                "c1-unit-4",
            ),
            PhrasebookEntry(
                "Oprosti, tista pripomba sploh ni letela nate.",
                "Nekdo je tvoje nezadovoljstvo z urnikom razumel kot osebno kritiko.",
                "informal",
                "c1-unit-4",
            ),
            PhrasebookEntry(
                "To pa je novica! Kdaj ste se dogovorili za dodatno odprtje?",
                "Za spremembo izveš tik pred koncem dela in želiš izvedeti več.",
                "neutral",
                "c1-unit-4",
            ),
            PhrasebookEntry(
                "Ne mislim na okvir pri vratih, ampak na tistega nad stopnicami.",
                "Med delom popraviš le podatek o tem, kateri predmet je treba sneti.",
                "neutral",
                "c1-unit-4",
            ),
            PhrasebookEntry(
                "Kaj ko bi za hip odložili orodje in še enkrat skupaj pogledali skico?",
                "Dve skupini si različno razlagata navodila za postavitev.",
                "neutral",
                "c1-unit-4",
            ),
        ],
    ),
    PhrasebookCategory(
        "sl-event-access-c1",
        "C1",
        "Pojasnjevanje pogojev za vstop na festival",
        "🎟️",
        [
            PhrasebookEntry(
                "Če imate vstopnico na telefonu, vam je ni treba natisniti.",
                "Obiskovalec je pred vhodom v skrbeh, ker je papirnato vstopnico pozabil doma.",
                "neutral",
                "c1-unit-5",
            ),
            PhrasebookEntry(
                "Se omejitev nanaša le na večerni program ali tudi na dopoldanske vaje?",
                "Ob prijavi šolske skupine preverjaš obseg starostne omejitve.",
                "formal",
                "c1-unit-5",
            ),
            PhrasebookEntry(
                "Tudi če ostane kak sedež prazen, med snemanjem ne smemo odpirati vrat.",
                "Zamudniku pojasniš, zakaj ga kljub prostim sedežem ne moreš spustiti v dvorano.",
                "neutral",
                "c1-unit-5",
            ),
            PhrasebookEntry(
                "Niso vsi proti zapestnicam. Nekatere moti le to, da so za enkratno uporabo.",
                "Po pogovoru s prostovoljci popraviš preveč splošen povzetek njihovega mnenja.",
                "neutral",
                "c1-unit-5",
            ),
            PhrasebookEntry(
                "Še dobro, da si vprašal. Popust velja šele od tretjega obiska.",
                "Prijatelj je ob drugem obisku računal na nižjo ceno.",
                "informal",
                "c1-unit-5",
            ),
        ],
    ),
    PhrasebookCategory(
        "sl-station-memories-c1",
        "C1",
        "Večer spominov v nekdanji čakalnici",
        "🚂",
        [
            PhrasebookEntry(
                "Če za trenutek zaprem oči, še danes vidim tisto uro nad blagajno.",
                "Pripoved začneš s podrobnostjo, ki se je po letih še živo spominjaš.",
                "neutral",
                "c1-unit-6",
            ),
            PhrasebookEntry(
                "Dotlej sem se z vlakom vozila le podnevi. Tisto noč pa nisem zatisnila očesa.",
                "Prvo nočno potovanje postaviš ob bok prejšnjim izkušnjam.",
                "neutral",
                "c1-unit-6",
            ),
            PhrasebookEntry(
                "In zdaj si predstavljaj: odprem kupe, v njem pa sedi moj učitelj vožnje!",
                "Prijatelju z menjavo časa približaš presenetljivo srečanje.",
                "informal",
                "c1-unit-6",
            ),
            PhrasebookEntry(
                "Takrat se nama še sanjalo ni, da bova tu nekoč delala oba.",
                "Ob skupni fotografiji poveš, kako nepričakovano se je razpletla vajina zgodba.",
                "informal",
                "c1-unit-6",
            ),
            PhrasebookEntry(
                "Kje sem že ostala? Aha, pri tistem kovčku, ki ni bil od nikogar.",
                "Po vprašanju iz občinstva se vrneš na prekinjeno mesto v pripovedi.",
                "neutral",
                "c1-unit-6",
            ),
        ],
    ),
    PhrasebookCategory(
        "sl-trail-hearing-c1",
        "C1",
        "Vodenje razprave o poti čez pašnik",
        "🥾",
        [
            PhrasebookEntry(
                "Lastnika prosita, naj jima pred ogledom pošljemo skico predvidenega prehoda.",
                "Društvu preneseš skupno prošnjo dveh odsotnih udeležencev.",
                "neutral",
                "c1-unit-7",
            ),
            PhrasebookEntry(
                "Če sem vas prav razumela, vas skrbi predvsem to, da bi vrata ostala odprta.",
                "Pred iskanjem rešitve preveriš, kaj najbolj skrbi živinorejko.",
                "formal",
                "c1-unit-7",
            ),
            PhrasebookEntry(
                "Glede smeri poti smo si enotni, razhajamo pa se pri vprašanju vzdrževanja.",
                "Po prvem krogu izjav povzameš, pri čem je dogovor že dosežen.",
                "neutral",
                "c1-unit-7",
            ),
            PhrasebookEntry(
                "Bi obema stranema ustrezalo, da za začetek preizkusimo samozapiralna vrata?",
                "Lastnikoma in predstavnikom pohodnikov ponudiš poskusno rešitev.",
                "formal",
                "c1-unit-7",
            ),
            PhrasebookEntry(
                "V zapisnik vnesimo, da bomo pridobili ponudbe. O nakupu še nismo odločali.",
                "Pred zaključkom seje preprečiš, da bi pripravljalni korak obveljal za naročilo.",
                "formal",
                "c1-unit-7",
            ),
        ],
    ),
]
