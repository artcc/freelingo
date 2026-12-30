"""Slovak C2 grammar and pragmatics in conversation, narration and public discourse."""

from app.data._types import GrammarExample, GrammarMistake, GrammarTopic

C2_GRAMMAR_TOPICS: list[GrammarTopic] = [
    GrammarTopic(
        "sk-ironic-echo-c2",
        "To je tá tvoja skratka? Ironické zopakovanie slov",
        "C2",
        "Irónia a humor",
        "Porovnaj pôvodný sľub s tým, čo má hovoriaci pred očami.",
        "Slovami „to je tá tvoja…“ môžeme niečo spoznávať, ale aj pripomenúť druhému "
        "jeho vlastné slová. Ak sa po údajnej skratke vlečieme už hodinu, otázkou mu "
        "dávame najavo, ako ďaleko má jeho odhad od skutočnosti.",
        rules=[
            "Všímaj si, ktoré pomenovanie preberá hovoriaci od svojho spoločníka.",
            "V správe bez počuteľného dôrazu naznač rozpor krátkym opisom situácie.",
        ],
        examples=[
            GrammarExample(
                "Tak toto je tá tvoja ľahká prechádzka? Už mi dochádza dych!",
                note="Turista vracia kamarátovi jeho opis trasy.",
            ),
            GrammarExample(
                "Tomu hovorím dôkladná príprava! Lístky som nechala doma.",
                note="Hovoriaca si uťahuje sama zo seba.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Keď som presolil polievku, slovami „Ty si ale kuchár!“ ma pochválila.",
                "Keď som presolil polievku, slovami „Ty si ale kuchár!“ ma podpichla.",
                "Pri nevydarenom jedle vyznieva zdanlivá pochvala skôr ako žart na môj účet.",
            ),
        ],
        related=["sk-este-chybalo-c2", "sk-understatement-c2"],
    ),
    GrammarTopic(
        "sk-este-chybalo-c2",
        "To mi ešte chýbalo! Dve čítania tej istej vety",
        "C2",
        "Irónia a humor",
        "Rozlíš doplnenie chýbajúcej veci od nevítanej komplikácie.",
        "Keď niekto nájde poslednú súčiastku, veta „To mi ešte chýbalo!“ môže vyjadriť "
        "úľavu. Pri ďalšej poruche tým istým zvolaním dáva najavo rozladenie. V spojení "
        "„už len to mi chýbalo, aby…“ často rozvádza práve nevítanú možnosť.",
        rules=[
            "Zisti, či sa situácia vyriešila, alebo pribudla ďalšia nepríjemnosť.",
            "Datívom mi, ti, nám či vám označ, koho sa nová okolnosť týka.",
        ],
        examples=[
            GrammarExample(
                "Našla si aj vrchnák? Výborne, presne to mi ešte chýbalo do súpravy.",
                note="Vrchnák doplnil neúplnú súpravu.",
            ),
            GrammarExample(
                "Už len to nám chýbalo, aby sa nám pred odchodom pokazil výťah!",
                note="S kuframi budeme musieť ísť po schodoch.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Už len to nás chýbalo, aby začalo liať!",
                "Už len to nám chýbalo, aby začalo liať!",
                "Aj v ironickom zvolaní sa pýtame, komu čo chýbalo.",
            ),
        ],
        related=["sk-ironic-echo-c2", "sk-idiom-dative-c2"],
    ),
    GrammarTopic(
        "sk-understatement-c2",
        "Nebol práve nadšený: zdržanlivý zápor",
        "C2",
        "Irónia a humor",
        "Odhadni silu hodnotenia podľa toho, čo po ňom nasleduje.",
        "Spojenie záporu s časticou „práve“ umožňuje podať ostrú kritiku tlmene. "
        "„Nebolo tam práve teplo“ môže pri zamrznutej vode v pohári pôsobiť komicky. "
        "Bez podobnej opory by sme z vety ťažko určili, aká veľká zima tam bola.",
        rules=[
            "Rozlišuj hodnotiace „nebol práve milý“ a časové „práve nebol doma“.",
            "Pri prerozprávaní nezosilňuj hodnotenie nad mieru, ktorú dokladá situácia.",
        ],
        examples=[
            GrammarExample(
                "Nebola to práve drobnosť. Oprava nás stála polovicu úspor.",
                note="Konkrétna suma dáva vyniknúť zľahčeniu.",
            ),
            GrammarExample(
                "Keď uvidel účet, nebol práve nadšený, ale bez slova zaplatil.",
                note="Cítiť nevôľu, jej presnú mieru pozná len on.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Povedala, že nebol práve zhovorčivý, takže celý večer mlčal.",
                "Povedala, že nebol práve zhovorčivý, takže toho zrejme veľa nenahovoril.",
                "Zdržanlivé hodnotenie nevylučuje, že občas niečo povedal.",
            ),
        ],
        related=["sk-ironic-echo-c2", "sk-corrective-negation-c2"],
    ),
    GrammarTopic(
        "sk-quotation-polyphony-c2",
        "Cudzí výraz vo vlastnej vete",
        "C2",
        "Hlasy v texte",
        "Oddeľ slová citovanej osoby od hodnotenia autora správy.",
        "Veta môže byť zostavená redaktorkou a pritom obsahovať presné slová hosťa. "
        "Úvodzovky vymedzujú prevzatú časť. Keďže môžu naznačovať aj odstup či iróniu, "
        "pri spornom pomenovaní sa oplatí výslovne uviesť, kto ho použil.",
        rules=[
            "Do úvodzoviek vlož len výraz, ktorého znenie vieš doložiť.",
            "V hovorenom prejave ohranič prevzaté slová napríklad vsuvkou „citujem“.",
        ],
        examples=[
            GrammarExample(
                "To, čo starosta nazval „kozmetickou úpravou“, si vyžiada uzáveru mosta.",
                note="Pomenovanie patrí starostovi, údaj o uzávere dopĺňa redaktorka.",
            ),
            GrammarExample(
                "Podľa poroty bol záver, citujem, „odvážny až na hranicu únosnosti“.",
                note="Poslucháč počuje, kde sa začína doslovne prevzaté hodnotenie.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Porota označila film za „rozvláčny“, ak si dobre spomínam na zmysel jej slov.",
                "Ak si dobre spomínam, porote sa film zdal pridlhý.",
                "Ak si pamätáš iba zmysel vyjadrenia, neprezentuj svoju skratku ako citát.",
            ),
        ],
        related=["sk-parenthetical-vraj-c2", "sk-free-indirect-voice-c2"],
    ),
    GrammarTopic(
        "sk-parenthetical-vraj-c2",
        "Vraj a ktovie: od sprostredkovania k pochybnosti",
        "C2",
        "Hlasy v texte",
        "Rozpoznaj, kedy hovoriaci správu len tlmočí a kedy ju spochybňuje.",
        "Častica „vraj“ môže stáť aj uprostred vety. Sama osebe ešte neznamená, že "
        "hovoriaci správe neverí. V krátkej ozvene „Vraj načas!“ však často uvádza "
        "tvrdenie, proti ktorému vzápätí postaví vlastnú skúsenosť.",
        rules=[
            "Pri určovaní odstupu sleduj aj následnú otázku, námietku či protidôkaz.",
            "Ak musí byť zdroj jednoznačný, uveď meno alebo funkciu hovoriaceho.",
        ],
        examples=[
            GrammarExample(
                "Vlak má vraj desať minút meškanie. Volala mi Zuzka zo stanice.",
                note="Hovoriaci uvádza, odkiaľ má správu.",
            ),
            GrammarExample(
                "Vraj bez čakania! Ktovie, kedy tu bol naposledy. Stojím tu už hodinu.",
                note="Vlastná skúsenosť vyvracia prevzaté uistenie.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Povedal „Prídu vraj v nedeľu“, čiže ich príchod spochybnil.",
                "Povedal „Prídu vraj v nedeľu“, čiže tlmočil správu o ich príchode.",
                "Na záver o nedôvere by sme potrebovali ďalší signál.",
            ),
        ],
        related=["sk-quotation-polyphony-c2", "sk-ironic-echo-c2"],
    ),
    GrammarTopic(
        "sk-free-indirect-voice-c2",
        "Polopriama reč: otázka postavy v rozprávaní",
        "C2",
        "Hlasy v texte",
        "Zachyť okamih, keď sa do rozprávania v tretej osobe ozve postava.",
        "V polopriamej reči môže rozprávač hovoriť o postave v tretej osobe, no výber "
        "slov, zvolania či otázky vyjadrujú jej prežívanie. Výrazy „teraz“ a „zajtra“ "
        "sa vtedy môžu viazať na okamih, ktorý práve prežíva postava.",
        rules=[
            "Skús vetu vysloviť v prvej osobe z pohľadu postavy a uprav zámená.",
            "Pri zmene osoby zachovaj pochybnosť, odhodlanie aj časový odstup.",
        ],
        examples=[
            GrammarExample(
                "Hana zastala pred dverami. Čo im teraz povie? Veď jej aj tak neuveria!",
                note="Hana by si povedala: „Veď mi aj tak neuveria!“",
            ),
            GrammarExample(
                "Šimon si nachystal tretry. Zajtra im konečne ukáže, čo v ňom je!",
                note="Odhodlanie patrí Šimonovi: „Zajtra im konečne ukážem, čo vo mne je!“",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Hana si pomyslela: „Čo im teraz povie? Veď jej aj tak neuveria!“",
                "Hana si pomyslela: „Čo im teraz poviem? Veď mi aj tak neuveria!“",
                "Ak Hana v priamej reči myslí na seba, treba zmeniť aj sloveso, aj zámeno.",
            ),
        ],
        related=["sk-quotation-polyphony-c2", "sk-reference-repair-c2"],
    ),
    GrammarTopic(
        "sk-corrective-negation-c2",
        "Nie zákaz, ale obmedzenie: oprava pomenovania",
        "C2",
        "Významová presnosť",
        "Zameraj zápor na sporné slovo a ponechaj v platnosti zvyšok výpovede.",
        "Keď sa o rozhodnutí hovorí ako o zákaze, môžeme namietnuť: „Nie zákaz, ale "
        "obmedzenie.“ Takáto skrátená oprava sa opiera o predchádzajúcu vetu. V zápisnici "
        "rozviň obe časti, najmä ak sa líšia aj tým, na koho sa opatrenie vzťahuje.",
        rules=[
            "V spojení „nie X, ale Y“ postav oproti sebe výrazy s rovnakou vetnou úlohou.",
            "Ak opravuješ len dôvod rozhodnutia, zopakuj predložku pri oboch dôvodoch.",
        ],
        examples=[
            GrammarExample(
                "Rokovanie odložili nie pre nízku účasť, ale pre chýbajúci posudok.",
                note="Odklad je nesporný, opravuje sa jeho dôvod.",
            ),
            GrammarExample(
                "Výbor návrh nezamietol, iba odložil hlasovanie o ňom.",
                note="Oprava ponecháva výsledok hlasovania otvorený.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Odvolali sa nie proti sume, ale spôsobu výpočtu.",
                "Odvolali sa nie proti sume, ale proti spôsobu výpočtu.",
                "Zopakovaním predložky zreteľne vymedzíš oba predmety odvolania.",
            ),
        ],
        related=["sk-focus-particles-c2", "sk-public-repair-c2"],
    ),
    GrammarTopic(
        "sk-focus-particles-c2",
        "Len, aj a až: dosah častice",
        "C2",
        "Významová presnosť",
        "Porovnaj, čo sa zmení presunutím častice pred iný vetný člen.",
        "Veta „Len Eva poslala návrh rade“ vymedzuje odosielateľov. Vo vete „Eva poslala "
        "návrh len rade“ je obmedzený okruh adresátov. V reči pomáha dôraz, v písomnej "
        "dohode je bezpečnejšie oprieť sa o slovosled a výslovný protiklad.",
        rules=[
            "Časticu umiestni čo najbližšie pred výraz, ktorý má byť v centre pozornosti.",
            "Pri časovom údaji rozlišuj „aj v piatok“ a „až v piatok“.",
        ],
        examples=[
            GrammarExample(
                "Pripomienky poslali aj nájomníci, hoci sa pôvodne ozvali iba vlastníci.",
                note="K pôvodnej skupine sa pridali ďalší odosielatelia.",
            ),
            GrammarExample(
                "Nájomníci poslali aj fotografie, nielen písomné pripomienky.",
                note="Rozširuje sa zoznam odoslaných materiálov.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Len správca rozoslal pozvánku členom, hosťom ju neposlal.",
                "Správca rozoslal pozvánku len členom, hosťom ju neposlal.",
                "Ak chceš obmedziť okruh pozvaných, viaž „len“ na členov, nie na správcu.",
            ),
        ],
        related=["sk-corrective-negation-c2", "sk-reference-repair-c2"],
    ),
    GrammarTopic(
        "sk-reference-repair-c2",
        "Svoj, jej, jeho: komu patrí návrh?",
        "C2",
        "Významová presnosť",
        "Pri zmene podmetu prever, na koho odkazuje privlastňovacie zámeno.",
        "Vo vete „Lea požiadala Martu, aby predložila svoj návrh“ je podmetom vedľajšej "
        "vety Marta. Jej patrí aj návrh. Ak má predložiť návrh od Ley, najistejšie je "
        "uviesť meno priamo, najmä ak v zápisnici vystupuje viacero žien.",
        rules=[
            "Pri zámene „svoj“ hľadaj podmet v tej časti súvetia, do ktorej zámeno patrí.",
            "Ak má „jej“ alebo „jeho“ viac možných výkladov, zopakuj meno či funkciu.",
        ],
        examples=[
            GrammarExample(
                "Lea poslala Marte svoj posudok, aby ho Marta porovnala so svojím.",
                note="Prvý posudok patrí Lei, druhý Marte.",
            ),
            GrammarExample(
                "Peter požiadal Jána, aby prečítal Petrov príspevok.",
                note="Meno autora zabraňuje zámene s tým, kto bude čítať.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Jana chce, aby Eva predniesla svoj prejav za Janu.",
                "Jana chce, aby Eva namiesto nej predniesla Janin prejav.",
                "Ak text napísala Jana, zámeno „svoj“ pri podmete Eva by zmenilo autorstvo.",
            ),
        ],
        related=["sk-free-indirect-voice-c2", "sk-agent-recovery-c2"],
    ),
    GrammarTopic(
        "sk-idiom-dative-c2",
        "Stúpiť niekomu na otlak a stúpiť si na jazyk",
        "C2",
        "Frazeológia",
        "Rozpoznaj úlohu datívu v dvoch podobne vystavaných spojeniach.",
        "Ak niekomu stúpim na otlak, dotknem sa jeho citlivého miesta. Ak si radšej "
        "stúpim na jazyk, ovládnem sa a niečo nepoviem. Zvratné „si“ v druhom spojení "
        "zostáva rovnaké aj pri zmene osoby.",
        rules=[
            "Pri spojení s otlakom vyjadri dotknutú osobu datívom: komu, mi, mu, jej, im.",
            "Pri obraznom „stúpiť si na jazyk“ ponechaj „si“ aj v množnom čísle.",
        ],
        examples=[
            GrammarExample(
                "Tou poznámkou o rodinkárstve si im zrejme stúpil na otlak.",
                note="„Si“ patrí k minulému času druhej osoby, „im“ označuje dotknutých.",
            ),
            GrammarExample(
                "Už sme chceli prezradiť pointu, ale včas sme si stúpili na jazyk.",
                note="Sami sme sa zdržali ďalšieho komentára.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Tou otázkou som ich stúpila na otlak.",
                "Tou otázkou som im stúpila na otlak.",
                "Dotknuté osoby vyjadrujeme datívom aj vtedy, keď ide o nepríjemnú otázku.",
            ),
        ],
        related=["sk-idiom-aspect-c2", "sk-este-chybalo-c2"],
    ),
    GrammarTopic(
        "sk-idiom-aspect-c2",
        "Hádzať a hodiť niekomu polená pod nohy",
        "C2",
        "Frazeológia",
        "Slovesným vidom odlíš priebežné sťažovanie práce od konkrétneho zásahu.",
        "Aj vo frazeologizme možno dej podať ako prebiehajúci či opakovaný alebo ako "
        "uzavretý celok. „Hádzali nám polená pod nohy“ vykresľuje priebeh. „Hodili nám "
        "poleno pod nohy“ vyzdvihuje jednu prekážku. Obraz zostáva zrozumiteľný v oboch.",
        rules=[
            "Pri opise dlhodobého správania použi podľa zámeru nedokonavé „hádzať“.",
            "Pri konkrétnom dokončenom zásahu môžeš použiť „hodiť“ a pomenovať prekážku.",
        ],
        examples=[
            GrammarExample(
                "Celé leto nám hádzali polená pod nohy, zakaždým žiadali iné potvrdenie.",
                note="Ďalšie a ďalšie žiadosti vytvárajú obraz sústavných prieťahov.",
            ),
            GrammarExample(
                "Zrušením spoja nám obec hodila poriadne poleno pod nohy.",
                note="V popredí je jedno rozhodnutie obce.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Aj teraz nám práve hodia poleno pod nohy, sledujem to naživo.",
                "Aj teraz nám práve hádžu polená pod nohy, sledujem to naživo.",
                "Na opis práve prebiehajúceho deja sa hodí nedokonavý tvar. „Hodia“ je budúci dej.",
            ),
        ],
        related=["sk-idiom-dative-c2", "sk-proverb-twist-c2"],
    ),
    GrammarTopic(
        "sk-proverb-twist-c2",
        "Kto prv príde… Ako obmeniť príslovie",
        "C2",
        "Frazeológia",
        "Zachovaj rozpoznateľný začiatok a zmeň očakávanú pointu.",
        "Za slovami „Kto prv príde“ si čitateľ často doplní „ten prv melie“. Ak sa "
        "namiesto mletia dozvie, že má rozložiť stoličky, pôvodná výhoda sa zmení "
        "na povinnosť. Vtip stojí na znalosti predlohy aj na novej situácii.",
        rules=[
            "Pri vysvetľovaní vtipu obnov pôvodné znenie a pomenuj, čo sa obrátilo.",
            "V dvojici „kto…, ten…“ oddeľ vedľajšiu vetu čiarkou aj v hravom titulku.",
        ],
        examples=[
            GrammarExample(
                "Kto prv príde, ten rozkladá stoličky.",
                note="Skorý príchod na besedu prináša prácu navyše.",
            ),
            GrammarExample(
                "Dvakrát meraj, raz objednávaj.",
                note="Pri nákupe nábytku cez internet sa pôvodné „rež“ mení na „objednávaj“.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Kto prv príde ten varí kávu.",
                "Kto prv príde, ten varí kávu.",
                "Hranica viet zostáva aj po výmene záveru príslovia.",
            ),
        ],
        related=["sk-idiom-aspect-c2", "sk-ironic-echo-c2"],
    ),
    GrammarTopic(
        "sk-formal-participles-c2",
        "Žiadatelia vyzvaní na doplnenie: rozvinutie príčastia",
        "C2",
        "Štylizácia prejavu",
        "Rozbaľ hutné pomenovanie tak, aby poslucháč vedel, či sa ho týka.",
        "V úradnom texte môže rozvité príčastie zužovať okruh adresátov. „Žiadatelia "
        "vyzvaní na doplnenie“ sú tí, ktorých niekto vyzval. Naproti tomu „žiadatelia "
        "žiadajúci o odklad“ sami o niečo žiadajú. V hlásení pomôže vedľajšia veta.",
        rules=[
            "Pri činnom príčastí zachovaj konateľa: žiadajúci sú tí, ktorí žiadajú.",
            "Pri trpnom príčastí nepripíš úkon adresátovi: vyzvaní sú tí, ktorých vyzvali.",
        ],
        examples=[
            GrammarExample(
                "Cestujúci smerujúci do Zvolena prestúpia vo Vrútkach.",
                note="V hlásení: „Ak cestujete do Zvolena, prestúpte vo Vrútkach.“",
            ),
            GrammarExample(
                "Doklady vydané pred januárom ostávajú v platnosti.",
                note="Dôležitý je dátum vydania dokladov, nie dátum podania žiadosti.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Osoby splnomocnené na prevzatie sú tie, ktoré niekoho splnomocnili.",
                "Osoby splnomocnené na prevzatie sú tie, ktorým niekto udelil plnú moc.",
                "Pri rozvinutí trpného príčastia sa nesmie obrátiť smer poverenia.",
            ),
        ],
        related=["sk-agent-recovery-c2", "sk-register-recasting-c2"],
    ),
    GrammarTopic(
        "sk-agent-recovery-c2",
        "Rozhodlo sa, že… Kto rozhodol a kto koná?",
        "C2",
        "Štylizácia prejavu",
        "Pri prechode do činnej vety doplň iba doloženého pôvodcu deja.",
        "Vo vete „Rozhodlo sa, že správca sprístupní dvor“ poznáme vykonávateľa úlohy. "
        "O tom, kto ju uložil, veta mlčí. Pri skrátení na „Správca sa rozhodol…“ by sme "
        "túto medzeru vyplnili vlastným dohadom.",
        rules=[
            "Pri každom slovese zvlášť zisti, kto je pôvodcom príslušného deja.",
            "Ak pôvodcu nepoznáš, môžeš zachovať neosobné vyjadrenie alebo uviesť len výsledok.",
        ],
        examples=[
            GrammarExample(
                "Dohodlo sa, že kľúče vydá vrátnik. Kľúče teda dostanete na vrátnici.",
                note="Pokyn neuvádza, kto sa na postupe dohodol.",
            ),
            GrammarExample(
                "Návrh predložený výborom schválila rada. Výbor ho predložil a rada schválila.",
                note="Obom úkonom možno priradiť konkrétneho pôvodcu.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Zo zápisu „Uložilo sa obci opraviť lávku“ vyplýva, že obec si úlohu uložila sama.",
                "Zo zápisu „Uložilo sa obci opraviť lávku“ vyplýva, že obec má opraviť lávku.",
                "Datív označuje adresáta úlohy. O pôvodcovi rozhodnutia sa nič nedozvedáme.",
            ),
        ],
        related=["sk-formal-participles-c2", "sk-reference-repair-c2"],
    ),
    GrammarTopic(
        "sk-register-recasting-c2",
        "Z písomnej výzvy do hovoreného pokynu",
        "C2",
        "Štylizácia prejavu",
        "Prispôsob vetnú stavbu poslucháčovi a zachovaj silu pokynu.",
        "Pri čítaní sa dá k podmienke vrátiť, pri hlásení môže ľahko zaniknúť. Najprv "
        "oslov konkrétnu skupinu, potom uveď úkon a lehotu. Pri spätnom prepise rozlíš, "
        "či „môžete“ vyjadrovalo povolenie, alebo išlo o zdvorilú žiadosť.",
        rules=[
            "Možnosť, odporúčanie a povinnosť vyjadri zreteľne aj po zmene štýlu.",
            "Pri lehote rozlišuj odoslanie od doručenia a zachovaj aj údaj o hodine.",
        ],
        examples=[
            GrammarExample(
                "Ak už máte lístok, môžete ísť rovno k pódiu. Pri pokladnici sa zastaviť nemusíte.",
                note="V písomnom ozname stačí: „Držitelia lístkov môžu prejsť priamo k pódiu.“",
            ),
            GrammarExample(
                "Žiadosť nám musí prísť do piatka do dvanástej. V piatok ju už na poštu nedávajte.",
                note="Druhá veta vysvetľuje praktický dôsledok lehoty na doručenie.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Keď úrad odporúča rezerváciu, bez objednania vás neprijmú.",
                "Úrad odporúča, aby ste si termín vopred rezervovali.",
                "Z odporúčania nevyplýva povinnosť ani následok jeho nedodržania.",
            ),
        ],
        related=["sk-formal-participles-c2", "sk-conditional-commitment-c2"],
    ),
    GrammarTopic(
        "sk-loaded-questions-c2",
        "Kedy ste prestali…? Predpoklad ukrytý v otázke",
        "C2",
        "Citlivý rozhovor",
        "Všimni si, čo by si prijal za pravdivé už samotným uvedením dátumu.",
        "Kto sa pýta „Kedy ste prestali vyberať zálohy?“, ráta s tým, že sa zálohy kedysi "
        "vyberali. Ak bol spoplatnený iný úkon, najprv pomenuj zámenu. Potom sa dá vecne "
        "odpovedať aj na časovú časť otázky.",
        rules=[
            "Pri slovách „opäť“, „prestať“ a „pokračovať“ si over, aký skorší dej sa predpokladá.",
            "Otvorenú otázku môžeš rozdeliť na dve: či sa niečo stalo, a ak áno, kedy.",
        ],
        examples=[
            GrammarExample(
                "Prečo ste opäť presunuli skúšku? — Termín sa mení prvý raz. Ochorel nám dirigent.",
                note="Odpoveď opravuje predstavu o opakovaní a zároveň uvádza dôvod.",
            ),
            GrammarExample(
                "Vyberali ste vôbec zálohy? Ak áno, dokedy?",
                note="Druhá otázka má zmysel iba pri kladnej odpovedi na prvú.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Prestali sme hneď na začiatku, vlastne sme zálohy nikdy nevyberali.",
                "Zálohy sme nikdy nevyberali. Na začiatku sme vyberali iba zápisné.",
                "Sloveso „prestať“ by neprávom potvrdilo, že výber záloh už prebiehal.",
            ),
        ],
        related=["sk-negative-replies-c2", "sk-corrective-negation-c2"],
    ),
    GrammarTopic(
        "sk-negative-replies-c2",
        "Neprídete? Ale áno, prídeme",
        "C2",
        "Citlivý rozhovor",
        "Po zápornej otázke vyslov aj sloveso, aby bolo jasné, čo platí.",
        "Pri otázke „Vy ste to neposlali?“ môže stručné „áno“ v rýchlom rozhovore znieť "
        "ako potvrdenie cudzieho predpokladu. Spojením „ale áno“ sa dá proti nemu ohradiť. "
        "Ak záleží na výsledku, pomenuj celý dej vrátane toho, čo sa poslalo.",
        rules=[
            "Pri vyvrátení záporu spoj „ale áno“ s kladným slovesom a prípadne doplň doklad.",
            "Pri potvrdení, že sa dej nestal, zopakuj záporné sloveso.",
        ],
        examples=[
            GrammarExample(
                "Vy ste nedostali pozvánku? — Ale áno, dostali, len na nej chýba adresa.",
                note="Problém je v obsahu pozvánky.",
            ),
            GrammarExample(
                "Takže ste nenamietali? — Nie, nenamietali sme. Zdržali sme sa hlasovania.",
                note="Hovoriaci potvrdzuje absenciu námietky bez toho, aby tvrdil, že hlasoval za.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Vy tú objednávku nerušíte? — Áno.",
                "Vy tú objednávku nerušíte? — Objednávka naďalej platí, nerušíme ju.",
                "Pri objednávke je holá odpoveď riskantná. Doplnenie slovesa vylúči opačný výklad.",
            ),
        ],
        related=["sk-loaded-questions-c2", "sk-public-repair-c2"],
    ),
    GrammarTopic(
        "sk-conditional-apology-c2",
        "Mrzí ma, že… alebo mrzí ma, ak…?",
        "C2",
        "Citlivý rozhovor",
        "Podmienku viaž na to, čo ešte nevieš, a uznaj to, čo sa stalo.",
        "Ak ti kolega povedal, že si mu skočila do reči, a súhlasíš s ním, spojka „že“ "
        "umožní prešľap uznať. Podmienka s „ak“ má svoje miesto napríklad pri ponuke "
        "nápravy, keď ešte nevieš, či ju druhá strana víta.",
        rules=[
            "Pri známom pochybení pomenuj vlastné konanie v prvej osobe.",
            "Neistý následok alebo želanie druhej strany môžeš vyjadriť podmienkovou vetou.",
        ],
        examples=[
            GrammarExample(
                "Mrzí ma, že som ti skočila do reči. Ak chceš, vráťme sa k tvojej otázke.",
                note="Podmienka sa týka ďalšieho postupu.",
            ),
            GrammarExample(
                "Prepáčte, ak vás vyrušujem. Môžem zavolať neskôr.",
                note="Volajúci ešte nevie, či zastihol adresáta vo vhodnom čase.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Viem, že som zabudol uviesť vaše meno. Prepáčte, ak som ho vynechal.",
                "Prepáčte, že som vynechal vaše meno. V ďalšom vydaní ho doplním.",
                "Podmienka by znovu otvorila otázku, ktorú už hovoriaci pokladá za vyriešenú.",
            ),
        ],
        related=["sk-loaded-questions-c2", "sk-public-repair-c2"],
    ),
    GrammarTopic(
        "sk-concessive-repetition-c2",
        "Pekné to je, lenže… Uznanie s výhradou",
        "C2",
        "Verejná diskusia",
        "Slovosledom alebo zopakovaním slovesa pripusť časť cudzieho argumentu.",
        "Vo vete „Pomôcť nám pomohli, lenže neskoro“ sa neurčitok vracia v osobnom "
        "tvare. Hovoriaci pripúšťa pomoc, no spochybňuje jej načasovanie. Podobne "
        "funguje presun prídavného mena na začiatok vety: „Lacné to je, ale…“",
        rules=[
            "Pri opakovaní zachovaj význam slovesa a v osobnom tvare vyjadri čas aj osobu.",
            "Po spojke „ale“ alebo „lenže“ jasne vyjadri, v čom je súhlas obmedzený.",
        ],
        examples=[
            GrammarExample(
                "Čítať som to čítala, ale o prílohe tam nebola ani zmienka.",
                note="Rečníčka odmieta domnienku, že text nepozná.",
            ),
            GrammarExample(
                "Priestranná tá sála je, lenže z posledného radu nevidno na javisko.",
                note="Výhrada sa týka výhľadu, nie veľkosti sály.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Sľúbiť nám to sľúbili, takže to už aj splnili.",
                "Sľúbiť nám to sľúbili, ale či to splnili, zatiaľ nevieme.",
                "Opakovanie potvrdzuje existenciu sľubu. O jeho splnení treba mať ďalšiu správu.",
            ),
        ],
        related=["sk-conditional-commitment-c2", "sk-corrective-negation-c2"],
    ),
    GrammarTopic(
        "sk-conditional-commitment-c2",
        "Len ak, ak a aj keby: hranice prísľubu",
        "C2",
        "Verejná diskusia",
        "Urči, či splnenie podmienky postačí na prisľúbený krok.",
        "„Prispejeme, len ak prispeje aj obec“ vylučuje príspevok bez účasti obce. "
        "Samotná účasť obce ešte nemusí stačiť. Veta „Ak prispeje obec, prispejeme aj my“ "
        "naopak v bežnej dohode vyznieva ako prísľub pre daný prípad.",
        rules=[
            "Pri spojení „len ak“ skús parafrázu so slovami „bez toho sa to nestane“.",
            "Spojením „aj keby“ môžeš pomenovať prekážku, ktorá by na rozhodnutí nič nezmenila.",
        ],
        examples=[
            GrammarExample(
                "Zmluvu podpíšeme, len ak ju posúdi právnička. Potom ešte rozhodne výbor.",
                note="Posúdenie je nevyhnutný krok, po ktorom môže nasledovať aj zamietnutie.",
            ),
            GrammarExample(
                "Aj keby obec neprispela, dielňu otvoríme z vlastných zdrojov.",
                note="Záväzok platí aj pri nepriaznivom vývoji.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Povedali „Prídeme, len ak nás pozvú“, takže po pozvaní určite prídu.",
                "Povedali „Prídeme, len ak nás pozvú“, takže bez pozvania neprídu.",
                "Prvá parafráza robí z nevyhnutnej podmienky záruku účasti.",
            ),
        ],
        related=["sk-concessive-repetition-c2", "sk-register-recasting-c2"],
    ),
    GrammarTopic(
        "sk-public-repair-c2",
        "Presnejšie povedané: rozsah verejnej opravy",
        "C2",
        "Verejná diskusia",
        "Rozlíš spresnenie údaja od odvolania nepravdivého tvrdenia.",
        "Vsuvka „presnejšie povedané“ ohlasuje presnejšiu verziu toho, čo zaznelo. "
        "Keď je pôvodná správa v rozpore so skutočnosťou, pomenuj omyl priamo. "
        "Poslucháč potrebuje vedieť, ktorú časť si má opraviť a čo zostáva v platnosti.",
        rules=[
            "Pri spresnení ponechaj pôvodný širší údaj zlučiteľný s novým užším údajom.",
            "Pri odvolaní výroku označ chybnú časť a vyslov platnú verziu v úplnej vete.",
        ],
        examples=[
            GrammarExample(
                "Stretneme sa popoludní, presnejšie povedané, o pol štvrtej.",
                note="Presná hodina patrí do pôvodne uvedeného časového úseku.",
            ),
            GrammarExample(
                "Opravujem sa. Zatvorená bude čitáreň, knižnica ako celok ostáva otvorená.",
                note="Hovoriaci odvoláva správu o úplnom zatvorení knižnice.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Návrh schválili jednomyseľne, presnejšie povedané, dvaja boli proti.",
                "Údaj o jednomyseľnosti beriem späť. Návrh prešiel, dvaja hlasovali proti.",
                "Dva hlasy proti vylučujú jednomyseľnosť, výsledok hlasovania sa však nemení.",
            ),
        ],
        related=["sk-corrective-negation-c2", "sk-conditional-apology-c2"],
    ),
]
