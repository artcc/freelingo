"""Standard Estonian C1 placement questions."""

from app.data._types import AssessmentQuestion

C1_QUESTIONS: list[AssessmentQuestion] = [
    AssessmentQuestion(
        "et-g-c1-001",
        "grammar",
        "C1",
        "Naaber ütleb: „Rebased käisid mullu kuuri juures, aga tänavu pesitsevad "
        "nad jõe ääres.“ Kuidas annad mõlemad tähelepanekud edasi kaudses kõneviisis, "
        "säilitades ajavahe?",
        [
            "Rebased käisid mullu kuuri juures ja pesitsevat tänavu jõe ääres.",
            "Rebased olevat mullu pesitsenud jõe ääres ja käivat tänavu kuuri juures.",
            "Rebased käivat mullu kuuri juures ja olevat tänavu jõe ääres pesitsenud.",
            "Rebased olevat mullu kuuri juures käinud ja pesitsevat tänavu jõe ääres.",
        ],
        "Rebased olevat mullu kuuri juures käinud ja pesitsevat tänavu jõe ääres.",
        "et-quotative-past-c1",
    ),
    AssessmentQuestion(
        "et-g-c1-002",
        "grammar",
        "C1",
        "Toimetaja palub sõnastada kontrollimata teate nii, et otsijaid ei nimetataks. "
        "Otsing kestab ja looma pole seni leitud. Milline lause vahendab mõlemat asjaolu "
        "umbisikulises kaudses kõneviisis?",
        [
            "Looma otsitakse veel, kuid seni pole teda leitud.",
            "Looma otsitavat veel, kuid seni polevat teda leitud.",
            "Vabatahtlikud otsivat looma veel, kuid polevat teda seni leidnud.",
            "Looma olevat veel eile otsitud, kuid täna teda enam ei otsita.",
        ],
        "Looma otsitavat veel, kuid seni polevat teda leitud.",
        "et-impersonal-quotative-c1",
    ),
    AssessmentQuestion(
        "et-g-c1-003",
        "grammar",
        "C1",
        "„Ühistu ülesanne on liikmete teavitamine linna otsusest ning vastuväidete "
        "edastamine linnale.“ Milline juhis säilitab ülesannete jaotuse?",
        [
            "Ühistu annab liikmetele linna otsusest teada ja saadab vastuväited linnale.",
            "Linn teatab liikmetele ühistu otsusest ja saadab vastuväited ühistule.",
            "Liikmed teatavad ühistule linna otsusest ja edastavad ise linnale vastuväited.",
            "Ühistu annab linnale liikmete otsusest teada ja saadab vastuväited liikmetele.",
        ],
        "Ühistu annab liikmetele linna otsusest teada ja saadab vastuväited linnale.",
        "et-nominalisation-roles-c1",
    ),
    AssessmentQuestion(
        "et-g-c1-004",
        "grammar",
        "C1",
        "„Pressi saab nädalavahetuseks broneerida ainult siis, kui eelmise rendi arve "
        "on tasutud. Hinna küsimiseks piisab rendipäevade arvust.“ Arve on veel maksmata, "
        "päevade arv teada. Mida saad selle teate põhjal praegu teha?",
        [
            "Saad aja kinni panna, kui lubad arve tasuda enne pressi kättesaamist.",
            "Pead enne hinnapäringut tasuma vähemalt osa eelmise rendi arvest.",
            "Saad küsida hinda, kuid nädalavahetuseks veel aega kinni panna ei saa.",
            "Saad broneeringu kinnitada päevade arvu põhjal, hind selgub pärast tasumist.",
        ],
        "Saad küsida hinda, kuid nädalavahetuseks veel aega kinni panna ei saa.",
        "et-necessary-condition-c1",
    ),
    AssessmentQuestion(
        "et-g-c1-005",
        "grammar",
        "C1",
        "„Ma arvasin, et Jüri ei jõua täna aeda.“ – „Aga näe, Jüri tuligi!“ "
        "Mida tõstab vastaja selles vestluses liitega „-gi“ esile?",
        [
            "Jüri oli veel üks tulija peale varem nimetatud inimeste.",
            "Jüri tulek sai kahtlusest hoolimata tõesti teoks.",
            "Jüri saabus teistest talgulistest märksa varem.",
            "Jüri tuli just aeda, kuigi tal oli valida mitme koha vahel.",
        ],
        "Jüri tulek sai kahtlusest hoolimata tõesti teoks.",
        "et-emphatic-clitics-c1",
    ),
    AssessmentQuestion(
        "et-g-c1-006",
        "grammar",
        "C1",
        "Korraldaja tahab öelda, et laupäeval võivad platsile autoga sõita müüjad ja "
        "teised seda teha ei või. Muude päevade kohta infot ei ole. Milline sõnastus "
        "piirab just sõitjate ringi?",
        [
            "Müüjad tohivad platsile autoga sõita ainult laupäeval.",
            "Müüjad tohivad laupäeval sõita autoga ainult platsile.",
            "Müüjad tohivad laupäeval platsile sõita ainult autoga.",
            "Laupäeval tohivad platsile autoga sõita ainult müüjad.",
        ],
        "Laupäeval tohivad platsile autoga sõita ainult müüjad.",
        "et-focus-particles-c1",
    ),
    AssessmentQuestion(
        "et-g-c1-007",
        "grammar",
        "C1",
        "„Pidin äärepealt puu maha võtma. Lõpuks pidin hoopis kuuri teise kohta tõstma, "
        "sest puu osutus haruldaseks.“ Kuidas erineb sõna „pidin“ tähendus neis lausetes?",
        [
            "Esimeses väljendab see pealtnägija teadet, teises varasemat kavatsust.",
            "Esimeses väljendab see täidetud kohustust, teises napilt välditud tööd.",
            "Esimeses märgib see peaaegu juhtunut, teises asjaoludest tingitud vajadust.",
            "Esimeses märgib see saadud korraldust, teises oletust kuuri asukoha kohta.",
        ],
        "Esimeses märgib see peaaegu juhtunut, teises asjaoludest tingitud vajadust.",
        "et-near-miss-c1",
    ),
    AssessmentQuestion(
        "et-g-c1-008",
        "grammar",
        "C1",
        "Kärt ütleb sulle: „Palu Andresel mulle tarude pilt saata.“ Räägid juhtunust "
        "hiljem koosoleku juhatajale. Milline lause annab Kärdi palve täpselt edasi?",
        [
            "Kärt palus mul Andreselt küsida, kas too saadaks pildi otse Kärdile.",
            "Kärt palus Andresel minult küsida, kas saadaksin pildi otse Kärdile.",
            "Kärt palus mul Andreselt küsida, kas too saadaks pildi otse mulle.",
            "Kärt palus mul talle saadetud pildi otse Andresele edastada.",
        ],
        "Kärt palus mul Andreselt küsida, kas too saadaks pildi otse Kärdile.",
        "et-reported-requests-c1",
    ),
    AssessmentQuestion(
        "et-v-c1-001",
        "vocabulary",
        "C1",
        "„Tunnistajad räägivad värava asukoha asjus üksteisele vastu.“ Millised kaks "
        "ütlust lähevad kirjeldatud viisil lahku, kui jutt käib samast väravast samal ajal?",
        [
            "„Värav oli kuuri kõrval.“ – „Kuurist viis tee jõe äärde.“",
            "„Värav avanes tänava poole.“ – „Värava taga kasvas sirel.“",
            "„Värav oli maja idaküljel.“ – „Värav asus maja lääneküljel.“",
            "„Väravast vasakul seisis auto.“ – „Auto kõrval oli jalgratas.“",
        ],
        "„Värav oli maja idaküljel.“ – „Värav asus maja lääneküljel.“",
    ),
    AssessmentQuestion(
        "et-v-c1-002",
        "vocabulary",
        "C1",
        "„Teie kiri on edastatud pädevale asutusele.“ Mida saad selle vastuse põhjal "
        "ühistu järgmisel koosolekul teatada?",
        [
            "Kiri saadeti sinna, kus selle küsimusega on õigus tegelda.",
            "Asutus kinnitas, et meie esindajal on olemas vajalik volitus.",
            "Meie taotlus tunnistati nõuetekohaseks ja rahuldati.",
            "Meil tuleb kiri teisele asutusele uuesti esitada.",
        ],
        "Kiri saadeti sinna, kus selle küsimusega on õigus tegelda.",
    ),
    AssessmentQuestion(
        "et-v-c1-003",
        "vocabulary",
        "C1",
        "„Renditasu on 120 eurot. Palume 30 eurot ette tasuda ja pressi kättesaamisel "
        "50 eurot tagatisraha maksta. Tagatis tagastatakse, kui press on korras.“ "
        "Kuidas kontrollid, et ettemaks on lõpparvel arvesse võetud?",
        [
            "Renditasust peab jääma maksta 70 eurot, sest tagatis vähendab hinda.",
            "Renditasust peab jääma maksta 40 eurot, sest mõlemad maksed lähevad maha.",
            "Rendi eest tuleb juurde maksta 120 eurot ja mõlemad summad saab tagasi.",
            "Rendi eest tuleb juurde maksta 90 eurot ja tagatist arvestatakse eraldi.",
        ],
        "Rendi eest tuleb juurde maksta 90 eurot ja tagatist arvestatakse eraldi.",
    ),
    AssessmentQuestion(
        "et-v-c1-004",
        "vocabulary",
        "C1",
        "Talguline ütleb: „Me vist räägime üksteisest mööda.“ Millise vastusega aitad "
        "kõige otsesemalt välja selgitada, millest segadus tekkis?",
        [
            "Teeme väikese pausi ja jätkame siis sealt, kus pooleli jäi.",
            "Mina mõtlesin vahetuse all tööaega. Mida sina silmas pidasid?",
            "Ütle kõigepealt lõpuni, ma ei sega sulle rohkem vahele.",
            "Paneme mõlemad ettepanekud kirja ja las teised hääletavad.",
        ],
        "Mina mõtlesin vahetuse all tööaega. Mida sina silmas pidasid?",
    ),
    AssessmentQuestion(
        "et-v-c1-005",
        "vocabulary",
        "C1",
        "„Müüja võib näidiste koguse määrata omal äranägemisel.“ Kuidas selgitad seda reeglit "
        "kaaslasele, kes tahab teada, mitu purki tuleks maitsmiseks kaasa võtta?",
        [
            "Võtame sama palju kui eelmisel aastal, kogus on endiselt ette antud.",
            "Korraldaja määrab iga müüja jaoks eraldi, mitu purki tuleb kaasa võtta.",
            "Peame võtma sama palju purke kui naaberlett, sest korraldaja nõuab seda.",
            "Hindame ise, kui palju meil võiks külastajate jaoks vaja minna.",
        ],
        "Hindame ise, kui palju meil võiks külastajate jaoks vaja minna.",
    ),
    AssessmentQuestion(
        "et-v-c1-006",
        "vocabulary",
        "C1",
        "„Kui saemees viimasel hetkel sildi leidis ja sae seisma pani, pääses vana "
        "pirnipuu üle noatera.“ Milline lause annaks sama mõtte edasi?",
        [
            "Saemees jõudis eemaldada üksnes sildiga märgitud oksa.",
            "Puu päästmiseks tuli tüvele toetuseks tugev lint ümber panna.",
            "Puu oleks peaaegu maha saetud, kuid jäi siiski kasvama.",
            "Puu langes sildi leidmisest hoolimata napilt kuurist mööda.",
        ],
        "Puu oleks peaaegu maha saetud, kuid jäi siiski kasvama.",
    ),
    AssessmentQuestion(
        "et-v-c1-007",
        "vocabulary",
        "C1",
        "„Tarude arvus olime ühel nõul, komistuskiviks sai hoopis heki hooldus.“ "
        "Millise küsimuse peaks koosoleku juhataja nüüd esmajärjekorras arutusele võtma?",
        [
            "Kes hakkab hekki pügama ja kelle kanda jäävad sellega seotud kulud?",
            "Mitu taru mahub heki taha, kui jätame nende vahele meetri ruumi?",
            "Kas naabrid eelistaksid kavandatud tarude asemel väiksemaid tarusid?",
            "Kas tarud tuleks paigutada ühte ritta või jätta osa neist kuuri taha?",
        ],
        "Kes hakkab hekki pügama ja kelle kanda jäävad sellega seotud kulud?",
    ),
    AssessmentQuestion(
        "et-v-c1-008",
        "vocabulary",
        "C1",
        "Juhatus võttis mesiniku ettepaneku teadmiseks. Milline sõnastus sobib naabritele "
        "saadetavasse kokkuvõttesse, kui protokollis muud selle kohta ei ole?",
        [
            "Juhatus toetas kavatsust ja jättis alguskuupäeva mesiniku valida.",
            "Juhatus tutvus kavatsusega, heakskiitu pole protokollis kirjas.",
            "Juhatus saatis kavatsuse täiendamiseks mesinikule tagasi.",
            "Juhatus andis lõpliku otsuse tegemise õiguse naabritele.",
        ],
        "Juhatus tutvus kavatsusega, heakskiitu pole protokollis kirjas.",
    ),
    AssessmentQuestion(
        "et-r-c1-001",
        "reading",
        "C1",
        "„Kolme järjestikuse päeva jooksul saatsid eri inimesed toimetusele ilvesepildi. "
        "Olime juba kirjutamas, et loom käib igal õhtul aias. Siis märkasime kõigil "
        "piltidel õhus täpselt sama kujuga lumepilve. Algfailide võrdlus näitas, et "
        "kaks fotot olid esimese kärbitud koopiad.“ Miks tuli uudise algust muuta?",
        [
            "Lumesadu varjas tunnuseid, mille alusel oleks saanud loomaliiki määrata.",
            "Piltide saabumise ajad jätsid eksliku mulje mitmest eri vaatlusest.",
            "Toimetus sai teada, et kaamera kell oli kolmel päeval valesti käinud.",
            "Piltidelt selgus, et eri loomad olid kasutanud üht ja sama rada.",
        ],
        "Piltide saabumise ajad jätsid eksliku mulje mitmest eri vaatlusest.",
    ),
    AssessmentQuestion(
        "et-r-c1-002",
        "reading",
        "C1",
        "Linn kirjutab: „Taotlus on vormiliselt korras. Enne lepingu eelnõu koostamist "
        "palume saata naaberkinnistu omaniku nõusoleku, kui kastmisvee toru läbib tema "
        "maad. Tänavapoolse ühenduse korral piisab asendiplaanist.“ Asendiplaan on "
        "linnal juba olemas ja ühistu valis tänavapoolse ühenduse. Mida vastata?",
        [
            "Palume lepingu sõlmimise edasi lükata, kuni naaber annab ka tänava kohta nõusoleku.",
            "Loeme lepingu sõlmituks, sest taotlus tunnistati vormiliselt korras olevaks.",
            "Kinnitame ühenduse valiku ja viitame juba esitatud plaanile.",
            "Võtame taotluse tagasi ja esitame selle uuesti koos naabri allkirjaga.",
        ],
        "Kinnitame ühenduse valiku ja viitame juba esitatud plaanile.",
    ),
    AssessmentQuestion(
        "et-r-c1-003",
        "reading",
        "C1",
        "„Rendipäeva võib tasuta muuta kuni kolm päeva enne seadme üleandmist. Hilisem "
        "muudatus maksab 20 eurot. Kui algne aeg jääb ära rendileandja seadmerikke "
        "tõttu, siis muudatustasu ei küsita. Uue aja kinnitavad pooled kirjalikult.“ "
        "Eelmisel õhtul teatab omanik rikkest ja pakub telefonis esmaspäeva. Mida teha?",
        [
            "Tasu hilise muutmise eest ja saada omanikule esmaspäeva kohta kinnitus.",
            "Arvesta esmaspäevaga, sest omaniku telefonikõne asendab rikke korral kirja.",
            "Paku uus aeg vähemalt kolme päeva pärast, et pääseda muudatustasust.",
            "Vormi uus kokkulepe koos omanikuga kirjalikult, muutmise eest maksmata.",
        ],
        "Vormi uus kokkulepe koos omanikuga kirjalikult, muutmise eest maksmata.",
    ),
    AssessmentQuestion(
        "et-r-c1-004",
        "reading",
        "C1",
        "Kui Asta uue käru tõi, hüüdis talgujuht üle aia: „Nüüd on meil lõpuks ometi "
        "keegi, kes vedamise eest hoolitseb!“ Peeter pani oma vana käru kuuri ja läks "
        "sõnagi lausumata koju. Alles siis meenus talgujuhile, kes oli terve hommiku "
        "kaste tassinud. Kuidas saaks talgujuht Peetriga arusaamatuse kõige paremini klaarida?",
        [
            "„Vabandust, et su töö mul meelest läks. Sa oled ju terve hommiku kaste vedanud.“",
            "„Sul oli õigus, vana käruga polegi enam mõtet raskeid kaste vedada.“",
            "„Ma ei teadnud, et tahtsid enne Asta tulekut ise uue käru osta.“",
            "„Oleksid võinud mulle varem öelda, et sul oli vaja lõunast koju minna.“",
        ],
        "„Vabandust, et su töö mul meelest läks. Sa oled ju terve hommiku kaste vedanud.“",
    ),
    AssessmentQuestion(
        "et-r-c1-005",
        "reading",
        "C1",
        "„Pühapäevase laada poolt oli kaks kolmandikku vastanutest. Küsimustik jagati "
        "välja reedel koos müügikoha võtmega. Laupäeva hommikul saabunud müüjad said "
        "võtme juba otse valvurilt, kel ankeete polnud.“ Milline täpsustus on tulemuse "
        "avaldamisel kõige olulisem?",
        [
            "Laupäeval saabunud müüjate vastused tuleb lugeda erapooletuks.",
            "Tulemus näitab eeskätt seda, kummal päeval sooviti võtit kätte saada.",
            "Toetuse määra ei saa laiendada kõigile müüjatele, sest osa neist ei saanud vastata.",
            "Kahe kolmandiku suurune toetus käib kõigi reedel võtme saanud müüjate kohta.",
        ],
        "Toetuse määra ei saa laiendada kõigile müüjatele, sest osa neist ei saanud vastata.",
    ),
    AssessmentQuestion(
        "et-r-c1-006",
        "reading",
        "C1",
        "„Olin aastaid kindel, et istutasime selle puu minu koolimineku kevadel. Siis "
        "leidsin esimese koolipäeva foto. Seisan puu all, õun peos, ja oksad ulatuvad "
        "juba üle kuurikatuse. Istutamispäevast mäletan sedasama kuuri, aga uks oli "
        "siis teist värvi. Ehk mõtlen hoopis kõrval kasvanud puud.“ Mida foto muudab?",
        [
            "Jutustaja kahtleb nüüd, kas ta seostas istutamismälestuse õige puuga.",
            "Jutustaja saab kinnitust, et just sel kevadel vahetati kuuril uks.",
            "Jutustaja mõistab, et esimene koolipäev oli tegelikult aasta varem.",
            "Jutustaja saab teada, millal kuuri kõrvale teine õunapuu istutati.",
        ],
        "Jutustaja kahtleb nüüd, kas ta seostas istutamismälestuse õige puuga.",
    ),
    AssessmentQuestion(
        "et-r-c1-007",
        "reading",
        "C1",
        "Mesinik: „Hommikupäikesest loobuda ei saa. Kuurist lääne pool on hommikuti vari.“ "
        "Naaber: „Mind häirib ainult see, kui mesilased lendavad otse üle jalgtee.“ "
        "Aednik: „Kuurist idas on kaks päikeselist alust. Ühel saab avad pöörata tee "
        "poole, teisel vastassuunas viljapuude poole.“ Mida tasub esimesena proovida?",
        [
            "Paigutada tarud kuurist läände ja suunata avad viljapuude poole.",
            "Valida idapoolne alus, millelt mesilased lendavad viljapuude suunas.",
            "Võtta kasutusele mõlemad idapoolsed alused ja jagada tarud võrdselt.",
            "Valida läänepoolne koht ning suunata avad hommikupäikese poole.",
        ],
        "Valida idapoolne alus, millelt mesilased lendavad viljapuude suunas.",
    ),
    AssessmentQuestion(
        "et-r-c1-008",
        "reading",
        "C1",
        "Protokolli kavandis seisab: „Juunis paigaldatakse uus piirdeaed.“ Koosoleku "
        "salvestiselt kostab juhataja hääl: „Kes on selle poolt, et aednik küsiks "
        "juuniks kaks pakkumist? Siis näeme, kas meil üldse on mõtet heki asemel "
        "aeda kaaluda.“ Kõik tõstsid käe. Kuidas protokolli parandada?",
        [
            "Juunis valib aednik kahest pakkumisest odavama ja tellib piirdeaia.",
            "Osalejad otsustasid juuniks heki eemaldada ja aia hinna hiljem kokku leppida.",
            "Aednikule anti õigus otsustada, kas rajada hekk või paigaldada piirdeaed.",
            "Aednik küsib juuniks kaks pakkumist, piirdeaia vajadust arutatakse seejärel.",
        ],
        "Aednik küsib juuniks kaks pakkumist, piirdeaia vajadust arutatakse seejärel.",
    ),
]
