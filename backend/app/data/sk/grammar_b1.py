"""Slovak B1 grammar for independent interaction and narration."""

from app.data._types import GrammarExample, GrammarMistake, GrammarTopic

B1_GRAMMAR_TOPICS: list[GrammarTopic] = [
    GrammarTopic(
        "sk-conditional-b1",
        "Podmieňovací spôsob: pracoval by som",
        "B1",
        "Slovesné spôsoby",
        "Vyjadríme želanie alebo možnosť, o ktorej ešte len uvažujeme.",
        "Vo vete „Pracovala by som aj cez víkend“ žena hovorí o svojej ochote pracovať. "
        "Tvar „pracovala“ vyzerá ako v minulom čase, ale spolu s „by som“ môže hovoriť "
        "aj o budúcnosti. Po úvodnom výraze sa poradie zmení: „Cez víkend by som pracovala.“",
        structure="pracoval by som, pracovala by si, pracoval by, pracovali by sme / ste",
        rules=[
            "V jednotnom čísle rozlišuj rod: nastúpil by som, nastúpila by som.",
            "V tretej osobe stačí „by“: prišla by, prišli by. V prvej a druhej pridaj osobu.",
        ],
        examples=[
            GrammarExample("Na začiatku by som rád pracoval so skúseným kolegom."),
            GrammarExample("Ktoré dni by vám vyhovovali?"),
        ],
        common_mistakes=[
            GrammarMistake(
                "My by prijali tú ponuku.",
                "My by sme prijali tú ponuku.",
                "Aj pri vyslovenom „my“ potrebuješ tvar „sme“.",
            ),
        ],
        related=["sk-polite-requests-b1", "sk-ak-keby-b1"],
    ),
    GrammarTopic(
        "sk-polite-requests-b1",
        "Zdvorilá prosba a vykanie",
        "B1",
        "Slovesné spôsoby",
        "Podmieňovacím spôsobom môžeme zmierniť žiadosť alebo otázku.",
        "Kolegovi, s ktorým si tykáš, môžeš povedať „Mohol by si prísť skôr?“ "
        "Pri vykaní jednej osobe použi množné číslo slovesa aj vtedy, keď poznáš "
        "jej meno a rod: „Pani Kováčová, mohli by ste prísť skôr?“",
        structure="mohol by si / mohla by si / mohli by ste + neurčitok",
        rules=[
            "Pri vykaní použi „mohli by ste“ pre muža aj pre ženu.",
            "Pri otázke za seba zvoľ „mohol by som“ alebo „mohla by som“.",
        ],
        examples=[
            GrammarExample("Mohli by ste mi priblížiť náplň práce?"),
            GrammarExample("Mohla by som vám dať odpoveď v piatok?"),
        ],
        common_mistakes=[
            GrammarMistake(
                "Pán riaditeľ, mohol by ste mi poslať zmluvu?",
                "Pán riaditeľ, mohli by ste mi poslať zmluvu?",
                "Pri vykaní patrí k „ste“ slovesný tvar „mohli“.",
            ),
        ],
        related=["sk-conditional-b1", "sk-clitic-clusters-b1"],
    ),
    GrammarTopic(
        "sk-ak-keby-b1",
        "Podmienka: ak alebo keby?",
        "B1",
        "Podmienkové vety",
        "Rozlíšime otvorenú podmienku od situácie, ktorú si predstavujeme.",
        "„Ak dostanem ponuku, prijmem ju“ vyjadruje rozhodnutie pre prípad, že ponuka "
        "príde. Vo vete „Keby som mal viac času, prijal by som ju“ si predstavujem inú "
        "situáciu. V slove „keby“ už je časť „by“.",
        structure="ak dostanem …, prijmem … / keby som dostal …, prijal by som …",
        rules=[
            "Po „ak“ môže budúci dej vyjadriť aj dokonavé sloveso: ak zavolajú.",
            "Po „keby“ pridaj podľa osoby „som, si, sme, ste“ a v hlavnej vete použi „by“.",
        ],
        examples=[
            GrammarExample("Ak sa dohodneme na plate, nastúpim v pondelok."),
            GrammarExample("Keby sme bývali bližšie, chodili by sme do práce pešo."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Keby by som mal auto, dochádzal by som denne.",
                "Keby som mal auto, dochádzal by som denne.",
                "Hneď po „keby“ už druhé „by“ nepridávaj.",
            ),
        ],
        related=["sk-conditional-b1", "sk-purpose-aby-b1"],
    ),
    GrammarTopic(
        "sk-clitic-position-b1",
        "Krátke neprízvučné slová na začiatku vety",
        "B1",
        "Slovosled",
        "Príklonky ako „som“, „mi“ či „ho“ sa opierajú o výraz pred nimi.",
        "V bežnej vete dáme krátky tvar za prvý prízvučný celok. Ten môže mať viac "
        "slov: „Po rannej službe som odišiel.“ Keď začneme slovesom, krátky tvar "
        "nasleduje za ním: „Odišiel som po rannej službe.“",
        structure="úvodný celok + som / mi / ho + ďalšia časť vety",
        rules=[
            "Neoddeľuj krátkym tvarom predložku od mena: po službe mi …",
            "Ak chceš zdôrazniť príjemcu na začiatku, použi dlhý tvar: Mne dal kľúč.",
        ],
        examples=[
            GrammarExample("V našej požičovni mi poradili s výberom lyží."),
            GrammarExample("Na konci služby som zamkla sklad."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Po mi obede zavolaj.",
                "Po obede mi zavolaj.",
                "Celé spojenie „po obede“ stojí pred neprízvučným „mi“.",
            ),
        ],
        related=["sk-reflexive-clitics-b1", "sk-clitic-clusters-b1"],
    ),
    GrammarTopic(
        "sk-reflexive-clitics-b1",
        "Sa a si pri vybavovaní vecí",
        "B1",
        "Zvratné slovesá",
        "Rozlíšime, čo si človek berie pre seba a na čom sa s niekým dohodne.",
        "„Požičiam si prilbu“ znamená, že ju budem používať ja. „Požičiam ti prilbu“ "
        "znamená, že ju budeš používať ty. Pri slovese „dohodnúť sa“ patrí „sa“ "
        "k slovesu aj vtedy, keď už vieme, kto sa s kým rozpráva.",
        structure="požičať si niečo / požičať niekomu niečo / dohodnúť sa s niekým",
        rules=[
            "Pri význame „pre seba“ použi napríklad „vybrať si“ alebo „odložiť si“.",
            "V minulom čase povedz „dohodol som sa“ a „vybral som si“.",
        ],
        examples=[
            GrammarExample("Zákazníčka si vyskúšala menšiu prilbu."),
            GrammarExample("Na čase vrátenia sme sa dohodli už ráno."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Dohodli sme si s kolegom na výmene.",
                "Dohodli sme sa s kolegom na výmene.",
                "Rozlišuj „dohodnúť sa na výmene“ a „dohodnúť si výmenu“.",
            ),
        ],
        related=["sk-clitic-position-b1", "sk-clitic-clusters-b1"],
    ),
    GrammarTopic(
        "sk-clitic-clusters-b1",
        "Viac príkloniek spolu: dal som mu ho",
        "B1",
        "Slovosled",
        "Krátkymi zámenami nahradíme príjemcu aj vec v jednej vete.",
        "Namiesto „Dal som zákazníkovi doklad“ môžeme po otázke na doklad odpovedať "
        "„Dal som mu ho.“ Tvar „mu“ označuje zákazníka a „ho“ doklad. Pri prosbe "
        "sa pred osobný tvar „ste“ pridá ešte „by“.",
        structure="dal som mu ho / mohli by ste mi ju podať?",
        rules=[
            "V tejto skupine daj najprv pomocné sloveso, potom komu a napokon koho alebo čo.",
            "Pri zmene veci zmeň aj zámeno: batoh – ho, prilbu – ju, lyže – ich.",
        ],
        examples=[
            GrammarExample("Kde je tá prilba? Včera som ti ju vrátila."),
            GrammarExample("Potrebujem palice. Mohli by ste mi ich odložiť?"),
        ],
        common_mistakes=[
            GrammarMistake(
                "Poslal som ho mu ráno.",
                "Poslal som mu ho ráno.",
                "V dvojici krátkych tvarov patrí „mu“ pred „ho“.",
            ),
        ],
        related=["sk-clitic-position-b1", "sk-polite-requests-b1"],
    ),
    GrammarTopic(
        "sk-motion-prefixes-b1",
        "Príchod, odchod a vstup: prísť, odísť, vojsť, vyjsť",
        "B1",
        "Slovesné predpony",
        "Predponou spresníme smer pohybu vzhľadom na miesto alebo jeho hranicu.",
        "„Prišli sme k chate“ ešte neznamená, že sme boli vnútri. Až „vošli sme do "
        "chaty“ opisuje pohyb dovnútra. Keď vyjdeme z chaty, môžeme zostať pri nej "
        "alebo od nej odísť.",
        structure="prísť k chate → vojsť do chaty → vyjsť z chaty → odísť od chaty",
        rules=[
            "Pri cieli rozlišuj „k“ s datívom a „do“ s genitívom.",
            "Zapamätaj si tvary minulého času: prišiel, odišiel, vošiel, vyšiel.",
        ],
        examples=[
            GrammarExample("K rázcestiu sme prišli tesne pred obedom."),
            GrammarExample("Keď sme vyšli z lesa, zbadali sme strechu chaty."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Vošli sme do chatu.",
                "Vošli sme do chaty.",
                "Po „do“ potrebuješ genitív aj pri pohybe do budovy.",
            ),
        ],
        related=["sk-route-prefixes-b1", "sk-prefixed-aspect-b1"],
    ),
    GrammarTopic(
        "sk-route-prefixes-b1",
        "Prejsť, obísť a zísť z chodníka",
        "B1",
        "Slovesné predpony",
        "Vyberieme sloveso podľa toho, kadiaľ vedie trasa.",
        "Cez lúku prejdeme na druhú stranu. Ak je lúka mokrá, môžeme ju obísť po "
        "okraji. Keď zídeme z chodníka, opustíme ho. V spojení „zísť do doliny“ "
        "vyjadruje to isté sloveso pohyb nadol.",
        structure="prejsť cez lúku / obísť lúku / zísť z chodníka",
        rules=[
            "Po „cez“ aj priamo po slovese „obísť“ použi akuzatív.",
            "V pokynoch rozlišuj „prejdite cez námestie“ a „obíďte námestie“.",
        ],
        examples=[
            GrammarExample("Prejdite cez most a pri studničke odbočte doľava."),
            GrammarExample("Spadnutý strom sme obišli, ale z chodníka sme zišli len na chvíľu."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Obíďte veľkej skale.",
                "Obíďte veľkú skalu.",
                "Pýtame sa „obísť čo?“. Datív by bol po slovese „vyhnúť sa“.",
            ),
        ],
        related=["sk-motion-prefixes-b1", "sk-prefixed-aspect-b1"],
    ),
    GrammarTopic(
        "sk-prefixed-aspect-b1",
        "Vidové dvojice: prejsť a prechádzať",
        "B1",
        "Slovesný vid",
        "Rovnakú trasu môžeme opísať ako bežnú cestu aj ako jeden ukončený prechod.",
        "Predponu „pre-“ nájdeme v oboch slovesách. „Prechádzame cez potok“ môže "
        "opisovať práve prebiehajúci dej alebo zvyk. „Prejdeme cez potok“ hovorí "
        "o budúcom prechode. Podobne funguje dvojica „prichádzať – prísť“.",
        structure="zvyčajne prechádzame / včera sme prešli / zajtra prejdeme",
        rules=[
            "Pri opise pravidelnej trasy v prítomnosti použi nedokonavé sloveso.",
            "Pri dokonavom „prejsť“ vyjadri budúcnosť tvarom „prejdem“ bez „budem“.",
        ],
        examples=[
            GrammarExample("Cestou na chatu vždy prechádzame cez starý most."),
            GrammarExample("V sobotu sme prvý raz prešli cez nový most."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Zajtra budeme prejsť cez sedlo.",
                "Zajtra prejdeme cez sedlo.",
                "S „budeme“ môžeš použiť nedokonavé „prechádzať“.",
            ),
        ],
        related=["sk-route-prefixes-b1", "sk-narrative-aspect-b1"],
    ),
    GrammarTopic(
        "sk-narrative-aspect-b1",
        "Vid v rozprávaní: čo sa dialo a čo sa stalo",
        "B1",
        "Rozprávanie",
        "Od deja v pozadí odlíšime udalosť, ktorá zmenila situáciu.",
        "„Tvarovala som misku“ ukazuje prácu v priebehu. Do tohto deja môže vstúpiť "
        "udalosť: „Zrazu sa zastavil kruh.“ Ďalšie dokonavé slovesá môžu posunúť "
        "príbeh ďalej: „Zavolala som lektorku a tá skontrolovala kábel.“",
        structure="keď + prebiehajúci dej, jednorazová udalosť",
        rules=[
            "Na otázku „Čo si vtedy robil?“ sa hodí nedokonavý tvar, napríklad „kreslil som“.",
            "Pri slede hotových krokov použi napríklad „vzal som, položil som, zapol som“.",
        ],
        examples=[
            GrammarExample("Keď som zdobila hrnček, z ruky mi vypadol štetec."),
            GrammarExample("Lektor zdvihol štetec, opláchol ho a podal mi ho."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Práve som začínala ozdobiť vázu.",
                "Práve som začínala zdobiť vázu.",
                "Po „začínať“ vyjadri činnosť v priebehu nedokonavým neurčitkom.",
            ),
        ],
        related=["sk-prefixed-aspect-b1", "sk-aspect-result-b1", "sk-time-links-b1"],
    ),
    GrammarTopic(
        "sk-aspect-result-b1",
        "Trvanie práce a dosiahnutý výsledok",
        "B1",
        "Slovesný vid",
        "Rozlíšime čas venovaný práci od času potrebného na jej dokončenie.",
        "„Hodinu som vyrábal misku“ hovorí o trvaní práce. Či bola miska na konci "
        "hotová, z tejto vety nevieme. „Za hodinu som vyrobil misku“ potvrdzuje "
        "výsledok a hovorí, koľko času som naň potreboval.",
        structure="ako dlho? hodinu som vyrábal / za aký čas? za hodinu som vyrobil",
        rules=[
            "Ak chceš uviesť iba trvanie činnosti, povedz napríklad „dve hodiny som maľoval“.",
            "Pri hotovom výsledku môžeš použiť „za“ s akuzatívom: za jednu hodinu.",
        ],
        examples=[
            GrammarExample("Celé ráno som brúsil okraje, no dva boli stále ostré."),
            GrammarExample("Posledné dva okraje som obrúsil za desať minút."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Za jednej hodiny som vyrobila misku.",
                "Za jednu hodinu som vyrobila misku.",
                "Pri meraní času potrebného na dokončenie práce použi „za“ s akuzatívom.",
            ),
        ],
        related=["sk-narrative-aspect-b1", "sk-time-links-b1"],
    ),
    GrammarTopic(
        "sk-time-links-b1",
        "Kým, len čo a predtým, ako",
        "B1",
        "Časové vety",
        "Ukážeme, ktoré deje sa prekrývali a v akom poradí sme niečo urobili.",
        "„Kým hlina schla, upratali sme stoly“ zaraďuje upratovanie do času schnutia. "
        "„Len čo hlina vyschla, začali sme ju brúsiť“ spája koniec jedného deja "
        "s bezprostredným začiatkom druhého.",
        structure="kým niečo trvalo, … / len čo sa niečo skončilo, … / predtým, ako …",
        rules=[
            "Pri súčasnom priebehu dvoch činností môžeš použiť „kým“ aj „zatiaľ čo“.",
            "Pri „predtým, ako“ sa dej hlavnej vety odohral skôr.",
        ],
        examples=[
            GrammarExample("Kým lektorka vysvetľovala postup, pripravovali sme si pomôcky."),
            GrammarExample("Ruky som si umyl ešte predtým, ako som otvoril dvere."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Lenčo miska vyschla, odložil som ju.",
                "Len čo miska vyschla, odložil som ju.",
                "Časovú spojku „len čo“ píš ako dve slová.",
            ),
        ],
        related=["sk-narrative-aspect-b1", "sk-until-b1"],
    ),
    GrammarTopic(
        "sk-relative-ktory-b1",
        "Vzťažné zámeno ktorý: kto koná a čo opravujeme",
        "B1",
        "Vzťažné vety",
        "Pridáme opis, podľa ktorého sa dá spoznať konkrétna osoba alebo vec.",
        "V spojení „hadica, ktorá praskla“ je hadica podmetom druhej vety. V spojení "
        "„hadica, ktorú vymenil opravár“ je predmetom. Rod a číslo zámena určuje "
        "slovo „hadica“, pád vyberáme podľa úlohy zámena vo vzťažnej vete.",
        structure="hadica, ktorá praskla / hadica, ktorú vymenil opravár",
        rules=[
            "Pýtaj sa v druhej vete: čo prasklo? ktorá; čo vymenil? ktorú.",
            "Vzťažnú vetu vloženú do hlavnej vety oddeľ čiarkami z oboch strán.",
        ],
        examples=[
            GrammarExample("Práčka, ktorá stojí pri okne, pri praní hučí."),
            GrammarExample("Súčiastka, ktorú ste objednali, príde v utorok."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Tu je batéria, ktorá som kúpil.",
                "Tu je batéria, ktorú som kúpil.",
                "Batériu som kúpil ja, preto zámeno stojí v akuzatíve.",
            ),
        ],
        related=["sk-relative-prepositions-b1", "sk-relative-place-b1"],
    ),
    GrammarTopic(
        "sk-relative-prepositions-b1",
        "Predložka pred zámenom ktorý",
        "B1",
        "Vzťažné vety",
        "Spojíme dve vety a zachováme väzbu slovesa s predložkou.",
        "Najprv si povedz krátku vetu: „Hovorila som s opravárom.“ Pri spojení viet "
        "zostane „s“ pred zámenom: „To je opravár, s ktorým som hovorila.“ Pri inom "
        "slovese sa väzba môže zmeniť: „opravár, na ktorého čakám“.",
        structure="s ktorým / o ktorej / na ktorého / bez ktorých",
        rules=[
            "Zvoľ predložku podľa pôvodného spojenia: hovoriť o poruche → o ktorej.",
            "Po „s“ vo význame spoločnosti použi inštrumentál: s ktorou, s ktorými.",
        ],
        examples=[
            GrammarExample("Prišiel technik, s ktorým sme si dohodli termín."),
            GrammarExample("Nemám kľúč, bez ktorého sa do pivnice nedostaneme."),
        ],
        common_mistakes=[
            GrammarMistake(
                "To je chyba, o ktorú sme hovorili.",
                "To je chyba, o ktorej sme hovorili.",
                "Vo väzbe „hovoriť o niečom“ je po „o“ lokál.",
            ),
        ],
        related=["sk-relative-ktory-b1", "sk-relative-place-b1"],
    ),
    GrammarTopic(
        "sk-relative-place-b1",
        "Miesto vo vzťažnej vete: kde, kam, odkiaľ",
        "B1",
        "Vzťažné vety",
        "Spresníme polohu poruchy, cieľ pohybu alebo miesto, z ktorého niečo vychádza.",
        "V spojení „miestnosť, kde je kotol“ opisujeme polohu. Pri cieli môžeme použiť "
        "„kam“: „miestnosť, kam prenesieme kotol“. Slovo „odkiaľ“ pomáha určiť "
        "zdroj zvuku, zápachu alebo vody.",
        structure="kde je … / kam dáme … / odkiaľ vychádza …",
        rules=[
            "Pri polohe môžeš nahradiť „kde“ spojením „v ktorom“, „v ktorej“ a podobne.",
            "Pri zdroji vnútri miestnosti zodpovedá „odkiaľ“ spojeniu „z ktorej“.",
        ],
        examples=[
            GrammarExample("Ukážem vám miesto, kde sa na stene objavila škvrna."),
            GrammarExample("Našli sme otvor, odkiaľ vytekala voda."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Je to miestnosť, v ktorá máme kotol.",
                "Je to miestnosť, v ktorej máme kotol.",
                "Pri polohe použi „v“ s lokálom alebo jednoduché „kde“.",
            ),
        ],
        related=["sk-relative-prepositions-b1", "sk-indirect-questions-b1"],
    ),
    GrammarTopic(
        "sk-reported-speech-b1",
        "Nepriama reč: povedal, že…",
        "B1",
        "Nepriama reč",
        "Pri odovzdávaní správy prispôsobíme osoby a časové údaje novému pohľadu.",
        "V pondelok mi správca povedal: „Zajtra vám zavolám.“ Keď o tom v utorok "
        "hovorím susede, poviem: „Správca povedal, že mi dnes zavolá.“ Mení sa "
        "pohľad na deň aj na účastníkov, telefonát však stále patrí do utorka.",
        structure="niekto povedal / oznámil / napísal, že …",
        rules=[
            "Po „že“ zvoľ osobu podľa toho, kto má konať a kto správu teraz rozpráva.",
            "Časový údaj zmeň iba vtedy, keď sa zmenil jeho význam. Pomôže aj názov dňa.",
        ],
        examples=[
            GrammarExample("Predsedníčka oznámila, že schôdza sa začne o šiestej."),
            GrammarExample("Susedia mi včera napísali, že dnes neprídu."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Správca mi povedal, že zajtra prídem osobne.",
                "Správca mi povedal, že zajtra príde osobne.",
                "Ak návštevu sľúbil správca a príde on, „prídem“ by zmenilo účastníka.",
            ),
        ],
        related=["sk-indirect-questions-b1", "sk-reported-requests-b1"],
    ),
    GrammarTopic(
        "sk-indirect-questions-b1",
        "Nepriame otázky s či a opytovacími slovami",
        "B1",
        "Nepriama reč",
        "Zopakujeme otázku alebo si zdvorilo vypýtame chýbajúcu informáciu.",
        "Pri otázke „Príde správca?“ stačí odpovedať áno alebo nie. V nepriamej "
        "otázke ju uvedieme slovom „či“. Ak však sused chce vedieť „Kedy príde "
        "správca?“, slovo „kedy“ zostane aj v nepriamej otázke.",
        structure="pýtal sa, či … / chcel vedieť, kedy … / viete, kto …?",
        rules=[
            "Pri otázke na konkrétny údaj použi priamo „kto“, „koľko“, „kde“ či „kedy“.",
            "Otáznik patrí na koniec, keď sa celou vetou pýtaš: Viete, kedy príde?",
        ],
        examples=[
            GrammarExample("Pán z prízemia sa pýtal, či bude výťah fungovať."),
            GrammarExample("Neviete, ako dlho potrvá odstávka?"),
        ],
        common_mistakes=[
            GrammarMistake(
                "Sused chcel vedieť, či kedy začne schôdza.",
                "Sused chcel vedieť, kedy začne schôdza.",
                "Ide o čas začiatku, preto stačí „kedy“.",
            ),
        ],
        related=["sk-reported-speech-b1", "sk-relative-place-b1"],
    ),
    GrammarTopic(
        "sk-reported-requests-b1",
        "Ako vybaviť prosbu: poprosila nás, aby sme…",
        "B1",
        "Nepriama reč",
        "Pokyn alebo prosbu odovzdáme pomocou vety so spojkou „aby“.",
        "Suseda nám povedala: „Zatvorte, prosím, okno.“ Keď jej prosbu zopakujeme "
        "ako členovia skupiny, povieme: „Poprosila nás, aby sme zatvorili okno.“ "
        "Ak prosila len Petra, povieme „aby zatvoril“.",
        structure="poprosil ma, aby som … / požiadal nás, aby sme … / požiadal ich, aby …",
        rules=[
            "Po „aby“ vyber osobu podľa toho, kto má úlohu vykonať.",
            "Pri zákaze zachovaj zápor: Neparkujte tu! → Požiadal nás, aby sme tu neparkovali.",
        ],
        examples=[
            GrammarExample("Správkyňa ma požiadala, aby som odomkol pivnicu."),
            GrammarExample("Sused poprosil deti, aby na chodbe nekričali."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Požiadali nás, aby sme podpísať zápisnicu.",
                "Požiadali nás, aby sme podpísali zápisnicu.",
                "Po „aby sme“ patrí tvar na „-li“.",
            ),
        ],
        related=["sk-reported-speech-b1", "sk-purpose-aby-b1"],
    ),
    GrammarTopic(
        "sk-purpose-aby-b1",
        "Účel: načo to robíme?",
        "B1",
        "Účelové vety",
        "Vysvetlíme cieľ vlastnej činnosti alebo to, čo chceme umožniť iným.",
        "Vo vete „Prišli sme skôr, aby sme pripravili dvor“ má skupina v oboch "
        "častiach rovnakú úlohu. Vo vete „Uvoľnili sme bránu, aby mohlo prejsť auto“ "
        "sa podmet mení. Účel pomenúva zámer, výsledok ešte nemusí byť istý.",
        structure="urobím niečo, aby som … / urobíme niečo, aby mohli …",
        rules=[
            "Na otázku „S akým cieľom?“ odpovedz vetou s „aby“.",
            "Ak chceš niečomu zabrániť, použi zápor: aby sa nikto nepošmykol.",
        ],
        examples=[
            GrammarExample("Prinesiem si rukavice, aby som si nezašpinila ruky."),
            GrammarExample("Lavičky presunieme do tieňa, aby si hostia mohli oddýchnuť."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Prišli sme skôr, aby by sme všetko stihli.",
                "Prišli sme skôr, aby sme všetko stihli.",
                "Spojka „aby“ už obsahuje „by“.",
            ),
        ],
        related=["sk-reported-requests-b1", "sk-cause-result-b1"],
    ),
    GrammarTopic(
        "sk-cause-result-b1",
        "Príčina a následok: pretože a preto",
        "B1",
        "Spájanie viet",
        "Tú istú udalosť podáme od príčiny alebo od jej následku.",
        "„Zrušili sme brigádu, pretože pršalo“ odpovedá na otázku, prečo sme "
        "brigádu zrušili. „Pršalo, preto sme zrušili brigádu“ najskôr opisuje "
        "počasie a potom uvádza naše rozhodnutie.",
        structure="následok, pretože príčina / príčina, preto následok",
        rules=[
            "Za „pretože“ alebo „lebo“ uveď dôvod.",
            "Za „preto“ môžeš uviesť, čo z opísanej situácie vyplynulo.",
        ],
        examples=[
            GrammarExample("Nechali sme priechod voľný, lebo tadiaľ chodia rodičia s kočíkmi."),
            GrammarExample("Na dvore je málo svetla, preto skončíme ešte pred zotmením."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Nekosíme, preto že tráva je mokrá.",
                "Nekosíme, pretože tráva je mokrá.",
                "Jednoduchú príčinnú spojku „pretože“ píš spolu.",
            ),
        ],
        related=["sk-purpose-aby-b1", "sk-ak-keby-b1"],
    ),
    GrammarTopic(
        "sk-until-b1",
        "Kým a kým niečo neurobíme",
        "B1",
        "Časové vety",
        "Dohodneme sa, počas čoho alebo do akého okamihu niekto zostane.",
        "„Kým upratujeme, deti sa hrajú“ opisuje dva súčasné deje. Vo vete „Zostanem, "
        "kým neupraceme“ určuje dokončenie práce koniec čakania. Záporný tvar "
        "„neupraceme“ tu neznamená, že upratať nechceme.",
        structure="kým upratujeme, … / zostanem, kým neupraceme",
        rules=[
            "Pri súčasných činnostiach môžeš „kým“ nahradiť spojením „zatiaľ čo“.",
            "Pri čakaní na výsledok sa často používa „kým“ so záporným dokonavým slovesom.",
        ],
        examples=[
            GrammarExample("Kým ty polievaš záhony, ja pozametám chodník."),
            GrammarExample("Bránu nezamkneme, kým neodíde posledný hosť."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Počkám, kým sa všetci nebudú vrátiť.",
                "Počkám, kým sa všetci nevrátia.",
                "Dokonavé „vrátiť sa“ vyjadrí budúci okamih bez pomocného „budú“.",
            ),
        ],
        related=["sk-time-links-b1", "sk-prefixed-aspect-b1"],
    ),
]
