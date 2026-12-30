"""Estonian A2 grammar in everyday contexts."""

from app.data._types import GrammarExample, GrammarMistake, GrammarTopic

A2_GRAMMAR_TOPICS: list[GrammarTopic] = [
    GrammarTopic(
        "et-gradation-a2",
        "Astmevaheldus: trepp, trepi, treppi",
        "A2",
        "Sõnavormid",
        "Mõne sõna tüvi on ühes vormis tugevas ja teises nõrgas astmes.",
        "Võrdle sõna „trepp“ kolme vormi: trepp, trepi, treppi. Nimetavas ja osastavas "
        "kirjutame kaks p-d, omastavas ühe. Sõnas „sõit“ muutub ka täht: sõit, sõidu, "
        "sõitu.\n\nKohakäände moodustamiseks on sageli vaja omastava tüve. Näiteks "
        "sõnast „kott“ saame „koti“ ja sellest „kotis“.",
        structure="nimetav – omastav – osastav: kott – koti – kotti",
        rules=[
            "Õpi sõna koos kolme vormiga: kaart – kaardi – kaarti, lipp – lipu – lippu.",
            "Mõnikord on erinevust ainult kuulda: „linna“ kõlab omastavas lühemalt kui osastavas.",
        ],
        examples=[
            GrammarExample("See on minu kott. Koti sees on pilet."),
            GrammarExample("Sõit on pikk. Sõidu ajal loen ajalehte."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Seisan treppi kõrval.",
                "Seisan trepi kõrval.",
                "Sõna „kõrval“ ees on omastav „trepi“, mille kirjutame ühe p-ga.",
            )
        ],
        related=["et-illative-a2", "et-inessive-a2"],
    ),
    GrammarTopic(
        "et-illative-a2",
        "Kuhu? Sisseütlev kääne",
        "A2",
        "Sisekohakäänded",
        "Sisseütlev näitab liikumise sihtkohta, näiteks hoonet või linna.",
        "Pika vormi jaoks lisa ainsuse omastavale -sse: hotell, hotelli, hotellisse. "
        "Paljudel sõnadel on ka lühike vorm: majasse ehk majja, jaamasse ehk jaama.\n\n"
        "Kohanimede puhul kuuleb sageli lühikest vormi: sõidan Tallinna, lähen Pärnu. "
        "Tartu puhul on tavaline ka pikk vorm „Tartusse“.",
        structure="kuhu? → omastav + -sse või lühike sisseütlev",
        rules=[
            "Pikas vormis kasutame omastava tüve: kott → koti → kotisse.",
            "Lühikest vormi tasub õppida koos sõnaga: linn → linna, rong → rongi.",
        ],
        examples=[
            GrammarExample("Kas see rong sõidab Tartusse?"),
            GrammarExample("Lähen jaama ja ostan pileti."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Panen pileti kotis.",
                "Panen pileti kotti.",
                "Pilet liigub koti sisse. Küsimus on „kuhu?“, mitte „kus?“.",
            )
        ],
        related=["et-gradation-a2", "et-inessive-a2", "et-allative-a2"],
    ),
    GrammarTopic(
        "et-inessive-a2",
        "Kus? Seesütlev kääne",
        "A2",
        "Sisekohakäänded",
        "Seesütlev näitab, kus keegi või miski parasjagu on.",
        "Võrdle: „Lähen rongi“ ja „Olen rongis“. Esimene lause näitab sihtkohta, "
        "teine asukohta. Ka linnas või riigis viibimisest räägime sageli seesütlevas: "
        "Tartus, Tallinnas, Eestis.\n\nAinsuses tuleb lõpp -s omastava tüve järele: "
        "jaam → jaama → jaamas.",
        structure="kus? → omastav + -s",
        rules=[
            "Astmevaheldusega sõna puhul kontrolli omastavat: kott → koti → kotis.",
            "Omadussõna saab samuti käändelõpu: uus rong → uues rongis.",
        ],
        examples=[
            GrammarExample("Ootan sind jaama suures ootesaalis."),
            GrammarExample("Minu pilet on rahakotis."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Praegu olen Tartusse.",
                "Praegu olen Tartus.",
                "Kui olen juba kohal, vastan küsimusele „kus?“ vormiga „Tartus“.",
            )
        ],
        related=["et-illative-a2", "et-elative-a2", "et-adessive-a2"],
    ),
    GrammarTopic(
        "et-elative-a2",
        "Kust? Seestütlev kääne",
        "A2",
        "Sisekohakäänded",
        "Seestütlev näitab kohta, kust keegi tuleb või midagi võtab.",
        "Kolm vormi käivad kokku: lähen jaama, olen jaamas, tulen jaamast. "
        "Seestütleva lõpp on -st. Selle ees on sama tüvi nagu seesütlevas: "
        "vagunis – vagunist, linnas – linnast.\n\n"
        "Reisi alguse ja lõpu saame panna ühte lausesse: „Sõidan Tallinnast Tartusse“.",
        structure="kust? → omastav + -st; kust kuhu? → Tartust Tallinna",
        rules=[
            "Võrdle vorme paarikaupa: kus? – linnas, kust? – linnast.",
            "Ka omadussõna saab lõpu -st: suurest vagunist, väikesest jaamast.",
        ],
        examples=[
            GrammarExample("Millisest linnast te tulete?"),
            GrammarExample("Võtan kotist veepudeli."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Võtan pileti taskus välja.",
                "Võtan pileti taskust välja.",
                "Pilet tuleb tasku seest välja. Küsi „kust?“.",
            )
        ],
        related=["et-illative-a2", "et-inessive-a2", "et-ablative-a2"],
    ),
    GrammarTopic(
        "et-allative-a2",
        "Kuhu ja kellele? Alaleütlev kääne",
        "A2",
        "Väliskohakäänded",
        "Lõpp -le võib näidata nii sihtkohta kui ka saajat.",
        "Ütleme „lähen turule“, „panen korvi lauale“ ja „annan raha müüjale“. "
        "Kahel esimesel juhul küsime „kuhu?“, viimasel juhul „kellele?“.\n\n"
        "Õpi kohad koos käändega: lähen poodi, aga turule; lähen linna, aga saarele.",
        structure="kuhu? kellele? → omastav + -le",
        rules=[
            "Kasuta omastava tüve: turg → turu → turule, laud → laua → lauale.",
            "Lühikesed asesõnavormid on mulle, sulle, talle, meile, teile, neile.",
        ],
        examples=[
            GrammarExample("Lähen hommikul turule."),
            GrammarExample("Ostan vanaemale värskeid maasikaid."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Annan müüjal täpse raha.",
                "Annan müüjale täpse raha.",
                "Raha saaja vastab küsimusele „kellele?“.",
            )
        ],
        related=["et-adessive-a2", "et-ablative-a2", "et-illative-a2"],
    ),
    GrammarTopic(
        "et-adessive-a2",
        "Kus ja kellel? Alalütlev kääne",
        "A2",
        "Väliskohakäänded",
        "Lõpp -l näitab asukohta, omanikku või inimest, kelle käes miski on.",
        "„Õunad on laual“ ütleb, kus õunad on. „Müüjal on õunu“ ütleb, kellel "
        "neid on. Mõlemas lauses kasutame alalütlevat.\n\n"
        "Sama lõpp aitab öelda nädalapäeva: esmaspäeval, reedel, laupäeval.",
        structure="kus? kellel? → omastav + -l; kellel + on + mis?",
        rules=[
            "Võrdle sihtkohta ja asukohta: lähen turule, olen turul.",
            "Lühivormid on mul, sul, tal, meil, teil, neil. Eituses sobib „mul ei ole“ või „mul pole“.",
        ],
        examples=[
            GrammarExample("Laupäeval on turul palju rahvast."),
            GrammarExample("Kas teil on väiksemat kotti?"),
        ],
        common_mistakes=[
            GrammarMistake(
                "Mulle on sularaha kaasas.",
                "Mul on sularaha kaasas.",
                "Küsimus on „kellel on raha kaasas?“, seega kasutame vormi „mul“.",
            )
        ],
        related=["et-allative-a2", "et-ablative-a2", "et-inessive-a2"],
    ),
    GrammarTopic(
        "et-ablative-a2",
        "Kust ja kellelt? Alaltütlev kääne",
        "A2",
        "Väliskohakäänded",
        "Lõpp -lt näitab lähtekohta või inimest, kelle käest midagi saame.",
        "Koha puhul võrdle kolme vormi: lähen turule, olen turul, tulen turult. "
        "Inimese puhul küsi „kellelt?“: „Küsin müüjalt hinda“.\n\n"
        "Vaata, kummas suunas kaup liigub: ostan talunikult maasikaid ja viin "
        "need sõbrale.",
        structure="kust? kellelt? → omastav + -lt",
        rules=[
            "Seestütlev ja alaltütlev vastavad mõlemad küsimusele „kust?“: poest, aga turult.",
            "Asesõnade lühivormid on mult, sult, talt, meilt, teilt, neilt.",
        ],
        examples=[
            GrammarExample("Võtan letilt oma koti."),
            GrammarExample("Kellelt sa need õunad ostad?"),
        ],
        common_mistakes=[
            GrammarMistake(
                "Saan müüjale raha tagasi.",
                "Saan müüjalt raha tagasi.",
                "Raha tuleb müüja käest, seega küsime „kellelt?“.",
            )
        ],
        related=["et-allative-a2", "et-adessive-a2", "et-elative-a2"],
    ),
    GrammarTopic(
        "et-past-a2",
        "Lihtminevik: mida sa eile tegid?",
        "A2",
        "Tegusõna ajad",
        "Lihtminevikuga räägime sellest, mis toimus enne praegust hetke.",
        "Paljudel tegusõnadel on lihtminevikus tunnus -si- või -s-. Võrdle olevikku "
        "ja minevikku: elan – elasin, elab – elas, elame – elasime.\n\n"
        "Ajasõnad „eile“, „mullu“ ja „eelmisel nädalal“ aitavad näidata, millal "
        "midagi juhtus. Küsimuses jääb minevikuvorm alles: „Kas sa eile puhkasid?“",
        structure="puhkasin, puhkasid, puhkas, puhkasime, puhkasite, puhkasid",
        rules=[
            "Sina ja nemad saavad sageli sama lõpu: sa korjasid, nad korjasid.",
            "Tüvi võib erineda oleviku omast: sõidan – sõitsin, hakkan – hakkasin.",
        ],
        examples=[
            GrammarExample("Laupäeval sõitsime suvilasse."),
            GrammarExample("Kui kaua te aias töötasite?"),
        ],
        common_mistakes=[
            GrammarMistake(
                "Me korjasin eile marju.",
                "Me korjasime eile marju.",
                "Sõnaga „me“ sobib vorm „korjasime“. Üksinda korjasin mina.",
            )
        ],
        related=["et-irregular-past-a2", "et-negative-past-a2"],
    ),
    GrammarTopic(
        "et-irregular-past-a2",
        "Olin, tulin, läksin ja tegin",
        "A2",
        "Tegusõna ajad",
        "Mõne sagedase tegusõna lihtminevikus muutub tüvi või puudub s.",
        "Võrdle paari „olen – olin“ ja paari „tulen – tulin“. Kolmandas isikus ütleme "
        "„ta oli“ ja „ta tuli“. Sõna „minema“ puhul muutub tüvi rohkem: „lähen – "
        "läksin“, „läheb – läks“.\n\n"
        "Õpi alati ka vorm küsimuse „mida tema tegi?“ jaoks: tegin – tegi, nägin – "
        "nägi, jõin – jõi.",
        structure="ma olin, ta oli, me olime; ma läksin, ta läks, me läksime",
        rules=[
            "Minevikus kirjeldame ilma sõnaga oli: oli soe, oli tuuline.",
            "Koos sõnadega tuli ja läks märgime suunda: tuli metsast, läks metsa.",
        ],
        examples=[
            GrammarExample("Hommikul oli õues jahe, aga päeval tuli päike välja."),
            GrammarExample("Läksime järve äärde ja nägime seal luiki."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Eile me olisime maal.",
                "Eile me olime maal.",
                "Tegusõna „olema“ lihtminevikus ei lisa me s-i.",
            )
        ],
        related=["et-past-a2", "et-negative-past-a2"],
    ),
    GrammarTopic(
        "et-negative-past-a2",
        "Eitav lihtminevik: ei jõudnud, ei olnud",
        "A2",
        "Tegusõna ajad",
        "Minevikus eitamiseks kasutame sõna ei ja tegusõna nud-vormi.",
        "Jaatavas lauses näitab tegusõna isikut: „Ma käisin“, „Me käisime“. "
        "Eitavas lauses on kõigi isikute puhul sama vorm: „Ma ei käinud“, "
        "„Me ei käinud“.\n\nSõnapaari „ei olnud“ asemel võime öelda ka „polnud“: "
        "„Suvilas polnud elektrit“.",
        structure="mina / sina / tema / meie / teie / nemad + ei + nud-vorm",
        rules=[
            "Õpi paarid: läksin – ei läinud, tegin – ei teinud, nägin – ei näinud.",
            "Võrdle aega: „Täna ei saja“ ja „Eile ei sadanud“.",
        ],
        examples=[
            GrammarExample("Me ei jõudnud enne vihma koju."),
            GrammarExample("Kas sul polnud eile telefoni kaasas?"),
        ],
        common_mistakes=[
            GrammarMistake(
                "Nad ei tulid õhtul.",
                "Nad ei tulnud õhtul.",
                "Pärast eitussõna ei kasutame minevikus vormi „tulnud“.",
            )
        ],
        related=["et-past-a2", "et-irregular-past-a2", "et-negative-object-a2"],
    ),
    GrammarTopic(
        "et-da-infinitive-a2",
        "Mida ma saan teha? da-tegevusnimi",
        "A2",
        "Tegevusnimed",
        "Soovi, oskuse või võimaluse väljendamisel kasutame sageli da-tegevusnime.",
        "„Tahan puhata“, „oskan ujuda“ ja „saan tulla“ sisaldavad kahte tegusõna. "
        "Esimene näitab isikut ja aega. Teine ütleb, mida inimene tahab, oskab või "
        "saab teha.\n\nNimest hoolimata võib lõpp olla ka -ta või -a: helistada, "
        "oodata, tulla.",
        structure="tahan / oskan / saan / võin + da-tegevusnimi",
        rules=[
            "Võrdle isikuid: ma saan tulla, teie saate tulla, nemad saavad tulla.",
            "Õpi sagedased vormid koos: tegema – teha, minema – minna, võtma – võtta.",
        ],
        examples=[
            GrammarExample("Kas ma saan täna pereõega rääkida?"),
            GrammarExample("Ma ei saanud öösel magada."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Tahan arstile helistama.",
                "Tahan arstile helistada.",
                "Tegusõna „tahtma“ järel vastame küsimusele „mida teha?“.",
            )
        ],
        related=["et-ma-infinitive-a2", "et-negative-past-a2"],
    ),
    GrammarTopic(
        "et-ma-infinitive-a2",
        "Mida ma pean tegema? ma-tegevusnimi",
        "A2",
        "Tegevusnimed",
        "Kohustuse, tegevuse alguse ja liikumise eesmärgi puhul kasutame sageli ma-vormi.",
        "„Pean puhkama“ väljendab kohustust. „Hakkan köhima“ näitab tegevuse algust. "
        "„Lähen verd andma“ ütleb, miks ma lähen.\n\n"
        "Võrdle „saan tulla“ ja „pean tulema“. Vorm sõltub esimesest tegusõnast. "
        "Küsimuses jääb sama valik: „Kas saan tulla?“ või „Kas pean tulema?“.",
        structure="pean / hakkan / lähen / tulen + ma-tegevusnimi",
        rules=[
            "Sõnaraamatus leiab tegusõna tavaliselt ma-vormis: tulema, võtma, mõõtma.",
            "„Ei pea tulema“ tähendab, et tulek on vabatahtlik. „Ei tohi tulla“ on keeld.",
        ],
        examples=[
            GrammarExample("Millal ma pean uuesti helistama?"),
            GrammarExample("Eile õhtul hakkas kurk valutama."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Ma pean homme tagasi tulla.",
                "Ma pean homme tagasi tulema.",
                "Kui pean väljendab kohustust, järgneb ma-tegevusnimi.",
            )
        ],
        related=["et-da-infinitive-a2", "et-future-plans-a2"],
    ),
    GrammarTopic(
        "et-partial-object-a2",
        "Osasihitis: pakin kingitust",
        "A2",
        "Sihitis",
        "Osastavas käändes sihitis sobib poolelioleva tegevuse või määramata koguse puhul.",
        "Sihitis näitab, mida tegevus puudutab. „Pakin praegu kingitust“ kirjeldab "
        "tegevust selle käigus. Me ei tea veel, millal pakk valmis saab.\n\n"
        "Lauses „Saadan sõbrale kommi“ jääb kogus lahtiseks. Ka siis on sihitis "
        "osastavas käändes.",
        structure="mida? → pakin kingitust, ostan pakkepaberit, saadan komme",
        rules=[
            "Mõne tegusõna järel kasutame tavaliselt osastavat: ootan pakki, otsin aadressi.",
            "Osasihitis võib olla ka mitmuses: pakin raamatuid.",
        ],
        examples=[
            GrammarExample("Kirjutasin parajasti aadressi, kui telefon helises."),
            GrammarExample("Ootan juba teist päeva saabumisteadet."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Ootan oma paki.",
                "Ootan oma pakki.",
                "Tegusõna „ootama“ nõuab siin osastavat: mida ma ootan?",
            )
        ],
        related=["et-total-object-a2", "et-negative-object-a2"],
    ),
    GrammarTopic(
        "et-total-object-a2",
        "Täissihitis: pakkisin kingituse ära",
        "A2",
        "Sihitis",
        "Täissihitis osutab tervikule, kui tegevus jõuab või peab jõudma tulemuseni.",
        "„Pakkisin kingitust“ kirjeldab tegevust. „Pakkisin kingituse ära“ ütleb, "
        "et töö sai valmis. Sõnad „ära“, „läbi“ ja „valmis“ aitavad sageli tulemust "
        "väljendada.\n\nTavalises jaatavas isikulises lauses on ainsuse täissihitis "
        "enamasti omastavas ja mitmuse täissihitis nimetavas.",
        structure="saatsin paki ära; saatsin pakid ära",
        rules=[
            "Ainsuses võrdle: pakk – paki – pakki. Saatsin terve paki ära.",
            "Mitmuses võrdle: pakkisin raamatuid, pakkisin kõik raamatud ära.",
            "Käsu puhul on ainsuse täissihitis nimetavas: „Saada pakk ära!“.",
        ],
        examples=[
            GrammarExample("Täitsin ankeedi lõpuni."),
            GrammarExample("Viisin mõlemad pakid automaati."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Ma saatsin eile see pakk ära.",
                "Ma saatsin eile selle paki ära.",
                "Üks kindel pakk läks teele. Siin on täissihitis ainsuse omastavas.",
            )
        ],
        related=["et-partial-object-a2", "et-negative-object-a2", "et-imperative-object-a2"],
    ),
    GrammarTopic(
        "et-negative-object-a2",
        "Sihitis eitavas lauses: ei saanud pakki",
        "A2",
        "Sihitis",
        "Kui eitame tegusõnaga väljendatud tegevust, on selle sihitis osastavas.",
        "Võrdle vorme: „Sain paki kätte“ ja „Ei saanud pakki kätte“. Pakk on ikka sama, "
        "aga eitus muudab sihitise käänet. Sama kehtib ka olevikus: „Saadan kirja "
        "ära“ ja „Ma ei saada kirja ära“.\n\nMõnikord näeb erinevust paremini "
        "asesõnast: „selle kirja“ ja „seda kirja“.",
        structure="sain selle paki → ei saanud seda pakki; sain pakid → ei saanud pakke",
        rules=[
            "Ka sihitise juurde kuuluv omadussõna on osastavas: ei saanud uut koodi.",
            "Kui sihitis oli juba osastavas, jääb see samaks: ootan teadet → ei oota teadet.",
        ],
        examples=[
            GrammarExample("Kuller ei leidnud õiget maja."),
            GrammarExample("Ma ei saanud neid raamatuid kätte."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Ma ei saatnud selle paki ära.",
                "Ma ei saatnud seda pakki ära.",
                "Eitava „ei saatnud“ juurde sobib osastav „seda pakki“.",
            )
        ],
        related=["et-negative-past-a2", "et-partial-object-a2", "et-total-object-a2"],
    ),
    GrammarTopic(
        "et-imperative-a2",
        "Käskiv kõneviis: vaata ja vaadake",
        "A2",
        "Palved ja juhised",
        "Käskiva kõneviisiga saame anda juhiseid või paluda abi.",
        "Sõbrale ütleme „Vaata siia“. Mitmele inimesele või ühele inimesele, keda "
        "teietame, ütleme „Vaadake siia“. Sõna „palun“ muudab juhise viisakamaks.\n\n"
        "Sinavormi leiab tavaliselt oleviku minavormist: loen → loe, otsin → otsi, "
        "võtan → võta.",
        structure="sina: loe, otsi, võta; teie: lugege, otsige, võtke",
        rules=[
            "Teievormi lõpp on -ge või -ke. Tüvi võib muutuda: tee – tehke, mine – minge.",
            "Palun võib olla nii lause alguses kui ka lõpus: „Palun istuge“ või „Istuge, palun“.",
        ],
        examples=[
            GrammarExample("Otsi raamatut kõigepealt autori nime järgi."),
            GrammarExample("Palun näidake mulle, kus on lugemissaal."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Lapsed, loe juhendit!",
                "Lapsed, lugege juhendit!",
                "Mitme lapse poole pöördudes kasutame teievormi „lugege“.",
            )
        ],
        related=["et-negative-imperative-a2", "et-imperative-object-a2"],
    ),
    GrammarTopic(
        "et-negative-imperative-a2",
        "Keeld ja meeldetuletus: ära, ärge",
        "A2",
        "Palved ja juhised",
        "Eitava käsu alguses kasutame sõbraga rääkides ära ja teietades ärge.",
        "Võrdle „Helista mulle“ ja „Ära helista praegu“. Keelus jääb tegusõna "
        "sinavormi. Mitme inimese puhul muutuvad mõlemad sõnad: „Ärge helistage“.\n\n"
        "Sõnal ära on ka teine ülesanne. „Ära loe!“ keelab lugeda. „Loe raamat ära!“ "
        "palub lugemise lõpule viia.",
        structure="ära + sinavorm; ärge + teievorm",
        rules=[
            "Käsu eitamisel kasutame ära või ärge: ära räägi, ärge rääkige.",
            "Sihitis on eitavas käsus osastavas: ära unusta kaarti.",
        ],
        examples=[
            GrammarExample("Ära pane märga vihmavarju raamatute peale."),
            GrammarExample("Palun ärge sööge lugemissaalis."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Ärge räägi siin valjusti!",
                "Ärge rääkige siin valjusti!",
                "Sõnaga „ärge“ käib koos käskiva kõneviisi teievorm.",
            )
        ],
        related=["et-imperative-a2", "et-negative-object-a2"],
    ),
    GrammarTopic(
        "et-imperative-object-a2",
        "Too raamat tagasi! Sihitis käsulauses",
        "A2",
        "Sihitis",
        "Otseses jaatavas käsus on täissihitis nimetavas ka ainsuses.",
        "Võrdle „Ma tagastan raamatu“ ja „Tagasta raamat!“. Mõlemas lauses on jutt "
        "ühest tervest raamatust. Käsulauses kasutame nimetavat „raamat“.\n\n"
        "Kui palume mõne tegevusega jätkata, võib sobida osasihitis: „Loe raamatut "
        "edasi“. Eitavas käsus kasutame osastavat: „Ära veel raamatut tagasta“.",
        structure="toon raamatu → too raamat → ära too raamatut",
        rules=[
            "Ka viisakas palves on täissihitis nimetavas: „Palun avage see uks“.",
            "Mitmuses jääb täissihitis nimetavasse: „Võtke kõik raamatud kaasa“.",
        ],
        examples=[
            GrammarExample("Pane kaart taskusse tagasi."),
            GrammarExample("Palun pange see raamat minu jaoks kõrvale."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Võta selle raamatu kaasa!",
                "Võta see raamat kaasa!",
                "Otseses käsus on täissihitis „see raamat“ nimetavas käändes.",
            )
        ],
        related=["et-total-object-a2", "et-imperative-a2", "et-negative-imperative-a2"],
    ),
    GrammarTopic(
        "et-comparison-a2",
        "Keskvõrre: odavam kui, bussist kiirem",
        "A2",
        "Võrdlusastmed",
        "Keskvõrde abil võrdleme kaht asja või võimalust.",
        "„Rong on kiirem kui buss“ ja „Rong on bussist kiirem“ väljendavad sama "
        "võrdlust. Esimeses lauses kasutame sõna kui, teises on buss seestütlevas.\n\n"
        "Paljude omadussõnade puhul lisame omastava tüvele -m: odav, odava, odavam. "
        "Mõne sõna tüvi muutub: pikk – pikem, hea – parem.",
        structure="buss on odavam kui rong; buss on rongist odavam",
        rules=[
            "Muuda ka arvu: pilet on kallim, piletid on kallimad.",
            "Erinevuse suurust näitab näiteks „viis eurot odavam“ või „pool tundi pikem“.",
        ],
        examples=[
            GrammarExample("Kas hommikune praam on odavam kui õhtune?"),
            GrammarExample("See matkarada on teisest rajast lühem."),
        ],
        common_mistakes=[
            GrammarMistake(
                "See tee on rohkem lühem.",
                "See tee on lühem.",
                "Vorm „lühem“ on juba keskvõrdes. Suurt erinevust rõhutab „palju lühem“.",
            )
        ],
        related=["et-elative-a2", "et-superlative-a2"],
    ),
    GrammarTopic(
        "et-superlative-a2",
        "Ülivõrre: kõige parem ja parim",
        "A2",
        "Võrdlusastmed",
        "Ülivõrdega tõstame ühe asja või inimese kogu rühmast esile.",
        "„See tuba on odavam kui kõrval asuv tuba“ võrdleb kaht tuba. "
        "„See on maja kõige odavam tuba“ võrdleb üht tuba kõigi teistega.\n\n"
        "Lihtne viis ülivõrde moodustamiseks on lisada keskvõrde ette sõna kõige: "
        "mugav – mugavam – kõige mugavam.",
        structure="kõige + keskvõrre; kõige parem = parim",
        rules=[
            "Mõnel sõnal on sage lühivorm: kõige suurem – suurim, kõige väiksem – väikseim.",
            "Mitmuses muutub omadussõna: kõige odavam pilet, kõige odavamad piletid.",
        ],
        examples=[
            GrammarExample("Milline neist kolmest hostelist on kõige vaiksem?"),
            GrammarExample("Parim vaade merele on tuletorni juurest."),
        ],
        common_mistakes=[
            GrammarMistake(
                "See on kõige odav reis.",
                "See on kõige odavam reis.",
                "Sõna „kõige“ järel on siin vaja keskvõrret „odavam“.",
            )
        ],
        related=["et-comparison-a2", "et-future-plans-a2"],
    ),
    GrammarTopic(
        "et-future-plans-a2",
        "Tulevikuplaanid: homme sõidame, kavatseme minna",
        "A2",
        "Aeg ja plaanid",
        "Tulevikust räägime sageli olevikuvormi ja tulevikule viitava ajasõnaga.",
        "Lauses „Homme sõidame Saaremaale“ näitab sõna homme, et sõit on alles ees. "
        "Tegusõna on olevikus. Plaani saab väljendada ka sõnaga kavatsema: "
        "„Kavatseme jääda kaheks ööks“.\n\n"
        "Kui tahame rõhutada tegevuse algust, kasutame hakkama ja ma-tegevusnime: "
        "„Hommikul hakkame pakkima“.",
        structure="homme + olevik; kavatsen + da-tegevusnimi; hakkan + ma-tegevusnimi",
        rules=[
            "Kohtumise aega näitavad näiteks „reedel“, „järgmisel nädalal“ ja „kell kaheksa“.",
            "Ka eituses sobib olevik: „Pühapäeval me veel koju ei sõida“.",
        ],
        examples=[
            GrammarExample("Mis kell me homme sadamas kokku saame?"),
            GrammarExample("Kavatsen õhtul praamipiletid ära osta."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Kavatseme homme sõitma.",
                "Kavatseme homme sõita.",
                "Tegusõna „kavatsema“ järel kasutame da-tegevusnime.",
            )
        ],
        related=["et-da-infinitive-a2", "et-ma-infinitive-a2", "et-comparison-a2"],
    ),
]
