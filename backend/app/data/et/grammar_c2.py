"""Eesti keele C2-taseme grammatika, stiil ja keelekasutus."""

from app.data._types import GrammarExample, GrammarMistake, GrammarTopic

C2_GRAMMAR_TOPICS: list[GrammarTopic] = [
    GrammarTopic(
        "et-ironic-exclamation-c2",
        "No on alles vastuvõtt! Imetlus või pilge?",
        "C2",
        "Iroonia ja huumor",
        "Tee olukorra põhjal kindlaks, mis hinnangu kõneleja annab.",
        "Hüüatuses „On alles vastuvõtt!“ tõstab „alles“ esile midagi erakordset. "
        "See, kas erakordne on külalistele osutatud au või hoopis võõrustajate hoolimatus, "
        "selgub ümbrusest. Kõnes annab vihje ka see, kui pikalt kõneleja mõnd sõna venitab.",
        rules=[
            "Võrdle hüüatust sellega, mida külaline näeb ja mida ta ootas.",
            "Erista rõhutavat sõna „alles“ ajamäärusest, nagu lauses „Jõudsin alles eile“.",
        ],
        examples=[
            GrammarExample(
                "No on alles vastuvõtt! Isegi orkester on meile sadamasse vastu tulnud."
            ),
            GrammarExample(
                "No on alles vastuvõtt! Värav lukus ja koer lahti.",
                note="Oodatud külalislahkusest pole jälgegi.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "„On alles ilm!“ tähendab, et ilm läks just praegu ilusaks.",
                "„On alles ilm!“ väljendab üllatust ilma üle. Põhjuse annab olukord.",
                "Rõhutav „alles“ ei näita siin, millal ilm muutus.",
            ),
        ],
        related=["et-dismissive-kah-c2", "et-missing-only-c2"],
    ),
    GrammarTopic(
        "et-dismissive-kah-c2",
        "Kah mul asjatundja!",
        "C2",
        "Iroonia ja huumor",
        "Tunne ära kõnekeelne viis kellegi tähtsust või saavutust pisendada.",
        "Hüüatus „Kah mul asjatundja!“ seab kahtluse alla, kas inimene talle antud "
        "nimetust väärib. Sõna „mul“ väljendab kõneleja suhtumist. Lauses „Mul on kah "
        "üks tuttav asjatundja“ lisab „kah“ seevastu uue näite.",
        rules=[
            "Vaata, kas „kah“ tähendab „samuti“ või alustab tõrjuvat hüüatust.",
            "Arvesta, et võõrale öeldud „Kah mul mure!“ võib kõlada üleolevalt.",
        ],
        examples=[
            GrammarExample("Kah mul kalamees! Unustasin ridva koju."),
            GrammarExample(
                "„Ma oskan juba vett keeta.“ – „Kah mul saavutus!“",
                note="Sõprade vahel võib vastus olla heatahtlik torge.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Kah mul meister! Kas saaksin teie käest nõu küsida?",
                "Te olete tõeline meister! Kas saaksin teie käest nõu küsida?",
                "Kui soovid võõrast siiralt tunnustada, mõjub esimene hüüatus pilkena.",
            ),
        ],
        related=["et-ironic-exclamation-c2", "et-ega-ometi-c2"],
    ),
    GrammarTopic(
        "et-missing-only-c2",
        "Puudub veel, et …",
        "C2",
        "Iroonia ja huumor",
        "Erista viimast vajalikku sammu soovimatust lisahädast.",
        "Kui loetleme äpardusi ja lisame „Puudub veel, et …“, maalime sageli silme ette "
        "järgmise võimaliku viperuse. Tingiv kõneviis jätab selle kujutluseks. Seevastu "
        "lauses „Puudub veel üks allkiri“ võib tõesti juttu olla sellest, mida vajame.",
        rules=[
            "Kontrolli, kas nimetatud sündmus muudaks olukorra paremaks või veel hullemaks.",
            "Ära esita kardetud sündmust ümberjutustuses juba toimunud tõsiasjana.",
        ],
        examples=[
            GrammarExample("Paat lekib ja aer on pooleks. Puudub veel, et hakkaks sadama!"),
            GrammarExample(
                "See veel puuduks, et me oma pulma hiljaks jääksime!",
                note="Kõnelejat pahandab juba mõte võimalikust hilinemisest.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "„Puudub veel, et mootor seiskuks!“ Järelikult mootor seiskuski.",
                "„Puudub veel, et mootor seiskuks!“ Kõneleja kardab ka mootori seiskumist.",
                "Tingiva kõneviisi vorm „seiskuks“ jätab tagajärje lahtiseks.",
            ),
        ],
        related=["et-ironic-exclamation-c2", "et-could-have-c2"],
    ),
    GrammarTopic(
        "et-borrowed-label-c2",
        "Nagu ta ise ütles: võõras hinnang oma lauses",
        "C2",
        "Hääled tekstis",
        "Näita, kelle sõnu sa oma jutusse põimid.",
        "Mõnikord pärineb kogu lausest ainult üks värvikas väljend teiselt kõnelejalt. "
        "Kiil „nagu ta ise ütles“ aitab määrata, kelle sõnavalikuga on tegu. Jutumärgid "
        "üksi võivad väljendada ka kirjutaja iroonilist suhtumist.",
        rules=[
            "Pane jutumärkidesse täpselt see osa, mille sõnastuse oled üle võtnud.",
            "Kui kiil katkestab lause, märgi nii kiilu algus kui ka lõpp.",
        ],
        examples=[
            GrammarExample("See oli, nagu tüürimees ise ütles, „pisike kõrvalepõige“ Rootsi."),
            GrammarExample(
                "Tema „suvila“ – nii nimetas ta vana paadikuuri – seisis keset kadakaid.",
                note="Paadikuuri nimetus pärineb selle omanikult.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "See oli, nagu Mari ütles „sajandi saak“.",
                "See oli, nagu Mari ütles, „sajandi saak“.",
                "Teine koma lõpetab kiilu enne Mari sõnade tsiteerimist.",
            ),
        ],
        related=["et-echo-question-c2", "et-free-indirect-voice-c2"],
    ),
    GrammarTopic(
        "et-echo-question-c2",
        "Mina ja kade? Uskumatu väite kordamine",
        "C2",
        "Hääled tekstis",
        "Korda kaaslase antud hinnangut nii, et kuulaja tajub su vastuseisu.",
        "Küsimuses „Mina ja kade?“ kõrvutab kõneleja ennast omadusega, mida teine talle "
        "omistas. Öeldis jääb ütlemata. Sellise küsimusega saab osutada, et need kaks "
        "ei sobi kõneleja meelest kokku. Järgnev põhjendus näitab, millele ta vastu vaidleb.",
        rules=[
            "Teisele inimesele öeldud „sina“ muutub tema vasturepliigis sõnaks „mina“.",
            "Taasta mõttes täisküsimus, näiteks „Kas sa tõesti arvad, et ma olen kade?“.",
        ],
        examples=[
            GrammarExample(
                "„Sa oled vist kade.“ – „Mina ja kade? Ma ise esitasin ta auhinnakandidaadiks!“"
            ),
            GrammarExample(
                "Meie ja vaiksed naabrid? Sa pole meid veel jaanipäeval kuulnud.",
                note="Kõneleja seab kahtluse alla hoopis kiitva hinnangu.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Kui vastan mulle öeldud „Sa oled kitsi“ peale „Sina ja kitsi?“, kaitsen ennast.",
                "Kui vastan „Mina ja kitsi?“, vaidlustan mulle antud hinnangu.",
                "Sõnaga „sina“ pööraksid tähelepanu oma vestluskaaslasele.",
            ),
        ],
        related=["et-borrowed-label-c2", "et-dismissive-kah-c2"],
    ),
    GrammarTopic(
        "et-free-indirect-voice-c2",
        "Siirdkõne: tegelase mõte jutustaja lauses",
        "C2",
        "Hääled tekstis",
        "Leia kolmandas isikus jutustatud loos tegelase enda küsimused ja hinnangud.",
        "Siirdkõnes võib tegelane jääda kolmandasse isikusse, kuigi sõnavalik, hüüatused "
        "ja ajamäärused lähtuvad tema vaatepunktist. Üleminekut ei pruugi märkida jutumärgid "
        "ega saatelause. Mõtle, kelle jaoks on loos parajasti „siin“ ja „praegu“.",
        rules=[
            "Otsi tegelast, kelle teadmiste või kartustega järgnev mõte sobib.",
            "Otsekõnet taastades muuda ka käändes asesõnu ja säilita kahtlust väljendavad sõnad.",
        ],
        examples=[
            GrammarExample(
                "Leena vaatas tühja kaid. Kas nad olidki ta siia üksi jätnud?",
                note="Leena mõte: „Kas nad ongi mu siia üksi jätnud?“",
            ),
            GrammarExample(
                "Poisid pugesid kuuri. Ega neid ometi siit otsima tulda!",
                note="Poiste endi sõnadega: „Ega meid ometi siit otsima tulda!“",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Karl ohkas. Kes teda nüüd usuks? → „Keda ma nüüd usuksin?“",
                "Karl ohkas. Kes teda nüüd usuks? → „Kes mind nüüd usuks?“",
                "Karl kahtleb, kas teised teda usuvad. Küsimuse suund peab samaks jääma.",
            ),
        ],
        related=["et-borrowed-label-c2", "et-historic-present-c2"],
    ),
    GrammarTopic(
        "et-focus-liide-c2",
        "Rõhuliite koht: „kaptenilegi“ ja „merekaartki“",
        "C2",
        "Tähenduse täpsus",
        "Seo rõhuliide selle sõnaga, mida soovid esile tõsta.",
        "Liide „-gi“ või „-ki“ võib lisada kellegi juba nimetatud rühma või rõhutada "
        "üllatavat asjaolu. Lause „Marilegi saadeti kutse“ võib olenevalt ümbrusest "
        "tähendada, et kutse sai ka Mari või et isegi Mari sai kutse.",
        rules=[
            "Lisa rõhuliide käändelõpu järele: „kaptenilegi“, „saarteltki“.",
            "Vali liite kuju vahetult eelneva hääliku järgi: „temagi“, aga „meestki“.",
        ],
        examples=[
            GrammarExample(
                "Kaart anti tüürimehele ja viimaks kaptenilegi.",
                note="Saajate hulka lisandub kapten.",
            ),
            GrammarExample(
                "Kaptenile anti kompass ja viimaks merekaartki.",
                note="Esile tõuseb ootamatu lisaese.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Lauljaid saabus väikestelt saarteltgi.",
                "Lauljaid saabus väikestelt saarteltki.",
                "Sõnavormi „saartelt“ lõpus on t, mille järel kasutatakse liidet „-ki“.",
            ),
        ],
        related=["et-negation-scope-c2", "et-limit-precision-c2"],
    ),
    GrammarTopic(
        "et-negation-scope-c2",
        "Mitte kõik, mitte ükski ja mõni üksik",
        "C2",
        "Tähenduse täpsus",
        "Piiritle eitus nii, et üks erand ei muutuks väiteks terve rühma kohta.",
        "Ütlusega „Mitte kõik ei tulnud“ lükkame ümber väite, et kohal olid kõik. "
        "Puudujate täpne arv jääb teadmata. „Mitte ükski ei tulnud“ välistab iga osaleja. "
        "Kui ütleme „tuli mõni üksik“, teame sedagi, et kohal oli vähe inimesi.",
        rules=[
            "Kui eitus võib jääda kahemõtteliseks, sõnasta teadaolev erand jaatavalt.",
            "Koos sõnadega „mitte ükski“ kasuta öeldises eitust: „ei vastanud“.",
        ],
        examples=[
            GrammarExample("Mitte kõik lepingule alla kirjutanud ei olnud koosolekul kohal."),
            GrammarExample("Ükski kohalolija ei vaidlustanud hääletustulemust."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Mitte kõik ei hääletanud poolt. Järelikult oli enamik vastu.",
                "Mitte kõik ei hääletanud poolt. Vähemalt üks inimene ei andnud poolthäält.",
                "Vastuhäälte arv jääb lahtiseks. Mõni võis ka erapooletuks jääda.",
            ),
        ],
        related=["et-focus-liide-c2", "et-limited-concession-c2"],
    ),
    GrammarTopic(
        "et-limit-precision-c2",
        "Alla kümne, kuni kümme ja kümnest alates",
        "C2",
        "Tähenduse täpsus",
        "Täpsusta, kas piirväärtus kuulub lubatud vahemikku.",
        "Arvu puhul jätab „alla kümne“ kümne välja, „kuni kümme“ hõlmab ka kümmet. "
        "Kui lubatud suurus sõltub sellest, kas rühmas on üheksa või kümme inimest, "
        "saab piiri üle kontrollida just kümneliikmelise rühma näitel.",
        rules=[
            "Sõna „alla“ järel kasuta siin omastavat: „alla kümne inimese“.",
            "Kui piir peab kindlasti selgeks saama, lisa „kaasa arvatud“ või nimeta piirjuht.",
        ],
        examples=[
            GrammarExample("Alla kümne osalejaga rühmale eraldi giidi ei saadeta."),
            GrammarExample(
                "Rühmas võib olla kuni kümme inimest, saatja kaasa arvatud.",
                note="Ühe saatjaga saab kaasa tulla kõige rohkem üheksa külalist.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Alla kümne aasta vanused lapsed pääsevad tasuta sisse, seega ka kümneaastased.",
                "Alla kümne aasta vanused lapsed pääsevad tasuta sisse, seega ka üheksa-aastased.",
                "Kümnendal sünnipäeval pole laps enam alla kümne aasta vana.",
            ),
        ],
        related=["et-negation-scope-c2", "et-spoken-repair-c2"],
    ),
    GrammarTopic(
        "et-idiom-object-c2",
        "Pead murdma: sihitis püsiühendis",
        "C2",
        "Kõnekäänud ja sõnamäng",
        "Säilita kujundliku väljendi sihitise kääne ka siis, kui ülesanne saab lõpuks tehtud.",
        "Ühendis „pead murdma“ on sõna „pea“ osastavas käändes. See väljend kirjeldab "
        "pingsat mõttetööd. Ka pärast lahenduse leidmist ütleme „murdsin pead“. Tulemuse "
        "saab esile tuua järgmise tegusõnaga: „lahendasin mõistatuse“.",
        rules=[
            "Küsi „mille üle?“ ja ütle näiteks „murdsin selle mõistatuse üle pead“.",
            "Erista mõttetöö kirjeldust selle tulemusest, kui valid kummagi verbi sihitist.",
        ],
        examples=[
            GrammarExample("Murdsin pead, kuidas nii suur paat üldse kuuri sisse mahtus."),
            GrammarExample("Mehed murdsid tükk aega luku kallal pead ja leidsid viimaks võtme."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Murdsin selle vihje üle pea ja lahendasin mõistatuse.",
                "Murdsin selle vihje üle pead ja lahendasin mõistatuse.",
                "Pingsa mõtlemise tähenduses on kinnistunud osastav „pead“.",
            ),
        ],
        related=["et-idiom-roles-c2", "et-idiom-wordplay-c2"],
    ),
    GrammarTopic(
        "et-idiom-roles-c2",
        "Jäi mulle silma või hoidsin tal silma peal?",
        "C2",
        "Kõnekäänud ja sõnamäng",
        "Erista märkajat, märgatut ja inimest, keda teadlikult jälgitakse.",
        "Lauses „Laps jäi mulle silma“ on märkaja alaleütlevas käändes ja laps on alus. "
        "Lauses „Hoidsin lapsel silma peal“ jälgin last ise ning laps on alalütlevas "
        "käändes. Käändelõpu vahetusega muutub ka olukorra kirjeldus.",
        rules=[
            "Küsi „Kellele ta silma jäi?“ ja „Kellel ta silma peal hoidis?“.",
            "Teise inimese juttu edasi andes kontrolli, kes kellel silma peal hoidis.",
        ],
        examples=[
            GrammarExample("Sadamas jäi mulle silma punase mütsiga tüdruk."),
            GrammarExample(
                "Tüdruku palvel hoidsin ta seljakotil silma peal, kuni ta pileti ostis."
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Kas sa hoiaksid mu kohvrile silma peal?",
                "Kas sa hoiaksid mu kohvril silma peal?",
                "Valvatav asi on selles väljendis alalütlevas käändes.",
            ),
        ],
        related=["et-idiom-object-c2", "et-idiom-wordplay-c2"],
    ),
    GrammarTopic(
        "et-idiom-wordplay-c2",
        "Kuidas plaan ja paat põhja läksid",
        "C2",
        "Kõnekäänud ja sõnamäng",
        "Seo ühe öeldisega kaks alust, mille puhul sama väljend saab eri tähenduse.",
        "Kui paat läheb põhja, siis see upub. Kui äri läheb põhja, siis see ebaõnnestub. "
        "Kahe tähenduse kõrvutamisel võib korduva öeldise ära jätta. Kuulaja peab selle "
        "ise juurde mõtlema ja teise aluse juures uutmoodi tõlgendama.",
        rules=[
            "Vali kaks alust, millega sama öeldist saab loomulikult kasutada.",
            "Kui taastad väljajäetud öeldise, kohanda selle arv teise alusega.",
        ],
        examples=[
            GrammarExample("Kõigepealt läks põhja paat, siis ka meie pereäri."),
            GrammarExample(
                "Vette kukkus mu telefon ja koos sellega ka kõik mu puhkuseplaanid.",
                note="Telefon sai märjaks ja plaanid jäid teostamata.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Paat läks põhja ja meie lootused läks samuti põhja.",
                "Paat läks põhja ja meie lootused läksid samuti põhja.",
                "Kui teises osalauses on alus „meie lootused“, on korduv öeldis mitmuses.",
            ),
        ],
        related=["et-idiom-roles-c2", "et-ironic-exclamation-c2"],
    ),
    GrammarTopic(
        "et-des-agent-c2",
        "Sadama poole sõites ja laeva saabudes",
        "C2",
        "Registri vahetamine",
        "Tee lühendatud lauses kindlaks, kes või mis liigub.",
        "Kui des-vormil pole omaette tegijat, seostub see enamasti põhilause tegijaga. "
        "Kui tegijad erinevad, võib des-vormi juurde kuuluda omastavas käändes tegija, "
        "näiteks „laeva saabudes“. Ettelugemisel saab selle asendada kui-lausega.",
        rules=[
            "Taasta kõigepealt mõlemad tegevused pöördelise tegusõnaga.",
            "Kui tegevustel on eri tegijad, nimeta kumbki ümberjutustuses selgelt.",
        ],
        examples=[
            GrammarExample("Sadama poole sõites nägi loots madalikul purjekat."),
            GrammarExample(
                "Lootsi saabudes oli purjekas juba madalikult lahti pääsenud.",
                note="Kui loots saabus, oli purjekas juba vabas vees.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Sadama poole sõites purunes kapteni taskus kell.",
                "Kui kapten sõitis sadama poole, purunes tal taskus kell.",
                "Kui sõitja on kapten, aitab tema nimetamine vältida muljet, et sõitis kell.",
            ),
        ],
        related=["et-impersonal-recasting-c2", "et-historic-present-c2"],
    ),
    GrammarTopic(
        "et-impersonal-recasting-c2",
        "Otsustati ja tehti: nimetamata tegija",
        "C2",
        "Registri vahetamine",
        "Muuda umbisikuline arhiiviteade suuliseks looks ilma puuduvaid nimesid lisamata.",
        "Vormid „otsustati“ ja „lubati“ annavad teada, et keegi tegi otsuse või andis loa. "
        "Kui samas lauses nimetatakse ehitajat, ei pruugi tema olla loa andja. "
        "Kui allikas tegijat ei nimeta, ära lisa teda ka ümberjutustusse.",
        rules=[
            "Erista otsustaja, loa saaja ja töö tegija.",
            "Võid rääkida loa saajast ka siis, kui loa andja pole teada: „nad said loa“.",
        ],
        examples=[
            GrammarExample("Paadimeestel lubati vana kuur lammutada."),
            GrammarExample(
                "Paadimehed said loa kuur maha võtta. Kes loa andis, kirjas ei ole.",
                note="Jutustaja jätab otsustaja lahtiseks.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Külavanemale tehti ülesandeks leida paat. Seega andis käsu külavanem.",
                "Külavanemale tehti ülesandeks leida paat. Paadi pidi leidma külavanem.",
                "Alaleütlev „külavanemale“ osutab siin ülesande saajale.",
            ),
        ],
        related=["et-des-agent-c2", "et-borrowed-label-c2"],
    ),
    GrammarTopic(
        "et-historic-present-c2",
        "Ja korraga näen: olevik minevikuloos",
        "C2",
        "Registri vahetamine",
        "Too möödunud sündmus kuulaja silme ette ja märgi tagasipöördumine jutustamisaega.",
        "Kui loo aeg on teada, võib jutustaja põneval hetkel minna üle olevikule. "
        "Sõnad „nüüd“ ja „praegu“ võivad siis viidata hoopis kunagisele hetkele. "
        "Tagasipöördumisel tänapäeva aitab sellest märku anda näiteks „veel tänapäevalgi“.",
        rules=[
            "Seo lugu enne ajavormi vahetust kindla aasta, päeva või varasema kogemusega.",
            "Arhiivi jaoks kokkuvõtet tehes taasta sündmuste tegelik ajaline järjestus.",
        ],
        examples=[
            GrammarExample("Olin siis kümnene. Seisan kail ja korraga näen, et meri vahutab."),
            GrammarExample(
                "On aasta 1936. Siia kerkib uus võrgukuur. Tänapäeval asub samas majas kohvik.",
                note="Kaks olevikuvormi viitavad eri aegadele.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Vanaisa jutustab oma esimesest merereisist: „Nüüd hakkab torm.“ Torm algab täna.",
                "Vanaisa sõnad „Nüüd hakkab torm“ viivad meid tema esimese merereisi aega.",
                "Ajavormi tõlgendamisel lähtu sellest, millisesse hetke jutustaja kuulaja asetab.",
            ),
        ],
        related=["et-free-indirect-voice-c2", "et-des-agent-c2"],
    ),
    GrammarTopic(
        "et-ega-ometi-c2",
        "Ega sa ometi …? Küsimusse peidetud ootus",
        "C2",
        "Vestluse varjundid",
        "Tunne ära küsija kartus ja vasta nii, et sinu tegu jääks üheselt mõistetavaks.",
        "Küsimusega „Ega sa ometi kirja ära saatnud?“ annab kõneleja sageli mõista, "
        "et ta loodab eitavat vastust. Kui küsitu on siiski juhtunud, hajutab kõhkluse "
        "vastus, milles kordad tegusõna ja täpsustad asjaolusid.",
        rules=[
            "Erista küsija ootust sellest, mida ta juba kindlalt teab.",
            "Kui küsimuses on mitu oletust, vasta esmalt sellele, millest võib tekkida tüli.",
        ],
        examples=[
            GrammarExample("„Ega sa ometi kõigile kirjutanud?“ – „Kirjutasin ainult juhatajale.“"),
            GrammarExample(
                "„Ega te ometi jala tulnud?“ – „Tulime küll. Tee oli juba lahti lükatud.“",
                note="Vastaja kinnitab tegu, mida küsija pidas ebatõenäoliseks.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "„Ega sa ometi võtmeid ära andnud?“ – „Ei, andsin küll.“",
                "„Ega sa ometi võtmeid ära andnud?“ – „Andsin küll, aga ainult varuvõtmed.“",
                "Kui tahad üleandmist selgelt kinnitada, jäta eksitav alguseitus ära.",
            ),
        ],
        related=["et-could-have-c2", "et-tentative-assent-c2"],
    ),
    GrammarTopic(
        "et-could-have-c2",
        "Oleksid võinud ju helistada",
        "C2",
        "Vestluse varjundid",
        "Erista tagantjärele antud hinnangut veel täidetavast palvest.",
        "Mineviku tingiv kõneviis koos sõnaga „võima“ toob esile kasutamata võimaluse. "
        "Kui kõneleja on pidanud tund aega ootama, võib „oleksid ju võinud“ väljendada "
        "etteheidet. „Võiksid“ sobib ka siis, kui helistada jõuab veel.",
        rules=[
            "Tee kindlaks, millal oleks kõneleja oodatud teost kasu olnud.",
            "Tulevikku suunatud palves nimeta järgmine olukord ja soovitud tegevus.",
        ],
        examples=[
            GrammarExample(
                "Oleksid võinud ju märku anda, et sa ei tule. Ma ootasin viimase bussini."
            ),
            GrammarExample("Kui sul järgmine kord plaan muutub, võiksid mulle kohe helistada."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Järgmine kord oleksid võinud mulle enne väljasõitu helistada.",
                "Järgmine kord võiksid mulle enne väljasõitu helistada.",
                "Praegu esitatud palve tulevase sõidu kohta sobib oleviku tingivasse kõneviisi.",
            ),
        ],
        related=["et-ega-ometi-c2", "et-missing-only-c2"],
    ),
    GrammarTopic(
        "et-tentative-assent-c2",
        "Mul poleks selle vastu midagi",
        "C2",
        "Vestluse varjundid",
        "Erista vastuväidete puudumist enda peale võetud kohustusest.",
        "Eitavas lauses „Mul poleks selle vastu midagi“ võib peituda üsna soe nõusolek. "
        "Selle ulatus oleneb eelnenud ettepanekust. Kui jutt oli ühise peo korraldamisest, "
        "ei selgu vastusest veel, kes koha kinni paneb.",
        rules=[
            "Taasta eelmisest repliigist, millele „selle“ viitab.",
            "Kui ülesanne on veel jaotamata, küsi eraldi, kes on valmis selle enda peale võtma.",
        ],
        examples=[
            GrammarExample("Mul poleks selle vastu midagi, kui me sel aastal saarel kohtuksime."),
            GrammarExample(
                "Koht sobib mulle küll. Kas soovid, et ma ka laevaajad järele vaataksin?",
                note="Vastaja eristab koha heakskiitmist oma võimalikust ülesandest.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Peetril polnud väljasõidu vastu midagi, seega lubas ta meid kohale sõidutada.",
                "Peetrile väljasõit sobis. Veel tuleb küsida, kas ta saaks meid sõidutada.",
                "Üldine poolehoid ei määra veel kindlaks autojuhti.",
            ),
        ],
        related=["et-ega-ometi-c2", "et-limited-concession-c2"],
    ),
    GrammarTopic(
        "et-concessive-tahes-c2",
        "Olgu hind kui tahes soodne",
        "C2",
        "Avalik arutelu",
        "Sõnasta järeldus, mis kehtib sõltumata mõne omaduse määrast.",
        "Ühendis „olgu hind kui tahes soodne“ avab möönev kõneviis võimaluse kaaluda "
        "ka kõige soodsamat hinda. Järgmises osalauses selgub, mis jääb sellest hoolimata "
        "kehtima. Sama mõtte saab edasi anda sõnadega „ükskõik kui“.",
        rules=[
            "Kirjuta püsiühendi „kui tahes“ osad lahku.",
            "Erista mõttelist mööndust väitest, et hind ongi soodne.",
        ],
        examples=[
            GrammarExample("Olgu hind kui tahes soodne, päästevarustuseta paati me ei osta."),
            GrammarExample(
                "Olgu soovijaid kui palju tahes, ühe reisiga viime üle kuni kuus inimest.",
                note="Sõitjate ülempiir ei olene järjekorra pikkusest.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Olgu ilm kuitahes ilus, ilma loata me merele ei lähe.",
                "Olgu ilm kui tahes ilus, ilma loata me merele ei lähe.",
                "Selles mööndust väljendavas ühendis on „kui“ ja „tahes“ eraldi sõnad.",
            ),
        ],
        related=["et-limited-concession-c2", "et-limit-precision-c2"],
    ),
    GrammarTopic(
        "et-limited-concession-c2",
        "Seda küll, aga …",
        "C2",
        "Avalik arutelu",
        "Tunnusta üht väidet nii, et sa ei kiidaks kogemata heaks ka sellest tehtud järeldust.",
        "Vastuses „Seda küll, aga …“ viitab „seda“ eelneva kõneleja öeldule. Kui tema "
        "repliigis oli mitu väidet, tasub sõna „seda“ asemel korrata just seda väidet, "
        "millega nõustud. „Küll“ võib paikneda ka möönduse sees.",
        rules=[
            "Sõnasta mööndus enne vastuväidet ja eralda vastandavad osalaused komaga.",
            "Kui vaidluse all on järeldus, ütle otse, milline seos vajab veel tõendamist.",
        ],
        examples=[
            GrammarExample("Tee on nüüd küll laiem, aga ohutut ülekäiku pole endiselt."),
            GrammarExample(
                "„Uus liin oleks odavam.“ – „Seda küll, aga kui kaua sõit siis kestaks?“",
                note="Vastaja tunnistab hinnaeelist ja küsib teise valikukriteeriumi kohta.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Nõustun, et sadam on väike ja tuleb sulgeda, aga sulgemist ma ei toeta.",
                "Sadam on küll väike, aga sulgemist ma ei toeta.",
                "Kui nõustud üksnes suuruse hinnanguga, jäta sulgemisettepanek mööndusest välja.",
            ),
        ],
        related=["et-concessive-tahes-c2", "et-spoken-repair-c2"],
    ),
    GrammarTopic(
        "et-spoken-repair-c2",
        "Õigemini, täpsemalt ja parandan",
        "C2",
        "Avalik arutelu",
        "Anna kuulajale märku, kas täpsustad öeldut või võtad eksliku teate tagasi.",
        "Sõnaga „täpsemalt“ võib üldiselt kohanimelt liikuda konkreetse aadressini. "
        "„Õigemini“ juhatab sageli sisse sobivama sõnastuse. Kui esimese teate järgi "
        "tegutsemine tooks kahju, ütle „parandan“ ja korda parandatud teadet tervikuna.",
        rules=[
            "Tee selgeks, milline osa varasemast teatest asendatakse.",
            "Kui muudad ainult kellaaega, korda ka päeva, et kuulaja ei peaks seda oletama.",
        ],
        examples=[
            GrammarExample("Kohtume sadamas, täpsemalt vana piletikassa ees."),
            GrammarExample(
                "Ütlesin ennist, et laev väljub kell kuus. Parandan: laev väljub reedel kell viis.",
                note="Esimene kellaaeg enam ei kehti.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Koguneme teisipäeval või kolmapäeval.",
                "Ütlesin ekslikult „teisipäeval“. Koguneme kolmapäeval.",
                "Kui kuupäev on juba kindel, jätaks „või“ mulje, et valida saab kahe päeva vahel.",
            ),
        ],
        related=["et-limit-precision-c2", "et-limited-concession-c2"],
    ),
]
