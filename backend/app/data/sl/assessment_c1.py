"""Standard Slovenian C1 placement questions."""

from app.data._types import AssessmentQuestion

C1_QUESTIONS: list[AssessmentQuestion] = [
    AssessmentQuestion(
        "sl-g-c1-001",
        "grammar",
        "C1",
        "»Konservatorja naj bi v zidu že ob prvi obnovi našla dve niši,« je zapisala "
        "novinarka. Kako bi poved preoblikovali, če želite ohraniti "
        "tako število izvajalcev kot zadržek glede zanesljivosti novice?",
        [
            "Ob prvi obnovi so morali konservatorji poiskati dve niši.",
            "Konservatorja sta po lastnih besedah nameravala odkriti dve niši.",
            "Konservatorja sta menda že pri prvi obnovi odkrila dve niši.",
            "Novinarka je preverila, da sta ob prvi obnovi odkrila dve niši.",
        ],
        "Konservatorja sta menda že pri prvi obnovi odkrila dve niši.",
        "sl-reported-evidence-c1",
    ),
    AssessmentQuestion(
        "sl-g-c1-002",
        "grammar",
        "C1",
        "»Za predajo izvirnikov arhivu je odgovorna založba, za izročitev kopij dedičema "
        "pa arhiv.« Katero navodilo pravilno razporedi obe nalogi?",
        [
            "Založba naj arhivu preda izvirnike, arhiv pa dedičema kopije.",
            "Arhiv naj založbi preda izvirnike, založba pa dedičema kopije.",
            "Založba naj dedičema preda izvirnike, dediča pa arhivu kopije.",
            "Dediča naj arhivu predata izvirnike, arhiv pa založbi kopije.",
        ],
        "Založba naj arhivu preda izvirnike, arhiv pa dedičema kopije.",
        "sl-nominalisation-roles-c1",
    ),
    AssessmentQuestion(
        "sl-g-c1-003",
        "grammar",
        "C1",
        "»Za uvrstitev na čakalni seznam je dovolj, da pošljete naslov dela. "
        "Delo bomo razstavili le pod pogojem, da ga izbere komisija.« "
        "Avtor je poslal naslov. Kaj mu lahko zagotoviš na podlagi obvestila?",
        [
            "Komisija bo delo izbrala, če bo ob prijavi še kaj prostora.",
            "Delo bo na ogled takoj, ko avtor pride na vrsto na seznamu.",
            "Komisija bo odločila, ali se avtor sploh lahko vpiše na seznam.",
            "Avtor izpolnjuje pogoj za vpis, razstavnega mesta pa mu to ne zagotavlja.",
        ],
        "Avtor izpolnjuje pogoj za vpis, razstavnega mesta pa mu to ne zagotavlja.",
        "sl-necessary-condition-c1",
    ),
    AssessmentQuestion(
        "sl-g-c1-004",
        "grammar",
        "C1",
        "»Zdaj bom morala zaradi ene napake vse vnesti znova.« Sodelavec mirno odgovori: "
        "»Saj imava včerajšnjo kopijo. Daj, jo bova skupaj poiskala.« Kaj tu doseže s »saj«?",
        [
            "Prizna, da bi moral že včeraj sam vnesti vse popravke.",
            "Sodelavko spomni na okoliščino, ki ji utegne prihraniti delo.",
            "Sodelavki očita, da je shranila napačno različico podatkov.",
            "Preverja, ali se sodelavka strinja z izdelavo nove kopije.",
        ],
        "Sodelavko spomni na okoliščino, ki ji utegne prihraniti delo.",
        "sl-discourse-particles-c1",
    ),
    AssessmentQuestion(
        "sl-g-c1-005",
        "grammar",
        "C1",
        "»Za spremljevalce ni treba rezervirati sedežev, ne smejo pa sedeti ob zasilnem "
        "izhodu.« Katero navodilo za vodjo skupine ohrani oba pomena?",
        [
            "Sedeže lahko rezerviraš tudi zanje, vendar izberi mesta stran od izhoda.",
            "Sedežev zanje ne rezerviraj, ob izhodu pa lahko sedijo brez rezervacije.",
            "Če zanje rezerviraš sedeže, jim bo dovoljeno sedeti tudi ob izhodu.",
            "Zanje rezerviraj sedeže, razen če nameravajo sedeti ob izhodu.",
        ],
        "Sedeže lahko rezerviraš tudi zanje, vendar izberi mesta stran od izhoda.",
        "sl-modal-scope-c1",
    ),
    AssessmentQuestion(
        "sl-g-c1-006",
        "grammar",
        "C1",
        "Ob sredah lahko člani posnamejo tudi vajo, drugim snemanje vaje takrat ni "
        "dovoljeno. Za druge dni in dogodke nimaš podatkov. Katera poved omeji prav "
        "krog snemalcev?",
        [
            "Člani lahko vajo snemajo le ob sredah.",
            "Ob sredah lahko člani snemajo le vajo.",
            "Ob sredah lahko vajo snemajo le člani.",
            "Člani lahko ob sredah vajo le snemajo.",
        ],
        "Ob sredah lahko vajo snemajo le člani.",
        "sl-scalar-particles-c1",
    ),
    AssessmentQuestion(
        "sl-g-c1-007",
        "grammar",
        "C1",
        "V pismu iz leta 2004 beremo: »Ko so nas decembra 2001 preselili, smo bili "
        "prepričani, da bomo že naslednji mesec spet doma.« Kaj je mogoče razbrati "
        "iz prihodnjika v odvisniku?",
        [
            "Pisec je ob pisanju pisma pričakoval vrnitev v začetku leta 2005.",
            "Ob selitvi so vrnitev pričakovali januarja 2002, izid pa ni naveden.",
            "Pisec potrjuje, da so se januarja 2002 že vrnili v svoj dom.",
            "Ob selitvi so bili prepričani, da bo vrnitev mogoča šele leta 2004.",
        ],
        "Ob selitvi so vrnitev pričakovali januarja 2002, izid pa ni naveden.",
        "sl-future-in-past-c1",
    ),
    AssessmentQuestion(
        "sl-g-c1-008",
        "grammar",
        "C1",
        "Lastnici te prosita: »Povej vodniku, naj nama sporoči, kdaj bo pripeljal skupino.« "
        "Vodnika tikaš. Kako mu preneseš prošnjo, da odgovor pošlje neposredno lastnicama?",
        [
            "Lastnici me prosita, naj ti sporočim, kdaj boš pripeljal skupino.",
            "Lastnici te prosita, naj nama sporočiš, kdaj boš pripeljal skupino.",
            "Lastnici te prosita, naj mi sporočiš, kdaj bosta pripeljali skupino.",
            "Lastnici te prosita, naj jima sporočiš, kdaj boš pripeljal skupino.",
        ],
        "Lastnici te prosita, naj jima sporočiš, kdaj boš pripeljal skupino.",
        "sl-reported-requests-c1",
    ),
    AssessmentQuestion(
        "sl-v-c1-001",
        "vocabulary",
        "C1",
        "Urednica ti ob podatku o številu obiskovalcev reče: »Tole bi vzela z rezervo.« "
        "Kako naj ravnaš z njim v prispevku, če želiš upoštevati njeno presojo?",
        [
            "Prihrani ga za naslednjo številko, ko bo v rubriki več prostora.",
            "Ob njem opozori, da bo treba njegovo točnost še preveriti.",
            "Navedi ga kot spodnjo mejo, ki ji boš prištel še zamudnike.",
            "Za primerjavo ga uporabi kot najzanesljivejši podatek o obisku.",
        ],
        "Ob njem opozori, da bo treba njegovo točnost še preveriti.",
    ),
    AssessmentQuestion(
        "sl-v-c1-002",
        "vocabulary",
        "C1",
        "»Vašo vlogo smo odstopili v reševanje občinski upravi.« Kaj je glede izposoje "
        "dvorane smiselno sporočiti društvu po prejemu tega dopisa?",
        [
            "Uprava je zavrnila našo prošnjo in predlagala drug prostor.",
            "Vlogo moramo znova vložiti, tokrat na občinskem obrazcu.",
            "Občina je odobrila izposojo, čaka nas le še prevzem ključev.",
            "Zadevo so predali občini, njenega odgovora pa še nimamo.",
        ],
        "Zadevo so predali občini, njenega odgovora pa še nimamo.",
    ),
    AssessmentQuestion(
        "sl-v-c1-003",
        "vocabulary",
        "C1",
        "Najemodajalka pravi: »Pri višini najemnine nimam več manevrskega prostora, "
        "pri rokih pa vam lahko pridem naproti.« Kateri predlog upošteva njeno ponudbo?",
        [
            "Znesek ostane enak, zadnji obrok pa bi poravnali mesec pozneje.",
            "Vse plačamo ob podpisu, če nam znižate skupni znesek za desetino.",
            "Obdržimo sedanje roke, a za prvo leto določimo nižjo najemnino.",
            "Prvi obrok plačamo prej, zadnjega pa nam v zameno odpišete.",
        ],
        "Znesek ostane enak, zadnji obrok pa bi poravnali mesec pozneje.",
    ),
    AssessmentQuestion(
        "sl-v-c1-004",
        "vocabulary",
        "C1",
        "»Torej se ti zdi, da sem jaz kriva za zamudo?« Pripomba se je nanašala na "
        "dostavno službo. S katero repliko sogovornici jasno poveš, da ni bila tarča očitka?",
        [
            "Ne vzemi mi za zlo, ampak za prevoz si vendar skrbela ti.",
            "Pustiva za zdaj ob strani, kdo bi moral prej poklicati voznika.",
            "Sploh ni letelo nate, govorila sem o ravnanju prevoznika.",
            "Oprosti, da sem ti skočila v besedo, ko si razlagala razloge.",
        ],
        "Sploh ni letelo nate, govorila sem o ravnanju prevoznika.",
    ),
    AssessmentQuestion(
        "sl-v-c1-005",
        "vocabulary",
        "C1",
        "»Prireditelj si pridržuje pravico do spremembe vrstnega reda nastopov.« "
        "Kaj naj vodja zbora pove pevcem pred odhodom?",
        [
            "Za zamenjavo termina moramo pridobiti soglasje vseh nastopajočih.",
            "Novi razpored je že sprejet, čakamo samo še na njegovo objavo.",
            "O spremembi razporeda se bodo na kraju samem odločili pevci.",
            "Objavljeni razpored se lahko po odločitvi organizatorja še spremeni.",
        ],
        "Objavljeni razpored se lahko po odločitvi organizatorja še spremeni.",
    ),
    AssessmentQuestion(
        "sl-v-c1-006",
        "vocabulary",
        "C1",
        "Pripovedovalka po dolgem odmiku nenadoma utihne in reče: »Čakajte, zdaj sem "
        "pa izgubila nit.« Kako ji najprimerneje pomagaš nadaljevati zgodbo?",
        [
            "Imate morda v mislih koga drugega s podobnim priimkom?",
            "Preden smo vas prekinili, ste ravno stopili na zadnji vlak.",
            "Če vam je o tem nelagodno govoriti, lahko pogovor skleneva.",
            "Lahko pojasnite, zakaj se s tako razlago dogodka ne strinjate?",
        ],
        "Preden smo vas prekinili, ste ravno stopili na zadnji vlak.",
    ),
    AssessmentQuestion(
        "sl-v-c1-007",
        "vocabulary",
        "C1",
        "»Dolžina poti ni več kamen spotike. Zdaj se vse vrti okoli parkiranja.« "
        "Kako bi vodja sestanka najprimerneje povzel stanje pogajanj?",
        [
            "Zaradi števila parkirnih mest je treba znova izmeriti dolžino poti.",
            "Spor o dolžini poti smo odložili do konca gradnje parkirišča.",
            "Dolžina poti dogovora ne ovira več, rešiti moramo še parkiranje.",
            "Ko bo znana dolžina poti, bomo lahko odprli vprašanje parkiranja.",
        ],
        "Dolžina poti dogovora ne ovira več, rešiti moramo še parkiranje.",
    ),
    AssessmentQuestion(
        "sl-v-c1-008",
        "vocabulary",
        "C1",
        "Na srečanju vas prosijo, da med predlogi najdete skupni imenovalec. "
        "Prvi predlog predvideva brv, drugi podhod, tretji zaporo ceste med poukom. "
        "Kako se odzoveš, če je razlog za vse tri pobude nevarna pot v šolo?",
        [
            "Vsi si prizadevamo, da bi otroci varno prišli na drugo stran ceste.",
            "Najprej izračunajmo, kateri od treh posegov bi bil najcenejši.",
            "Glasujmo o tem, kateri predlog naj gre v nadaljnjo obravnavo.",
            "Dogovorimo se, da podhod zgradimo zdaj, brv pa čez nekaj let.",
        ],
        "Vsi si prizadevamo, da bi otroci varno prišli na drugo stran ceste.",
    ),
    AssessmentQuestion(
        "sl-r-c1-001",
        "reading",
        "C1",
        "»Ko smo v treh časopisih našli podatek o skrivnem rovu, smo že skoraj naročili "
        "izkop. Potem nas je zbodla ista napačno zapisana letnica v vseh treh člankih. "
        "Čisto na dnu vsakega je bila v drobnem tisku navedena ista brošura.« "
        "Zakaj so se raziskovalci pred naročilom izkopa ustavili?",
        [
            "Napaka v letnici je pokazala, da rov ni mogel nastati v opisanem obdobju.",
            "Časopisi so navedli tri različne možne lege vhoda v domnevni rov.",
            "Izkazalo se je, da so avtorji brošure podatke zbrali v treh časopisih.",
            "Več objav je sprva dajalo vtis močnejše potrditve, kot so jo v resnici imeli.",
        ],
        "Več objav je sprva dajalo vtis močnejše potrditve, kot so jo v resnici imeli.",
    ),
    AssessmentQuestion(
        "sl-r-c1-002",
        "reading",
        "C1",
        "Muzej piše: »Posnetke vam lahko pošljemo za interno izbiro. Pred objavo nam "
        "sporočite številke izbranih posnetkov, da vam posredujemo naslove imetnikov "
        "pravic. Za soglasja poskrbite sami.« Kaj naj po prejemu datotek naredi uredništvo, "
        "ki pripravlja katalog?",
        [
            "Izbrane posnetke naj objavi z navedbo muzeja in mu naknadno pošlje seznam.",
            "Muzeju naj sporoči izbor in nato pri imetnikih pravic pridobi dovoljenja.",
            "Muzeju naj prepusti izbiro in ga prosi, naj v njegovem imenu uredi soglasja.",
            "Pri imetnikih pravic naj pridobi dovoljenje že za interni pregled posnetkov.",
        ],
        "Muzeju naj sporoči izbor in nato pri imetnikih pravic pridobi dovoljenja.",
    ),
    AssessmentQuestion(
        "sl-r-c1-003",
        "reading",
        "C1",
        "»Dostavo praviloma plača gostitelj. Kadar dve galeriji razstavo prevzameta "
        "zaporedoma, si strošek prevoza med njima razdelita na polovico. Če druga "
        "galerija zahteva poseben zaboj, doplačilo zanj v celoti krije sama.« "
        "Takoj po gostovanju v koprski galeriji razstavo prevzame kranjska galerija. "
        "Iz Kopra v Kranj prevoz stane 400 evrov, zaboj na željo kranjske galerije "
        "pa dodatnih 100. Kako naj razdelita račun?",
        [
            "Koper in Kranj plačata vsak po 250 evrov.",
            "Koper plača 300 evrov, Kranj pa 200 evrov.",
            "Koper plača 200 evrov, Kranj pa 300 evrov.",
            "Kranj kot novi gostitelj plača vseh 500 evrov.",
        ],
        "Koper plača 200 evrov, Kranj pa 300 evrov.",
    ),
    AssessmentQuestion(
        "sl-r-c1-004",
        "reading",
        "C1",
        "»Ko sem rekel, da je dobro, da končno kdo preverja številke, sem imel v mislih "
        "to, da doslej za to nismo imeli časa. Šele ko je Maja odložila svinčnik in "
        "odšla, sem se spomnil, da je zadnje tri večere sama pregledovala račune.« "
        "Zakaj bi se govorec rad pogovoril z Majo?",
        [
            "Njegove besede so lahko zvenele, kot da njenega dosedanjega truda ni opazil.",
            "Z njegovimi besedami je dobila nalogo, za katero ji je zmanjkalo časa.",
            "Njegovo izjavo je lahko razumela kot prošnjo, naj še isti večer ostane dlje.",
            "Iz njegove izjave je bilo mogoče sklepati, da je našel napako v njenem seštevku.",
        ],
        "Njegove besede so lahko zvenele, kot da njenega dosedanjega truda ni opazil.",
    ),
    AssessmentQuestion(
        "sl-r-c1-005",
        "reading",
        "C1",
        "»Na vprašanje o večernem terminu so odgovorili samo obiskovalci sobotne "
        "predstave. Med njimi je bila večina za. Ko je v glasilu pisalo, da večina "
        "našega občinstva želi poznejši začetek, je urednica zahtevala popravek.« "
        "Kateri naslov naj objavi?",
        [
            "Občinstvo se je za poznejši začetek izreklo le ob sobotah",
            "Večina vseh obiskovalcev je za spremembo sobotnega urnika",
            "Poznejši začetek podpira večina anketiranih na sobotni predstavi",
            "Med obiskovalci drugih predstav prevladuje želja po zgodnejšem začetku",
        ],
        "Poznejši začetek podpira večina anketiranih na sobotni predstavi",
    ),
    AssessmentQuestion(
        "sl-r-c1-006",
        "reading",
        "C1",
        "»Na fotografiji se oba smejiva. Dolga leta sem mislil, da zaradi tistega "
        "nerodnega sprevodnika. Šele ko mi je sestra pokazala vozovnico, sem dojel, "
        "da je bila slika posneta že na poti tja. Sprevodnika sva srečala ob vrnitvi.« "
        "Kaj je pripovedovalec popravil v svojem spominu?",
        [
            "Srečanje, ki ga je povezoval s smehom, se je zgodilo po fotografiranju.",
            "Šele ob pogledu na vozovnico se je spomnil, kdo je takrat posnel sliko.",
            "Ugotovil je, da se je sprevodniku na poti tja smejala samo sestra.",
            "Spoznal je, da sta se s sestro vračala z drugim vlakom, kot je mislil.",
        ],
        "Srečanje, ki ga je povezoval s smehom, se je zgodilo po fotografiranju.",
    ),
    AssessmentQuestion(
        "sl-r-c1-007",
        "reading",
        "C1",
        "»Lastnik je pripravljen dovoliti prehod čez travnik zunaj časa košnje. "
        "Društvo pristaja na začasno zaporo, če bo obvoz označen. Občina bo preverila, "
        "ali lahko oznake postavi na zemljišču ob potoku.« Kaj še preprečuje, da bi "
        "dogovor predstavili kot dokončen?",
        [
            "Društvo še ni povedalo, ali bi se bilo pripravljeno kdaj umakniti s travnika.",
            "Lastnik še ni določil, ali bi prehod dovolil tudi po končani košnji.",
            "Občina zahteva, naj društvo najprej odkupi zemljišče ob potoku.",
            "Pogoj društva je odvisen od označitve obvoza, ki še ni zagotovljena.",
        ],
        "Pogoj društva je odvisen od označitve obvoza, ki še ni zagotovljena.",
    ),
    AssessmentQuestion(
        "sl-r-c1-008",
        "reading",
        "C1",
        "V osnutku zapisnika piše: »Svet je sprejel predlog za odprtje poti.« "
        "Na posnetku predsedujoča pred glasovanjem pove: »Kdo je za to, da predlog "
        "pošljemo krajevnim skupnostim v razpravo in o odprtju odločamo, ko dobimo "
        "njihove pripombe?« Za je glasovalo vseh sedem članov. Kako popraviš zapisnik?",
        [
            "Odprtje je bilo potrjeno s pridržkom, da krajevne skupnosti ne ugovarjajo.",
            "Svet je sklenil pridobiti odzive krajevnih skupnosti in nato odločiti o odprtju.",
            "Svet je dokončno odločitev o odprtju prepustil krajevnim skupnostim.",
            "Svet je zavrnil odprtje in krajevne skupnosti pozval k pripravi nove trase.",
        ],
        "Svet je sklenil pridobiti odzive krajevnih skupnosti in nato odločiti o odprtju.",
    ),
]
