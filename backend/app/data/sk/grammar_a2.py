"""Slovak A2 grammar for travel, health, errands and plans."""

from app.data._types import GrammarExample, GrammarMistake, GrammarTopic

A2_GRAMMAR_TOPICS: list[GrammarTopic] = [
    GrammarTopic(
        "sk-locative-a2",
        "Kde sme? Lokál po predložkách v a na",
        "A2",
        "Pády",
        "Keď hovoríme, kde niečo je, po predložkách v a na používame lokál.",
        "Miesto často určujeme podľa toho, čo je okolo nás: v hale, v autobuse, "
        "na nástupišti. Pred niektorými skupinami spoluhlások sa ľahšie vyslovuje "
        "dlhší tvar vo: vo vlaku.\n\nRozlišujeme smer a miesto: Kam ideš? Na stanicu. "
        "Kde čakáš? Na stanici.",
        structure="kde? → v / vo / na + lokál",
        rules=[
            "Pri mestách si všímame koncovku: Bratislava → v Bratislave, Nitra → v Nitre.",
            "Tvary sa učíme aj s predložkou: na moste, v parku, na námestí.",
        ],
        examples=[
            GrammarExample("Na ktorej zastávke vystupuješ?"),
            GrammarExample("Sme ešte vo vlaku, už sme v Poprade."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Čakám na stanica.",
                "Čakám na stanici.",
                "Na otázku kde? odpovedáme tvarom na stanici.",
            )
        ],
        related=["sk-genitive-a2", "sk-instrumental-a2"],
    ),
    GrammarTopic(
        "sk-genitive-a2",
        "Odkiaľ a kam? Genitív po z, zo a do",
        "A2",
        "Pády",
        "Začiatok aj cieľ cesty môžeme vyjadriť genitívom.",
        "Vlak ide z Bratislavy do Žiliny. Predložka z označuje začiatok cesty, "
        "do označuje cieľ. Pred slovom stanica používame zo: zo stanice.\n\n"
        "Pri mnohých miestach patrí k dvojici do – z predložka v: idem do mesta, "
        "som v meste, idem z mesta. Pri stanici hovoríme na stanicu, na stanici, zo stanice.",
        structure="odkiaľ? → z / zo + genitív; kam? → do + genitív",
        rules=[
            "Pri slovách na -a máme napríklad tvary z Nitry, do práce, zo stanice.",
            "Pri iných slovách si zapamätáme celé spojenie: z vlaku, do centra, do hotela.",
        ],
        examples=[
            GrammarExample("Odkiaľ ide tento spoj? Zo Zvolena."),
            GrammarExample("Z letiska ide priamy autobus do centra."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Cestujem do Bratislave.",
                "Cestujem do Bratislavy.",
                "Po do potrebujeme genitív. Tvar Bratislave patrí do spojenia v Bratislave.",
            )
        ],
        related=["sk-locative-a2", "sk-dative-a2"],
    ),
    GrammarTopic(
        "sk-instrumental-a2",
        "S kým a čím cestujeme? Inštrumentál",
        "A2",
        "Pády",
        "Inštrumentál vyjadruje aj spoločnosť a spôsob dopravy.",
        "Keď ideme spolu s niekým, používame s alebo so: s bratom, so sestrou. "
        "Keď hovoríme, aký dopravný prostriedok používame, predložku vynecháme: "
        "cestujeme vlakom.\n\nPri písaní rozlišujeme s kým? a odkiaľ? "
        "Cestujem s kamarátkou z Trenčína.",
        structure="s kým? → s / so + inštrumentál; čím? → inštrumentál",
        rules=[
            "V mužskom a strednom rode je častá koncovka -om: vlakom, autom.",
            "V ženskom rode sa koncové -a mení na -ou: električkou, s kolegyňou.",
        ],
        examples=[
            GrammarExample("So synom chodím do školy autobusom."),
            GrammarExample("Cestujete s rodinou alebo sami?"),
        ],
        common_mistakes=[
            GrammarMistake(
                "Idem z kamarátom.",
                "Idem s kamarátom.",
                "Pri osobe, ktorá ide spolu so mnou, píšeme s.",
            )
        ],
        related=["sk-genitive-a2", "sk-future-motion-a2"],
    ),
    GrammarTopic(
        "sk-past-a2",
        "Minulý čas: cestoval som, cestovala som",
        "A2",
        "Slovesné časy",
        "V minulom čase vyjadrujeme osobu, číslo a v jednotnom čísle aj rod.",
        "Pri slovese cestovať vymeníme koncové -ť za -l: cestoval. Podľa rodu "
        "povieme cestoval, cestovala alebo cestovalo. V množnom čísle máme pre všetky "
        "rody tvar cestovali.\n\nV prvej a druhej osobe pridáme tvar slovesa byť: "
        "cestoval som, cestovala si, cestovali sme, cestovali ste.",
        structure="cestoval / cestovala + som / si; cestovali + sme / ste",
        rules=[
            "V tretej osobe pomocné sloveso nepridávame: dieťa spalo, deti spali.",
            "Po úvodnom časovom údaji stojí pomocné sloveso hneď za ním: Včera sme čakali.",
        ],
        examples=[
            GrammarExample("Minulú sobotu som cestovala do Tatier."),
            GrammarExample("Kde ste spali? Spali sme na chate."),
        ],
        common_mistakes=[
            GrammarMistake(
                "My cestovali vlakom.",
                "My sme cestovali vlakom.",
                "Pri osobe my potrebujeme aj pomocné sloveso sme.",
            )
        ],
        related=["sk-irregular-past-a2", "sk-aspect-a2"],
    ),
    GrammarTopic(
        "sk-irregular-past-a2",
        "Včera sme boli na chate a išli sme na túru",
        "A2",
        "Slovesné časy",
        "Slovesá byť a ísť majú v minulom čase osobitné tvary.",
        "Miesto pobytu opisujeme tvarmi bol, bola, bolo, boli. Pri pohybe používame "
        "tvary išiel, išla, išlo, išli. V mužskom rode poznáme aj kratší tvar šiel.\n\n"
        "Pri zápore sa začiatok slova mení: bol som → nebol som, išiel som → nešiel som.",
        structure="byť → bol som, boli sme; ísť → išla som, išli sme",
        rules=[
            "Aj pri minulom čase slovesa byť používame som, si, sme alebo ste: Kde si bol?",
            "Pri slovese ísť si zapamätáme záporné tvary nešiel, nešla, nešlo, nešli.",
        ],
        examples=[
            GrammarExample("V sobotu bolo pekne, tak sme išli na výlet."),
            GrammarExample("Nebola som v hoteli, ale ani na túru som nešla."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Včera sme neišli na hrad.",
                "Včera sme nešli na hrad.",
                "Záporný tvar v množnom čísle je nešli.",
            )
        ],
        related=["sk-past-a2", "sk-future-motion-a2"],
    ),
    GrammarTopic(
        "sk-aspect-a2",
        "Slovesný vid: hľadali sme a našli sme",
        "A2",
        "Slovesný vid",
        "Vid nám pomáha rozlíšiť priebeh činnosti a jej výsledok.",
        "Veta Hodinu sme hľadali chatu opisuje činnosť. Ešte nevieme, ako sa "
        "skončila. Veta Našli sme chatu už hovorí o výsledku.\n\n"
        "Podobne rozlišujeme písať a napísať. Keď poviem Písala som pohľadnicu, "
        "mohla som ju aj dokončiť. Veta Napísala som pohľadnicu to potvrdzuje.",
        structure="nedokonavé sloveso → písať; dokonavé sloveso → napísať",
        rules=[
            "Pri opise priebehu alebo zvyku často volíme nedokonavé sloveso: každý deň čítal.",
            "Pri jednom hotovom výsledku volíme dokonavé sloveso: prečítal celý článok.",
        ],
        examples=[
            GrammarExample("Večer som balil kufor, ale všetko som zbalil až ráno."),
            GrammarExample("Celú cestu sme fotili a doma sme vybrali päť fotiek."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Začala som napísať pohľadnicu.",
                "Začala som písať pohľadnicu.",
                "Po začať nasleduje nedokonavé sloveso. Hovoríme o začiatku činnosti.",
            )
        ],
        related=["sk-past-a2", "sk-future-a2"],
    ),
    GrammarTopic(
        "sk-dative-a2",
        "Komu pomáham? Ku komu idem? Datív",
        "A2",
        "Pády",
        "Datív označuje napríklad osobu, ktorej niečo dávame alebo pomáhame.",
        "V spojení ukážem lekárke ruku odpovedá lekárke na otázku komu? "
        "a ruku na otázku čo? Pri slovesách dať, ukázať a pomôcť stojí datív "
        "bez predložky.\n\nSmer k osobe vyjadrujeme predložkou k alebo ku: "
        "k lekárovi, ku kamarátke.",
        structure="komu? → lekárovi, lekárke; ku komu? → k lekárovi, k lekárke",
        rules=[
            "Pri mužských menách osôb je častá koncovka -ovi: synovi, pacientovi.",
            "Pri ženských menách na -a máme napríklad tvary sestre, lekárke, kolegyni.",
        ],
        examples=[
            GrammarExample("Dnes idem so synom k zubárovi."),
            GrammarExample("Komu mám dať preukaz? Sestričke v ambulancii."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Pomáham môjho otca.",
                "Pomáham môjmu otcovi.",
                "Sloveso pomáhať sa viaže s datívom: pomáham komu?",
            )
        ],
        related=["sk-dative-pronouns-a2", "sk-genitive-a2"],
    ),
    GrammarTopic(
        "sk-dative-pronouns-a2",
        "Mi, ti, mu, jej: krátke odpovede v datíve",
        "A2",
        "Zámená",
        "Keď už vieme, o kom hovoríme, môžeme meno nahradiť zámenom.",
        "Lekár dal Eve recept. Dal jej aj správu. Slovo jej tu znamená Eve. "
        "Pri mužovi alebo dieťati použijeme mu: Otec je chorý. Nesiem mu čaj.\n\n"
        "Krátke tvary mi, ti a mu stoja zvyčajne za prvou časťou vety. Pri dôraze "
        "použijeme dlhý tvar: Mne pomohol čaj. A tebe?",
        structure="komu? → mi, ti, mu, jej, nám, vám, im",
        rules=[
            "Po predložke používame dlhší tvar: ku mne, k tebe, k nemu, k nej.",
            "V minulom čase stojí pomocné sloveso pred krátkym zámenom: Dal som mu liek.",
        ],
        examples=[
            GrammarExample("Čo vám odporučila lekárka? Odporučila nám oddych."),
            GrammarExample("Ráno som ti nechala odkaz na stole."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Lekár prišiel k mu.",
                "Lekár prišiel k nemu.",
                "Po predložke k má zámeno on tvar nemu.",
            )
        ],
        related=["sk-dative-a2", "sk-pain-a2"],
    ),
    GrammarTopic(
        "sk-pain-a2",
        "Včera ma bolelo hrdlo, dnes mi je lepšie",
        "A2",
        "Zdravotné ťažkosti",
        "Pri opise ťažkostí porovnáme, ako nám bolo včera a ako nám je dnes.",
        "Vo vete Bolela ma hlava je podmetom hlava. Podľa časti tela meníme aj "
        "tvar slovesa: bolel ma zub, bolelo ma ucho, boleli ma nohy. Osoba odpovedá "
        "na otázku koho? – ma, ťa, ho, ju.\n\nCelkový pocit vyjadríme aj pomocou "
        "datívu: Bolo mi zle. Pri zmene osoby ostáva bolo: Bolo ti zle?",
        structure="bolel / bolela / bolelo / boleli + koho? + čo?; bolo + komu? + ako?",
        rules=[
            "Ak bolesť trvá aj teraz, použijeme prítomný čas: Od rána ma bolí zub.",
            "Ak opisujeme včerajší pocit, použijeme minulý čas: Včera mi bolo zle.",
        ],
        examples=[
            GrammarExample("Od rána ma bolí hrdlo a večer ma bolia aj uši."),
            GrammarExample("V autobuse mu bolo zle, teraz mu je už dobre."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Včera mi boleli nohy.",
                "Včera ma boleli nohy.",
                "Pri slovese bolieť má osoba tvar ma, pri spojení bolo mi zle tvar mi.",
            )
        ],
        related=["sk-dative-pronouns-a2", "sk-reflexive-sa-a2"],
    ),
    GrammarTopic(
        "sk-reflexive-sa-a2",
        "Umývam sa a ponáhľam sa",
        "A2",
        "Zvratné slovesá",
        "Slovo sa môže označovať činnosť zameranú na seba alebo byť súčasťou slovesa.",
        "Keď umývam dieťa, robím niečo pre inú osobu. Keď umývam seba, bežne "
        "poviem Umývam sa.\n\nPri niektorých slovesách patrí sa k ich významu. "
        "Preto sa učíme celé spojenia: báť sa, ponáhľať sa, cítiť sa dobre.",
        structure="umývať niekoho → umývať sa; ponáhľať sa → ponáhľam sa",
        rules=[
            "Tvar sa ostáva rovnaký pri každej osobe: obliekam sa, obliekaš sa, obliekajú sa.",
            "Slovo sa ostáva aj v minulom čase: ponáhľa sa → ponáhľala sa.",
        ],
        examples=[
            GrammarExample("Deti sa ráno obliekajú samy."),
            GrammarExample("Ako sa dnes cítiš? Už sa cítim dobre."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Veľmi ponáhľam do práce.",
                "Veľmi sa ponáhľam do práce.",
                "Sloveso ponáhľať sa potrebuje v tomto význame aj sa.",
            )
        ],
        related=["sk-reflexive-si-a2", "sk-reflexive-order-a2"],
    ),
    GrammarTopic(
        "sk-reflexive-si-a2",
        "Umývam sa alebo si umývam ruky?",
        "A2",
        "Zvratné slovesá",
        "Pomocou si často vyjadríme, že niečo robíme pre seba.",
        "Porovnáme dve otázky: Koho umývam? Seba. Umývam sa. Čo si umývam? "
        "Ruky. Umývam si ruky.\n\nPodobný rozdiel je medzi Obliekam sa a "
        "Obliekam si košeľu. V druhej vete presne pomenujeme kus oblečenia.",
        structure="kto? + si + sloveso + čo? → Jana si čistí zuby.",
        rules=[
            "Pri vlastnej časti tela bežne použijeme si: češem si vlasy.",
            "Príjemcu môžeme zmeniť: pripravím si raňajky → pripravím ti raňajky.",
        ],
        examples=[
            GrammarExample("Pred odchodom si obúvam tenisky."),
            GrammarExample("Otec si robí kávu a dcére pripravuje čaj."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Umývam sa tvár.",
                "Umývam si tvár.",
                "Priamo pomenujeme, čo umývame. Osobu tu vyjadruje si.",
            )
        ],
        related=["sk-reflexive-sa-a2", "sk-dative-pronouns-a2"],
    ),
    GrammarTopic(
        "sk-reflexive-order-a2",
        "Kam patria sa a si v minulom čase?",
        "A2",
        "Slovosled",
        "V minulom čase sú krátke slová často spolu za prvou časťou vety.",
        "Ak začneme slovesom, povieme Obliekol som sa. Ak začneme časovým údajom, "
        "povieme Dnes ráno som sa obliekol. Slová som sa ostanú spolu.\n\n"
        "V otázke Čo si si kúpil? počujeme si dvakrát. Prvé si patrí k minulému "
        "času osoby ty a druhé k spojeniu kúpiť si.",
        structure="ráno + som / si / sme / ste + sa / si + sloveso v minulom čase",
        rules=[
            "Pri osobe ja rozlišujeme som sa a som si: umyl som sa, umyl som si ruky.",
            "V tretej osobe pomocné sloveso chýba: Ráno sa zobudila. Hneď si urobila čaj.",
        ],
        examples=[
            GrammarExample("Prečo ste sa dnes tak ponáhľali?"),
            GrammarExample("Kedy si si zbalila tašku? Už večer."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Včera sa som zobudil neskoro.",
                "Včera som sa zobudil neskoro.",
                "Za slovom včera ide najprv pomocné som a potom sa.",
            )
        ],
        related=["sk-past-a2", "sk-reflexive-si-a2"],
    ),
    GrammarTopic(
        "sk-imperative-a2",
        "Rozkazovací spôsob: vyplň, ukáž, pošli",
        "A2",
        "Pokyny a prosby",
        "Keď niekomu tykáme, jednoduchý pokyn dáme tvarom pre jednu osobu.",
        "Kamarát potrebuje pomoc s tlačivom. Jednotlivé kroky mu vysvetlíme krátko: "
        "Napíš adresu. Skontroluj číslo. Podpíš sa.\n\nPomôže nám tvar pre oni: "
        "napíšu → napíš, ukážu → ukáž, čakajú → čakaj. Pri niektorých slovesách "
        "potrebujeme na konci aj samohlásku: pošlú → pošli.",
        structure="ty → napíš, počkaj, pošli; my → napíšme, počkajme, pošlime",
        rules=[
            "Niektoré tvary sa učíme osobitne: byť → buď, ísť → choď, dať → daj.",
            "Pri návrhu na spoločnú činnosť pridáme -me: Poďme na poštu.",
        ],
        examples=[
            GrammarExample("Vyplň prvú stranu a dolu sa podpíš."),
            GrammarExample("Pošlime balík ešte dnes."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Pošl mi číslo zásielky.",
                "Pošli mi číslo zásielky.",
                "Rozkazovací tvar slovesa poslať sa končí na -i.",
            )
        ],
        related=["sk-formal-requests-a2", "sk-negative-imperative-a2"],
    ),
    GrammarTopic(
        "sk-formal-requests-a2",
        "Zdvorilá prosba pri priehradke",
        "A2",
        "Pokyny a prosby",
        "Pri vykaní jednej osobe používame rovnaký slovesný tvar ako pri oslovení skupiny.",
        "Kamarátovi povieme Ukáž mi to, prosím. Úradníčku oslovíme slovami "
        "Ukážte mi to, prosím. Pri vykaní pridáme k rozkazovaciemu tvaru -te.\n\n"
        "Prosbu môžeme vyjadriť aj otázkou: Môžete mi ukázať, kde sa mám podpísať?",
        structure="prosím, + vyplňte / pošlite / počkajte; môžete + neurčitok?",
        rules=[
            "Pri tvaroch na -i samohlásku ponecháme: pošli → pošlite.",
            "Krátke zámeno často nasleduje za slovesom: Sadnite si, prosím.",
        ],
        examples=[
            GrammarExample("Pani Nováková, skontrolujte si, prosím, adresu."),
            GrammarExample("Môžete mi, prosím, vytlačiť potvrdenie?"),
        ],
        common_mistakes=[
            GrammarMistake(
                "Pán Kováč, ukáž mi, prosím, váš preukaz.",
                "Pán Kováč, ukážte mi, prosím, váš preukaz.",
                "Pri vykaní použijeme spolu tvary ukážte a váš.",
            )
        ],
        related=["sk-imperative-a2", "sk-dative-pronouns-a2"],
    ),
    GrammarTopic(
        "sk-negative-imperative-a2",
        "Zákaz a pripomenutie: nepíšte, nezabudnite",
        "A2",
        "Pokyny a prosby",
        "Záporným pokynom niečo zakážeme alebo upozorníme na dôležitý krok.",
        "Ak má políčko zostať prázdne, povieme Sem nič nepíšte. Pri zákaze "
        "činnosti je bežné nedokonavé sloveso: Neotvárajte obálku.\n\n"
        "Pri upozornení na jeden možný omyl použijeme aj dokonavé sloveso: "
        "Nestraťte lístok. Nezabudnite na podpis.",
        structure="ne- + rozkazovací tvar → nečakaj, nečakajte",
        rules=[
            "Ne- píšeme spolu so slovesom: neplaťte, neposielajte.",
            "Aj pri slovách nič a nikam ostáva sloveso záporné: Nikam nechoď.",
        ],
        examples=[
            GrammarExample("Túto časť nevypĺňajte, je pre pracovníka pošty."),
            GrammarExample("Nezabudni si vziať občiansky preukaz."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Do tohto riadka nič píšte.",
                "Do tohto riadka nič nepíšte.",
                "Slovo nič sa v tomto pokyne spája so záporným slovesom.",
            )
        ],
        related=["sk-imperative-a2", "sk-aspect-a2"],
    ),
    GrammarTopic(
        "sk-comparison-a2",
        "Ktorý je lacnejší? Druhý stupeň prídavných mien",
        "A2",
        "Stupňovanie",
        "Druhým stupňom porovnávame vlastnosť dvoch osôb alebo vecí.",
        "Batoh stojí tridsať eur a kufor štyridsať. Povieme Batoh je lacnejší "
        "ako kufor alebo Kufor je drahší než batoh.\n\nTvar prídavného mena "
        "prispôsobíme veci, ktorú opisujeme: lacnejší batoh, lacnejšia taška, "
        "lacnejšie tričko.",
        structure="lacný → lacnejší; drahý → drahší; druhý stupeň + ako / než",
        rules=[
            "Časté zakončenia sú -ší a -ejší: mladší, pohodlnejší.",
            "Niektoré tvary majú iný základ: dobrý → lepší, zlý → horší, veľký → väčší.",
        ],
        examples=[
            GrammarExample("Je táto bunda teplejšia ako tá modrá?"),
            GrammarExample("Nové topánky sú ľahšie než staré."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Táto taška je lacnejší ako kufor.",
                "Táto taška je lacnejšia ako kufor.",
                "Taška je ženského rodu, preto použijeme tvar lacnejšia.",
            )
        ],
        related=["sk-superlative-a2", "sk-adverb-comparison-a2"],
    ),
    GrammarTopic(
        "sk-superlative-a2",
        "Najlepšia ponuka: tretí stupeň",
        "A2",
        "Stupňovanie",
        "Tretí stupeň vyjadruje najvyššiu mieru vlastnosti v skupine.",
        "Máme tri ponuky. Jedna je lacnejšia ako druhá, ale tretia stojí najmenej. "
        "Tá je najlacnejšia zo všetkých.\n\nK druhému stupňu pridáme naj-: "
        "ľahký → ľahší → najľahší. Rovnako postupujeme pri nepravidelných tvaroch: "
        "dobrý → lepší → najlepší.",
        structure="naj- + druhý stupeň → najmenší, najmenšia, najmenšie",
        rules=[
            "Naj- píšeme spolu s prídavným menom: najdrahší.",
            "Skupinu môžeme pomenovať spojením z alebo zo s genitívom: z troch, zo všetkých.",
        ],
        examples=[
            GrammarExample("Ktorá z týchto búnd je najteplejšia?"),
            GrammarExample("Toto je najväčšie číslo v predajni."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Tento model je najdobrý.",
                "Tento model je najlepší.",
                "Naj- pripojíme k tvaru lepší.",
            )
        ],
        related=["sk-comparison-a2", "sk-genitive-a2"],
    ),
    GrammarTopic(
        "sk-adverb-comparison-a2",
        "Kde nakúpim lacnejšie? Stupňovanie prísloviek",
        "A2",
        "Stupňovanie",
        "Príslovkou porovnáme, ako alebo kedy niečo robíme.",
        "Na otázku Aká je bunda? odpovieme Je lacnejšia. Na otázku Ako som nakúpila? "
        "odpovieme Nakúpila som lacnejšie. Príslovka pri slovese nemení tvar podľa "
        "rodu ani čísla.\n\nAj príslovky majú tretí stupeň: rýchlo, rýchlejšie, "
        "najrýchlejšie.",
        structure="dobre → lepšie → najlepšie; skoro → skôr → najskôr",
        rules=[
            "Pri porovnaní času môžeme povedať skôr ako včera alebo neskôr ako včera.",
            "Pri cene alebo množstve používame aj viac a menej: zaplatím menej.",
        ],
        examples=[
            GrammarExample("Cez internet nakúpime lacnejšie ako v predajni."),
            GrammarExample("V ktorých topánkach sa ti chodí najlepšie?"),
        ],
        common_mistakes=[
            GrammarMistake(
                "V týchto topánkach chodím rýchlejšia.",
                "V týchto topánkach chodím rýchlejšie.",
                "Na otázku ako chodím? odpovedáme príslovkou rýchlejšie.",
            )
        ],
        related=["sk-comparison-a2", "sk-superlative-a2"],
    ),
    GrammarTopic(
        "sk-future-a2",
        "Budúci čas: budem písať a napíšem",
        "A2",
        "Slovesné časy",
        "Pri tvorení budúceho času si všímame slovesný vid.",
        "Pri mnohých nedokonavých slovesách použijeme budem a neurčitok: "
        "Večer budem písať pozvánky. Takto opisujeme plánovanú činnosť.\n\n"
        "Pri dokonavom slovese stačí jeden tvar: Večer napíšem tri pozvánky. "
        "Tvar napíšem má už sám význam budúcnosti.",
        structure="budem, budeš, bude, budeme, budete, budú + písať; napíšem, napíšeš, napíše…",
        rules=[
            "Pri zloženom tvare meníme len pomocné sloveso: budem čakať, budú čakať.",
            "Zápor dáme k osobnému tvaru: nebudem čakať, nepočkám.",
        ],
        examples=[
            GrammarExample("V sobotu budeme celý večer tancovať."),
            GrammarExample("Kúpim lístky a potom ti zavolám."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Zajtra budem kúpiť lístky.",
                "Zajtra kúpim lístky.",
                "Kúpiť je dokonavé sloveso. Budúcnosť vyjadríme tvarom kúpim.",
            )
        ],
        related=["sk-aspect-a2", "sk-future-motion-a2"],
    ),
    GrammarTopic(
        "sk-future-motion-a2",
        "Budem doma, pôjdem von a prídem večer",
        "A2",
        "Slovesné časy",
        "Pri plánoch rozlišujeme pobyt na mieste, cestu a príchod do cieľa.",
        "Sloveso byť má v budúcom čase tvary budem, budeš, bude, budeme, budete, "
        "budú. Na otázku Kde budeš? stačí odpoveď Budem doma.\n\n"
        "Pri jednej ceste používame osobitný budúci tvar slovesa ísť: pôjdem. "
        "Keď nás zaujíma príchod na miesto, pýtame sa Kedy prídeš?",
        structure="ísť → pôjdem, pôjdeš, pôjde, pôjdeme, pôjdete, pôjdu",
        rules=[
            "Pri zápore použijeme ne-: nebudem doma, nepôjdem von, neprídem neskoro.",
            "Pri pravidelných cestách používame aj budem chodiť: Budem tam chodiť každý týždeň.",
        ],
        examples=[
            GrammarExample("Pôjdete na koncert električkou alebo pešo?"),
            GrammarExample("Prídem o šiestej a budem tam až do konca."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Zajtra budem ísť do kina.",
                "Zajtra pôjdem do kina.",
                "Budúci čas slovesa ísť má v prvej osobe tvar pôjdem.",
            )
        ],
        related=["sk-future-a2", "sk-irregular-past-a2"],
    ),
    GrammarTopic(
        "sk-future-time-a2",
        "O druhej, o dve hodiny alebo na dve hodiny?",
        "A2",
        "Časové údaje",
        "Pri dohode rozlišujeme presný čas, čas do začiatku a plánovanú dĺžku pobytu.",
        "Je poludnie. Stretneme sa o druhej znamená to isté ako Stretneme sa o dve "
        "hodiny. Prvá veta uvádza čas na hodinách, druhá počíta odteraz.\n\n"
        "Ak ideme do mesta na dve hodiny, plánujeme tam stráviť dve hodiny. "
        "Začiatok a koniec môžeme určiť aj takto: od druhej do štvrtej.",
        structure="kedy? → o druhej / o dve hodiny; na ako dlho? → na dve hodiny",
        rules=[
            "Pri presnej hodine použijeme radovú číslovku: o prvej, o tretej, o piatej.",
            "Pri čase odteraz počítame minúty, hodiny alebo dni: o minútu, o dva dni.",
        ],
        examples=[
            GrammarExample("Teraz je desať. O hodinu pôjdeme na trh."),
            GrammarExample("V piatok prídu rodičia na tri dni."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Stretneme sa o dve hodine.",
                "Stretneme sa o dve hodiny.",
                "Po číslovke dve potrebujeme v tomto časovom údaji tvar hodiny.",
            )
        ],
        related=["sk-future-a2", "sk-future-motion-a2"],
    ),
]
