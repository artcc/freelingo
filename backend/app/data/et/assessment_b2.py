"""Estonian B2 placement questions on form, meaning and textual inference."""

from app.data._types import AssessmentQuestion

B2_QUESTIONS: list[AssessmentQuestion] = [
    AssessmentQuestion(
        "et-g-b2-001",
        "grammar",
        "B2",
        "„Kui dirigent poleks esinemisjärjekorda muutnud, oleksime oma etteastest "
        "ilma jäänud.“ Milline seletus annab edasi kõneleja mõtte?",
        [
            "Dirigent tõstis meie etteaste varasemaks ja seetõttu ei jõudnud me lavale.",
            "Dirigent jättis järjekorra samaks, kuigi oleksime tahtnud hiljem esineda.",
            "Dirigent kavatses järjekorda muuta, aga jõudsime ka algseks ajaks kohale.",
            "Saime esineda tänu sellele, et dirigent muutis järjekorda.",
        ],
        "Saime esineda tänu sellele, et dirigent muutis järjekorda.",
        "et-past-counterfactual-b2",
    ),
    AssessmentQuestion(
        "et-g-b2-002",
        "grammar",
        "B2",
        "Jätsin eile pilli koju. Nüüd istun proovis ja kuulan teisi. Kuidas kirjeldada "
        "seda, mida teeksin praegu, kui oleksin eile teisiti otsustanud?",
        [
            "Kui võtaksin homme pilli kaasa, saaksin järgmises proovis mängida.",
            "Kui oleksin eile pilli kaasa võtnud, mängiksin praegu teistega koos.",
            "Kui mul oleks praegu pill kaasas, jätaksin selle õhtul prooviruumi.",
            "Kui oleksin eile pilli kaasa võtnud, oleksin õhtul veel harjutanud.",
        ],
        "Kui oleksin eile pilli kaasa võtnud, mängiksin praegu teistega koos.",
        "et-mixed-conditions-b2",
    ),
    AssessmentQuestion(
        "et-g-b2-003",
        "grammar",
        "B2",
        "„Meister vahetas katkise juhtme välja.“ Kuidas teatada samast lõpetatud tööst "
        "umbisikulises tegumoes ja tegijat nimetamata?",
        [
            "Katkine juhe vahetati välja.",
            "Katkise juhtme vahetati välja.",
            "Katkist juhet hakati välja vahetama.",
            "Katkine juhe tuli välja vahetada.",
        ],
        "Katkine juhe vahetati välja.",
        "et-impersonal-object-b2",
    ),
    AssessmentQuestion(
        "et-g-b2-004",
        "grammar",
        "B2",
        "Tehnik saabus kell kaks. Milline lause kirjeldab mõlema tööruumi seisundit "
        "tema saabumise hetkel, jätmata muljet, et just siis hakati uksi kinni panema?",
        [
            "Tehniku saabudes suleti mõlemad tööruumid.",
            "Tehniku saabudes hakati mõlemat tööruumi sulgema.",
            "Tehniku saabudes olid mõlemad tööruumid juba suletud.",
            "Tehniku saabudes tuli mõlemad tööruumid sulgeda.",
        ],
        "Tehniku saabudes olid mõlemad tööruumid juba suletud.",
        "et-state-passive-b2",
    ),
    AssessmentQuestion(
        "et-g-b2-005",
        "grammar",
        "B2",
        "„Talgulised kontrollisid kohalike elanike parandatud karjaaeda.“ "
        "Milline lause säilitab nii tööjaotuse kui ka tegevuste järjekorra?",
        [
            "Kohalikud elanikud kontrollisid aeda, mille talgulised olid parandanud.",
            "Talgulised kontrollisid aeda, mille kohalikud elanikud olid parandanud.",
            "Talgulised parandasid aeda, mida kohalikud elanikud olid kontrollinud.",
            "Talgulised kontrollisid aeda, mida kohalikud elanikud alles kavatsesid parandada.",
        ],
        "Talgulised kontrollisid aeda, mille kohalikud elanikud olid parandanud.",
        "et-past-participles-b2",
    ),
    AssessmentQuestion(
        "et-g-b2-006",
        "grammar",
        "B2",
        "Koolitaja saatis näited juba esmaspäeval. Pole teada, kas osalejad jõudsid "
        "neid enne tundi uurida. Milline lause väljendab saatmise eesmärki, jättes "
        "tulemuse lahtiseks?",
        [
            "Koolitaja saatis näited varem, nii et kõik jõudsid nendega tutvuda.",
            "Koolitaja saatis näited varem, sest kõik olid nendega juba tutvunud.",
            "Koolitaja saatis näited varem, kuid keegi ei jõudnud nendega tutvuda.",
            "Koolitaja saatis näited varem, et kõik jõuaksid nendega tutvuda.",
        ],
        "Koolitaja saatis näited varem, et kõik jõuaksid nendega tutvuda.",
        "et-purpose-result-b2",
    ),
    AssessmentQuestion(
        "et-g-b2-007",
        "grammar",
        "B2",
        "Toimetus alles kaalub kuutasu vähendamist. Mari tahab öelda, et hinnamuutus "
        "ei paneks teda lehte uuesti tellima. Kuidas ta seda väljendab?",
        [
            "Kuigi kuutasu vähenes, ei tellinud ma lehte uuesti.",
            "Ma ei telliks lehte uuesti, kui kuutasu samaks jääks.",
            "Isegi kui kuutasu väheneks, ei telliks ma lehte uuesti.",
            "Ma telliksin lehe uuesti ainult siis, kui kuutasu väheneks.",
        ],
        "Isegi kui kuutasu väheneks, ei telliks ma lehte uuesti.",
        "et-hypothetical-concession-b2",
    ),
    AssessmentQuestion(
        "et-g-b2-008",
        "grammar",
        "B2",
        "Vesiveski giid räägib: „Suvel ei jätku ratta jaoks vett.“ Kuidas annad selle teate edasi "
        "kaudses kõneviisis, säilitades nii ajamääruse kui ka eituse tähenduse?",
        [
            "Suvel ei jätkuvat ratta jaoks vett.",
            "Suvel jätkuvat ratta jaoks veel vett.",
            "Suvel ei jätkuks ratta jaoks vett.",
            "Kevadel ei jätkuvat ratta jaoks vett.",
        ],
        "Suvel ei jätkuvat ratta jaoks vett.",
        "et-negative-quotative-b2",
    ),
    AssessmentQuestion(
        "et-v-b2-001",
        "vocabulary",
        "B2",
        "Laagri juhendaja ütleb: „Teise loo võtame kõrva järgi.“ Mida ta osalejatelt ootab?",
        [
            "Nad seavad enne alustamist pillid omavahel häälde.",
            "Nad kuulavad viisi ja püüavad seda ilma noodita järele mängida.",
            "Nad loevad nooti ja märgivad üles raskemad kohad.",
            "Nad valivad nimekirjast loo, mida kõik juba tunnevad.",
        ],
        "Nad kuulavad viisi ja püüavad seda ilma noodita järele mängida.",
    ),
    AssessmentQuestion(
        "et-v-b2-002",
        "vocabulary",
        "B2",
        "Sadama teadetetahvlil seisab: „Pika üleveojärjekorra tõttu teeb laev õhtul "
        "lisareisi.“ Mida on tavapärases korralduses muudetud?",
        [
            "Laev sõidab üle väina ühe korra rohkem, kui sõiduplaan ette näeb.",
            "Õhtune väljumine lükatakse järjekorra tõttu hilisemale ajale.",
            "Viimasel väljumisel asendatakse senine laev suurema alusega.",
            "Õhtusele laevale pääsevad kõigepealt eelmüügist pileti ostnud sõitjad.",
        ],
        "Laev sõidab üle väina ühe korra rohkem, kui sõiduplaan ette näeb.",
    ),
    AssessmentQuestion(
        "et-v-b2-003",
        "vocabulary",
        "B2",
        "Meister helistab: „Kohviveski on jälle koos, aga proovikäivitus on veel ees.“ "
        "Mida ta peab enne seadme üleandmist tegema?",
        [
            "Võrdlema uue varuosa mõõte vana osa omadega.",
            "Võtma korpuse lahti, et rikke põhjus leida.",
            "Arvutama kokku varuosade ja töötundide hinna.",
            "Panema masina korraks tööle, et tulemust kontrollida.",
        ],
        "Panema masina korraks tööle, et tulemust kontrollida.",
    ),
    AssessmentQuestion(
        "et-v-b2-004",
        "vocabulary",
        "B2",
        "Juhendaja palub tänavu karjatamiskoormust vähendada. Milline muudatus täidab "
        "selle soovi, kui niidu pindala jääb samaks?",
        [
            "Tuua sama suur kari kevadel kaks nädalat varem niidule.",
            "Vahetada vana karjaaed enne kevadet tugevama vastu.",
            "Hoida sama ajavahemiku jooksul niidul vähem veiseid.",
            "Viia loomade joogiküna teise kohta ja jätta kari niidule.",
        ],
        "Hoida sama ajavahemiku jooksul niidul vähem veiseid.",
    ),
    AssessmentQuestion(
        "et-v-b2-005",
        "vocabulary",
        "B2",
        "Kursuse tutvustuses on eraldi rubriik „Õpiväljundid“. Milline lause sinna sobib?",
        [
            "Kursuse lõpetaja oskab koostada loetava matkakaardi.",
            "Praktilised tunnid toimuvad kooli arvutiklassis.",
            "Kandidaadilt eeldatakse tabelarvutuse algteadmisi.",
            "Rühma suurus sõltub kasutada olevate arvutite arvust.",
        ],
        "Kursuse lõpetaja oskab koostada loetava matkakaardi.",
    ),
    AssessmentQuestion(
        "et-v-b2-006",
        "vocabulary",
        "B2",
        "Sõber näeb artikli pealkirja ja esimest lõiku. Ülejäänud teksti asemel pakutakse "
        "talle tasulist tellimust. Kuidas ta olukorda kõige täpsemalt kirjeldaks?",
        [
            "Toimetus on kogu loo arhiivist eemaldanud.",
            "Otsingufilter on peitnud sama autori teised lood.",
            "Suurem osa artiklist on maksumüüri taga.",
            "Mu telefoni uudiseteavitused on vaigistatud.",
        ],
        "Suurem osa artiklist on maksumüüri taga.",
    ),
    AssessmentQuestion(
        "et-v-b2-007",
        "vocabulary",
        "B2",
        "Ühistu hinnangul on uute lampide tasuvusaeg kolm aastat. Mida see hinnang tähendab?",
        [
            "Kolme aasta pärast tuleb lambid tõenäoliselt uute vastu vahetada.",
            "Kolme aastaga peaks sääst katma lampide ostu ja paigalduse kulu.",
            "Kolmeks aastaks on kokku lepitud muutumatu elektrihind.",
            "Esimesed kolm aastat kuulub lampide hooldus ostuhinna sisse.",
        ],
        "Kolme aastaga peaks sääst katma lampide ostu ja paigalduse kulu.",
    ),
    AssessmentQuestion(
        "et-v-b2-008",
        "vocabulary",
        "B2",
        "Külaselts palub talletada endiste veskiliste mälestusi. Millise töö võtaksid "
        "selle ülesande täitmiseks esimesena ette?",
        [
            "Otsiksin ehitusjoonistelt veski algse asukoha.",
            "Võrdleksin veskikivi mõõte naaberküla omaga.",
            "Koostaksin nimekirja järgmisel aastal avatavatest veskitest.",
            "Salvestaksin nende inimeste lugusid, kes tõid omal ajal veskisse vilja.",
        ],
        "Salvestaksin nende inimeste lugusid, kes tõid omal ajal veskisse vilja.",
    ),
    AssessmentQuestion(
        "et-r-b2-001",
        "reading",
        "B2",
        "„Laagri avakontserdil esinesid saare pillimehed seekord kõigepealt. "
        "Mandrilt tulijate pillid olid küll juba kohal, aga mängijad ise ootasid alles "
        "sadamas. Nende buss ei mahtunud samale laevale kui pillidega kaubik.“ "
        "Miks oli kasulik alustada kohalike muusikutega?",
        [
            "Nii said kohalikud proovida mandrilt toodud pille enne nende omanikke.",
            "Nii jäi bussijuhile aega pillid sadamast kontserdipaika tuua.",
            "Nii sai kontsert alata enne mandrilt tulevate muusikute saabumist.",
            "Nii jõudsid mandri muusikud koos kaubikuga varasemale laevale.",
        ],
        "Nii sai kontsert alata enne mandrilt tulevate muusikute saabumist.",
    ),
    AssessmentQuestion(
        "et-r-b2-002",
        "reading",
        "B2",
        "Paranduskohviku teade: „Võtame viimase uue töö vastu tund enne sulgemist. "
        "Kui eelmisel korral jäi asi varuosa puudumise tõttu pooleli ja vajalik osa on "
        "nüüd kaasas, minge otse oma meistri juurde.“ Kümme minutit pärast uute tööde "
        "vastuvõtu lõppu toob Liis tagasi pooleldi parandatud raadio ja vajaliku lüliti. "
        "Mida soovitatakse tal teha?",
        [
            "Jätta lüliti vastuvõtulauda ja tuua raadio järgmisel korral uuesti.",
            "Panna raadio uue tööna kirja, sest nüüd on ka varuosa olemas.",
            "Oodata järgmise korrani, sest tänaseks on kõik tööd lõpetatud.",
            "Pöörduda kohe inimese poole, kes eelmisel korral raadioga tegeles.",
        ],
        "Pöörduda kohe inimese poole, kes eelmisel korral raadioga tegeles.",
    ),
    AssessmentQuestion(
        "et-r-b2-003",
        "reading",
        "B2",
        "„Rannaniitu vaadates võib jääda mulje, et talgulised on mõnes kohas töö pooleli "
        "jätnud. Pikema rohuga laigud valiti aga juba kevadel välja. Järgmisel suvel "
        "jäetakse niitmata teised kohad, et putukatel oleks igal aastal varju.“ "
        "Millele kirjutaja tähelepanu juhib?",
        [
            "Töö lõpetamiseks tuleb igal suvel leida rohkem talgulisi.",
            "Ebaühtlane niitmine on osa läbimõeldud hooldusviisist.",
            "Niitmata osad jäävad aastateks samadesse kohtadesse.",
            "Putukate rohkuse tõttu lükati kogu niitmine kevadest suvesse.",
        ],
        "Ebaühtlane niitmine on osa läbimõeldud hooldusviisist.",
    ),
    AssessmentQuestion(
        "et-r-b2-004",
        "reading",
        "B2",
        "„Kaalusin kaht sama hinnaga koolitust. Esimene kestis poole vähem aega, ent "
        "seal sai oma töö kohta kommentaare alles viimasel kohtumisel. Teisel kursusel "
        "vaatas juhendaja iga kavandi üle, enne kui järgmisega alustasime. Nüüd, kolmanda "
        "kavandi juures, ei kahetse ma neid lisalaupäevi sugugi.“ Mida õppija väärtustab?",
        [
            "Võimalust kasutada saadud nõuandeid juba järgmise töö juures.",
            "Võimalust esitada kõik kavandid korraga kursuse viimases tunnis.",
            "Võimalust saada sama raha eest kahe kursuse materjalid.",
            "Võimalust jätta pärast kolmandat kohtumist laupäevad vabaks.",
        ],
        "Võimalust kasutada saadud nõuandeid juba järgmise töö juures.",
    ),
    AssessmentQuestion(
        "et-r-b2-005",
        "reading",
        "B2",
        "„Lülitasite täna välja tellimuse automaatse pikenemise. Uut arvet me ei saada. "
        "Teie ligipääs tasulistele lugudele lõpeb jooksva arveldusperioodi viimasel "
        "päeval. Selle perioodi eest tasutud summat me ei tagasta.“ Arveldusperiood "
        "lõpeb kahe nädala pärast. Milline õigus jääb lugejale teate järgi alles?",
        [
            "Küsida kahe kasutamata nädala eest raha tagasi ja lugeda edasi tasuta.",
            "Lugeda kohe pärast muudatust ainult neid lugusid, mis on kõigile avatud.",
            "Hoida ligipääsu kuu lõpuni, kui ta tasub veel ühe saadetava arve.",
            "Lugeda tasulisi lugusid veel kaks nädalat ilma uue makseta.",
        ],
        "Lugeda tasulisi lugusid veel kaks nädalat ilma uue makseta.",
    ),
    AssessmentQuestion(
        "et-r-b2-006",
        "reading",
        "B2",
        "„Uued andurid paigaldati aprillis. Märtsiga võrreldes oli mai elektriarve "
        "viiendiku võrra väiksem. Samal ajal langes elektri hind ja õhtud muutusid "
        "valgemaks. Juhatus palus enne järgmise ostu otsustamist esitada ka tarbitud "
        "kilovatt-tundide arvu.“ Mille suhtes on juhatus ettevaatlik?",
        [
            "Väiksem rahasumma ei näita üksi, kui palju energiat just andurid säästsid.",
            "Maikuu arve põhjal ei ole võimalik teada saada andurite ostuhinda.",
            "Valgemate õhtute tõttu tuleb andurid tõenäoliselt sügisel välja vahetada.",
            "Elektri odavnemise tõttu ei ole arvesti näite enam võimalik võrrelda.",
        ],
        "Väiksem rahasumma ei näita üksi, kui palju energiat just andurid säästsid.",
    ),
    AssessmentQuestion(
        "et-r-b2-007",
        "reading",
        "B2",
        "„Veskiratta all nägin ise kivisse raiutud aastaarvu. See olevat aasta, mil "
        "veski uuesti käima pandi, rääkis mulle naabertalu perenaine. Arhiivist leidsin "
        "sama aasta kohta vaid silla remondi arve.“ Mida kinnitab jutustaja isiklik "
        "tähelepanek veski juures?",
        [
            "Sel aastal hakati pärast pikka vaheaega uuesti vilja jahvatama.",
            "Silda ja veskit parandati ühe ja sama töö käigus.",
            "Veskiratta all oli kivil aastaarv, mille tähendus vajab veel kontrollimist.",
            "Naabertalu perenaine oli ise veski taaskäivitamise juures.",
        ],
        "Veskiratta all oli kivil aastaarv, mille tähendus vajab veel kontrollimist.",
    ),
    AssessmentQuestion(
        "et-r-b2-008",
        "reading",
        "B2",
        "Külaseltsi märkmed: „Möldri pojapoja sõnul lõppes töö veskis enne sõda. "
        "Kaks elanikku mäletavad aga, et käisid seal veel sõja järel vilja jahvatamas. "
        "Hiljem selgus, et pere müüs veski sõja eel naabrile.“ Kuidas võiks neid "
        "meenutusi omavahel sobitada?",
        [
            "Möldri pere võis veski tagasi osta enne seda, kui sõda algas.",
            "Pojapoeg võis mõelda oma pere töö lõppu, uus omanik aga jätkas jahvatamist.",
            "Mõlemad elanikud võisid sõja järel käia üksnes veski müüki vormistamas.",
            "Mälestused võisid puudutada eri külasid, kus elasid sama nimega möldrid.",
        ],
        "Pojapoeg võis mõelda oma pere töö lõppu, uus omanik aga jätkas jahvatamist.",
    ),
]
