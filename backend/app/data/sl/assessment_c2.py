"""Slovenian C2 placement questions on perspective, precision and implied meaning."""

from app.data._types import AssessmentQuestion

C2_QUESTIONS: list[AssessmentQuestion] = [
    AssessmentQuestion(
        "sl-g-c2-001",
        "grammar",
        "C2",
        "»Bi med vožnjo še zapisoval, kje manjka kakšen kažipot?« – »Kot da bi imel "
        "prostega še enega šoferja v žepu!« Katera dopolnitev najbolje razveže odgovor?",
        [
            "Sprašuješ me, ali bi za popis lahko najel še enega šoferja.",
            "To pričakuješ od mene, kot da bi lahko vožnjo kar prepustil drugemu.",
            "To bi storil, kot sem že zadnjič, ko sem imel še enega šoferja.",
            "Prosiš me, naj popis prepustim šoferju, ki ga imam na voljo.",
        ],
        "To pričakuješ od mene, kot da bi lahko vožnjo kar prepustil drugemu.",
        "sl-kot-da-c2",
    ),
    AssessmentQuestion(
        "sl-g-c2-002",
        "grammar",
        "C2",
        "»Urednica je zavrnila Tinetov popravek, češ da se pomen z njim ne spremeni. "
        "Sam sem ob primerjavi opazil precejšnjo razliko.« Kdo v tem zapisu zagovarja kaj?",
        [
            "Tine trdi, da pomen ostaja isti, urednica in pisec temu oporekata.",
            "Pisec pripisuje spremembo pomena urednici, Tine pa jo zanika.",
            "Urednica in pisec se strinjata, da bi popravek občutno spremenil pomen.",
            "Urednica se sklicuje na isti pomen, pisec pa se z njeno presojo ne strinja.",
        ],
        "Urednica se sklicuje na isti pomen, pisec pa se z njeno presojo ne strinja.",
        "sl-ces-da-c2",
    ),
    AssessmentQuestion(
        "sl-g-c2-003",
        "grammar",
        "C2",
        "»Sestri sta se spogledali. Le kdo bi jima zdaj še verjel, da sta ključ našli "
        "šele včeraj?« Kako bi sestri svojo skupno misel izrekli v premem govoru?",
        [
            "Le kdo bi nama zdaj še verjel, da sva ključ našli šele včeraj?",
            "Le komu bi midve zdaj še verjeli, da je ključ našel šele včeraj?",
            "Le kdo nama bo zdaj verjel, da sva ključ iskali še včeraj?",
            "Le kdo bi jima zdaj še verjel, da sva ključ našli že včeraj?",
        ],
        "Le kdo bi nama zdaj še verjel, da sva ključ našli šele včeraj?",
        "sl-free-indirect-voice-c2",
    ),
    AssessmentQuestion(
        "sl-g-c2-004",
        "grammar",
        "C2",
        "»Niso vsi, ki so si izposodili kolo, prevzeli tudi čelade.« Kaj lahko zapišemo "
        "v poročilo, če druge evidence nimamo?",
        [
            "Vsaj eden je prevzel čelado, čeprav si ni izposodil kolesa.",
            "Kolesarjev brez čelade je bilo več kot kolesarjev s čelado.",
            "Vsaj nekdo si je izposodil kolo, čelade pa ni prevzel.",
            "Med tistimi, ki so prevzeli čelado, ni bilo izposojevalcev koles.",
        ],
        "Vsaj nekdo si je izposodil kolo, čelade pa ni prevzel.",
        "sl-partial-negation-c2",
    ),
    AssessmentQuestion(
        "sl-g-c2-005",
        "grammar",
        "C2",
        "Društvi imata na voljo šest vstopnic za odrasle, razdeljenih na enaka dela, "
        "in en skupni paket za otroke. Kateri zapis to nedvoumno sporoča?",
        [
            "Društvi prejmeta skupaj tri vstopnice za odrasle in vsako po en otroški paket.",
            "Društvi prejmeta vsako po šest vstopnic za odrasle in skupaj en otroški paket.",
            "Društvi prejmeta vsako po tri vstopnice za odrasle in po en otroški paket.",
            "Društvi prejmeta vsako po tri vstopnice za odrasle in skupaj en otroški paket.",
        ],
        "Društvi prejmeta vsako po tri vstopnice za odrasle in skupaj en otroški paket.",
        "sl-distributive-dual-c2",
    ),
    AssessmentQuestion(
        "sl-g-c2-006",
        "grammar",
        "C2",
        "Najprej s polnim vikanjem nagovoriš eno obiskovalko, nato prijateljici, ki ju "
        "tikaš. Kako obakrat vprašaš po vtisih ob prvem obisku?",
        [
            "»Gospa, ste bila prvič presenečena?« – »Sta bili tudi vidve presenečeni?«",
            "»Gospa, ste bili prvič presenečeni?« – »Sta bili tudi vidve presenečeni?«",
            "»Gospa, ste bili prvič presenečeni?« – »Ste bile tudi ve presenečene?«",
            "»Gospa, ste bila prvič presenečena?« – »Sta bila tudi vidva presenečena?«",
        ],
        "»Gospa, ste bili prvič presenečeni?« – »Sta bili tudi vidve presenečeni?«",
        "sl-dual-address-c2",
    ),
    AssessmentQuestion(
        "sl-g-c2-007",
        "grammar",
        "C2",
        "»Naj bosta oceni še tako spodbudni, na njuni podlagi zdravljenja ne bomo "
        "prekinili.« Katera razvezava ohrani vlogo besede naj in mejo sklepa?",
        [
            "Želimo si spodbudni oceni, da bi lahko na njuni podlagi končali zdravljenje.",
            "Če bosta oceni dovolj spodbudni, se bomo odločili za prekinitev zdravljenja.",
            "Tudi izredno ugodni oceni sami po sebi ne bosta razlog za konec zdravljenja.",
            "Ker oceni nista bili spodbudni, smo možnost prekinitve zdravljenja že izključili.",
        ],
        "Tudi izredno ugodni oceni sami po sebi ne bosta razlog za konec zdravljenja.",
        "sl-concessive-naj-c2",
    ),
    AssessmentQuestion(
        "sl-g-c2-008",
        "grammar",
        "C2",
        "Na vprašanje »Zakaj ste že spet umaknili prijavo?« želiš potrditi današnji umik, "
        "zavrniti namig o prejšnjem in navesti razlog. Kaj odgovoriš?",
        [
            "Danes sem jo zaradi poškodbe umaknil prvič. Lani so prireditev odpovedali.",
            "Tudi danes sem jo umaknil zaradi poškodbe. Lani sem vsaj poskusil nastopiti.",
            "Danes je zaradi poškodbe še nisem oddal. Tudi lani sem zamudil rok za prijavo.",
            "Letos je bila razlog za umik poškodba. Lani sem se nastopu odrekel zaradi poti.",
        ],
        "Danes sem jo zaradi poškodbe umaknil prvič. Lani so prireditev odpovedali.",
        "sl-spet-presupposition-c2",
    ),
    AssessmentQuestion(
        "sl-v-c2-001",
        "vocabulary",
        "C2",
        "Voditeljica ob pogledu na prazno dvorano brez nasmeha pripomni: »Dobro je, da smo "
        "za vsak primer odprli še balkon.« Šele po premoru se sodelavci zasmejijo. "
        "Kaj najbolj zaznamuje njeno pripombo?",
        [
            "Odkrito zbadanje zamudnikov, ki še iščejo vhod.",
            "Odrezava zavrnitev prošnje po dodatnih sedežih.",
            "Prikrit očitek obiskovalcem, ki sedijo na balkonu.",
            "Suh humor ob razkoraku med pripravami in obiskom.",
        ],
        "Suh humor ob razkoraku med pripravami in obiskom.",
    ),
    AssessmentQuestion(
        "sl-v-c2-002",
        "vocabulary",
        "C2",
        "Prvi del zgodbe spremljamo skozi oči hčere, ki ne ve, kam je izginil oče. "
        "V drugem delu ostanemo v istem jutru, a zdaj z očetom čakamo na izvid. "
        "Kateri izraz najnatančneje opiše prehod?",
        [
            "Menjava gledišča znotraj istega časovnega okvira.",
            "Preskok v čas pred dogodki iz hčerine pripovedi.",
            "Prehod iz pričevanja v pripoved iz druge roke.",
            "Vključitev očetovih besed v hčerin notranji samogovor.",
        ],
        "Menjava gledišča znotraj istega časovnega okvira.",
    ),
    AssessmentQuestion(
        "sl-v-c2-003",
        "vocabulary",
        "C2",
        "»Rekla sem, da bomo prošnjo obravnavali. Kje ste slišali, da jo bomo odobrili?« "
        "Katera prošnja bi najnatančneje izrazila ugovor govorke?",
        [
            "Ne iztrgajte moje obljube o odobritvi iz sobesedila.",
            "Ne pripisujte si zaslug za obravnavo moje prošnje.",
            "Ne polagajte mi v usta obljube, ki je nisem dala.",
            "Ne zamolčite, da sem odobritev vezala na dodaten pogoj.",
        ],
        "Ne polagajte mi v usta obljube, ki je nisem dala.",
    ),
    AssessmentQuestion(
        "sl-v-c2-004",
        "vocabulary",
        "C2",
        "Načrt predvideva deske dolžine enega metra. Delavnica sprejme tudi deske, ki so "
        "do dva milimetra krajše ali daljše. Kaj v teh navodilih pomenita dva milimetra?",
        [
            "Razliko med najkrajšo in najdaljšo sprejemljivo desko.",
            "Največje dopustno odstopanje od predvidene dolžine.",
            "Najmanjši pribitek k dolžini pred končno obdelavo.",
            "Povprečno razliko med naročeno in dobavljeno dolžino.",
        ],
        "Največje dopustno odstopanje od predvidene dolžine.",
    ),
    AssessmentQuestion(
        "sl-v-c2-005",
        "vocabulary",
        "C2",
        "»Ravno on nam bo pridigal o službenih poteh? Še za lanski dopust je predložil "
        "potni nalog!« S katerim frazemom bi povzeli očitek na račun kritika?",
        [
            "Pri obračunu je tudi sam potegnil kratko.",
            "Tudi sam ima precej masla na glavi.",
            "Nad urejanjem računov je vrgel puško v koruzo.",
            "S svojim nastopom nam je stopil na žulj.",
        ],
        "Tudi sam ima precej masla na glavi.",
    ),
    AssessmentQuestion(
        "sl-v-c2-006",
        "vocabulary",
        "C2",
        "Po tretji sezoni je gledališče prvič poravnalo stare dolgove, redno izplačuje "
        "honorarje in ima nekaj prihrankov. Kako bi to pogovorno povzela igralka?",
        [
            "Po treh letih smo igranje za denar obesili na klin.",
            "Pri vračanju dolgov so nam končno pogledali skozi prste.",
            "Že od samega začetka je bilo odplačevanje dolgov mačji kašelj.",
            "Po treh letih smo le prišli na zeleno vejo.",
        ],
        "Po treh letih smo le prišli na zeleno vejo.",
    ),
    AssessmentQuestion(
        "sl-v-c2-007",
        "vocabulary",
        "C2",
        "»Za stroške imamo zgornjo mejo in datum odprtja ostaja. Koga povabita in kako "
        "zastavita večer, je vajina stvar.« Kaj je vodstvo storilo glede programa?",
        [
            "V dogovorjenih okvirih nama je pustilo proste roke.",
            "Izrecno naju je izvzelo iz omejitev glede stroškov.",
            "Prepustilo nama je, da določiva rok za izvedbo.",
            "Dalo nama je vedeti, da bo goste izbralo samo.",
        ],
        "V dogovorjenih okvirih nama je pustilo proste roke.",
    ),
    AssessmentQuestion(
        "sl-v-c2-008",
        "vocabulary",
        "C2",
        "Sindikati želijo dodatne nočne vožnje, prevoznik bi zadnjo ukinil, občina pa "
        "zagovarja sedanji vozni red. Vsi trije bi obdržali popust za dijake. Kaj je "
        "v tej razpravi najmanjši skupni imenovalec?",
        [
            "Predlog občine kot vmesna rešitev med obema skrajnostma.",
            "Presoja prevoznika, da je zadnja vožnja odveč.",
            "Ohranitev ugodnejših vozovnic za dijake.",
            "Zahteva po pogostejših vožnjah v nočnem času.",
        ],
        "Ohranitev ugodnejših vozovnic za dijake.",
    ),
    AssessmentQuestion(
        "sl-r-c2-001",
        "reading",
        "C2",
        "»Ko sem rekel, da je bila otvoritev nepozabna, me je župan prosil za dovoljenje, "
        "da me citira v glasilu. Odvrnil sem, da z veseljem, če objavi še naslednjo poved: "
        "Tako dolgo v temi nisem stal še v nobeni galeriji.« Zakaj pisec postavlja pogoj?",
        [
            "Želi, da bi zasluge za nenavadno osvetlitev pripisali prav njemu.",
            "Župana opozarja, da je že obiskal galerije s podobno postavitvijo.",
            "Samostojni navedek bi njegovo kritiko lahko spremenil v priporočilo.",
            "Boji se, da bi bralci prvo poved razumeli kot kritiko razstavljenih slik.",
        ],
        "Samostojni navedek bi njegovo kritiko lahko spremenil v priporočilo.",
    ),
    AssessmentQuestion(
        "sl-r-c2-002",
        "reading",
        "C2",
        "»Vas je, kot rad pove gostilničar, s cesto dobila okno v svet. Moja mama je "
        "morala od takrat okna ob cesti zapirati še poleti. Prah se je zajedal celo "
        "v sveže oprano perilo.« Kaj doseže pripovedovalka s ponovitvijo besede okno?",
        [
            "Materino izkušnjo predstavi kot potrditev večjega zaslužka gostilne.",
            "Ob obljubi večje odprtosti pokaže vsakdanjo ceno nove povezave.",
            "Gostilničarju pripiše odgovornost za prah na sosednjih dvoriščih.",
            "Razkrije, da je mati s prenovo hiše prehitela gradnjo nove ceste.",
        ],
        "Ob obljubi večje odprtosti pokaže vsakdanjo ceno nove povezave.",
    ),
    AssessmentQuestion(
        "sl-r-c2-003",
        "reading",
        "C2",
        "»Na podstrešju smo našli dve violini. Po družinskem izročilu je na eno igral "
        "praded. V njegovem dnevniku res piše, da je vsak večer vadil, nikjer pa ne "
        "omenja, na čigavem glasbilu. Na obeh violinah sta novejša podpisa.« Kateri "
        "napis najskrbneje loči pričevanje od pisnega vira?",
        [
            "Pradedovi violini; prvi lastnik je v dnevniku opisal vsakodnevne vaje na obeh.",
            "Violini poznejših lastnikov; podpisa izključujeta povezavo s pradedovimi vajami.",
            "Iz dnevnika vemo, da je praded igral na eno od violin; katera je bila, ni jasno.",
            "Dnevnik priča o vajah, povezavo z eno od najdenih violin pa omenja družina.",
        ],
        "Dnevnik priča o vajah, povezavo z eno od najdenih violin pa omenja družina.",
    ),
    AssessmentQuestion(
        "sl-r-c2-004",
        "reading",
        "C2",
        "»Bralne vaje so odprte za vse prijavljene. Šele po drugi vaji sme vodja "
        "povabiti koga k snemanju. Povabilo velja za navedeni prizor, razen če je v njem "
        "izrecno določeno drugače.« Po tretji vaji dobi Nejc vabilo k snemanju uvoda "
        "brez dodatnih pojasnil. Kaj velja zanj?",
        [
            "Sodeluje lahko pri snemanju uvoda, za druge prizore pa nima potrditve.",
            "Od tretje vaje naprej se lahko udeleži snemanja še preostalih prizorov.",
            "Vabilo mora veljati za celotno snemanje, ker ne vsebuje izrecne omejitve.",
            "Pred snemanjem uvoda mora opraviti še dve vaji od prejema povabila.",
        ],
        "Sodeluje lahko pri snemanju uvoda, za druge prizore pa nima potrditve.",
    ),
    AssessmentQuestion(
        "sl-r-c2-005",
        "reading",
        "C2",
        "»Ded je rad ponavljal, da ni v življenju nikoli zaprl vrat pred človekom. "
        "Babičina različica je bila krajša: Vrata so se zatikala. Potem pa je odrezala "
        "še dva kosa kruha za prišleka.« Kako babičin dodatek učinkuje v tem prizoru?",
        [
            "Zavrne dedov opis gostoljubja in prišleku nakaže, naj čim prej odide.",
            "Pojasni izvor okvare in odgovornost za popravilo prepusti dedu.",
            "Pošali se na račun dedove samohvale, sama pa prišleka pogosti.",
            "Opraviči dedovo zadržanost do gostov in prevzame njegovo delo.",
        ],
        "Pošali se na račun dedove samohvale, sama pa prišleka pogosti.",
    ),
    AssessmentQuestion(
        "sl-r-c2-006",
        "reading",
        "C2",
        "»Bi po branju ostala še na pogovoru z občinstvom?« – »Saj bi, pa zadnji avtobus "
        "gre ob osmih in …« Gostitelj pozna krajši izhod do postaje, ne ve pa, kdaj se "
        "bo pogovor končal. S katerim odzivom ponudi možnost brez pritiska in brez "
        "neutemeljenega zagotovila?",
        [
            "Lahko te pospremim po bližnjici, če želiš. Tudi če greš takoj, bom razumel.",
            "Kar ostani, po bližnjici bova na postaji še pred odhodom avtobusa.",
            "Potem te napovem le za prvi del pogovora, do osmih je še dovolj časa.",
            "Torej odpoveduješ pogovor. Naj občinstvu pojasnim, da se ti mudi na avtobus?",
        ],
        "Lahko te pospremim po bližnjici, če želiš. Tudi če greš takoj, bom razumel.",
    ),
    AssessmentQuestion(
        "sl-r-c2-007",
        "reading",
        "C2",
        "»Če že oddajate staro šolo, naj bo vsaj dvorana še naprej na voljo zboru,« "
        "je dejala pevka. V zapisniku je nato prebrala: »Zbor soglaša z oddajo šole pod "
        "pogojem, da obdrži dvorano.« Kaj je zapisnik dodal njeni izjavi?",
        [
            "Zahtevo po nadaljnji uporabi dvorane je razširil na druge šolske prostore.",
            "Iz zahteve ene pevke je izpeljal pogojno soglasje celotnega zbora.",
            "Ohranitev dvorane je predstavil kot zagotovilo bodočega najemnika.",
            "Pomislek o prihodnji oddaji je spremenil v očitek o že podpisani pogodbi.",
        ],
        "Iz zahteve ene pevke je izpeljal pogojno soglasje celotnega zbora.",
    ),
    AssessmentQuestion(
        "sl-r-c2-008",
        "reading",
        "C2",
        "»Z jutrišnjim dnem bo ukinjena jutranja povezava z otokom. Popravljam: odpade "
        "jutrišnja vožnja ob šestih. O spremembi voznega reda bodo še odločali. Povratna "
        "vožnja ob sedmih ostaja, le odhod so prestavili na sosednji pomol.« Katero "
        "obvestilo lahko po oddaji objavi urednica?",
        [
            "Od jutri bo jutranji prevoz na otok ukinjen, povratni pa bo vozil z drugega pomola.",
            "Jutri obe vožnji ostaneta ob rednih urah, vendar z odhodom s sosednjega pomola.",
            "O jutrišnji vožnji ob šestih še odločajo, ob sedmih pa odpade povratna vožnja.",
            "Jutri ob šestih prevoza na otok ne bo, ob sedmih bo povratek z drugega pomola.",
        ],
        "Jutri ob šestih prevoza na otok ne bo, ob sedmih bo povratek z drugega pomola.",
    ),
]
