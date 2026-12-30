"""Slovenian C2 grammar, stylistics and pragmatics."""

from app.data._types import GrammarExample, GrammarMistake, GrammarTopic

C2_GRAMMAR_TOPICS: list[GrammarTopic] = [
    GrammarTopic(
        "sl-ironic-praise-c2",
        "Še dobro, da …: olajšanje ali porog?",
        "C2",
        "Ironija in humor",
        "Iz posledic dejanja razberi, ali je bila odločitev res posrečena.",
        "Z besedami »še dobro, da« navadno izrazimo veselje, da se je nekaj izšlo. Če takoj "
        "zatem opišemo prav tisto nevšečnost, ki naj bi se ji izognili, dobi pohvala ironičen "
        "prizvok. V pogovoru ga lahko izda že poudarek na besedi »dobro«.",
        rules=[
            "Primerjaj pričakovani učinek odločitve z dejanskim razpletom.",
            "V pisni šali dodaj podrobnost, ob kateri bralec začuti neskladje.",
        ],
        examples=[
            GrammarExample(
                "Še dobro, da sva šla peš. Avtobus še vedno stoji v koloni.",
                note="Odločitev se je obnesla.",
            ),
            GrammarExample(
                "Še dobro, da sva šla peš, da bova na poročni sliki oba do kolen blatna!",
                note="Govorec se ponorčuje iz skupne odločitve.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Še dobro da smo pohiteli! Zdaj lahko dve uri čakamo na mrazu.",
                "Še dobro, da smo pohiteli! Zdaj lahko dve uri čakamo na mrazu.",
                "Tudi kadar uvod izrečemo v enem zamahu, odvisnik z da ločimo z vejico.",
            ),
        ],
        related=["sl-kot-da-c2", "sl-pa-smo-tam-c2"],
    ),
    GrammarTopic(
        "sl-kot-da-c2",
        "Kot da bi imel štiri roke!",
        "C2",
        "Ironija in humor",
        "Z navidezno primerjavo izpodbij pričakovanje ali se pošali na svoj račun.",
        "Primerjalni odvisnik s »kot da« lahko v pogovoru stoji sam. Iz prejšnje replike "
        "razberemo, čigavo ravnanje govorec komentira. Pogojnik približa namišljeni prizor, "
        "povedni naklon pa pogosto predstavi vtis, ki ga govorec zavrača.",
        rules=[
            "Pri samostojnem vzkliku si v mislih dopolni izpuščeni del: »Govoriš tako, …«",
            "Kadar kot da uvaja odvisnik, postavi vejico pred celotno zvezo.",
        ],
        examples=[
            GrammarExample(
                "»Medtem pa še fotografiraj!« – »Kot da bi imel štiri roke!«",
                note="S šalo zavrne dodatno nalogo.",
            ),
            GrammarExample(
                "Vsem sem delila nasvete o vzgoji, kot da sama doma nimam težav.",
                note="Govorka dobro ve, da se tudi sama ubada s podobnimi težavami.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Kupil sem tri šotore, kot, da bi odpiral kamp.",
                "Kupil sem tri šotore, kot da bi odpiral kamp.",
                "Besedi kot in da tu skupaj uvajata primerjavo.",
            ),
        ],
        related=["sl-ironic-praise-c2", "sl-spet-presupposition-c2"],
    ),
    GrammarTopic(
        "sl-pa-smo-tam-c2",
        "Pa smo tam! Pomen členka in kazalnega prislova",
        "C2",
        "Ironija in humor",
        "Presodi, ali je kdo dosegel cilj ali se znašel v pričakovanih težavah.",
        "V vzkliku »pa smo tam« členek pa označi prelomni trenutek. Tam lahko kaže na kraj, "
        "ki ga oba poznava, ali pa prikliče izid, pred katerim je kdo svaril. V drugem "
        "primeru je lahko v glasu slišati očitek ali vdanost v usodo.",
        rules=[
            "Preveri, ali se tam nanaša na pot ali na prejšnje opozorilo.",
            "Z oblikami sem, sva in smo nakaži, koga je doletel zaplet.",
        ],
        examples=[
            GrammarExample("Še čez ta most, pa sva tam. Že vidim kočo."),
            GrammarExample(
                "Pa smo tam! Rekla sem vam, da brez rezervacije ne bomo dobili mize.",
                note="Skupina je naletela prav na napovedano oviro.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Pa sva tam! Zdaj bomo midva spet brez prevoza.",
                "Pa sva tam! Zdaj bova midva spet brez prevoza.",
                "Če se obe povedi nanašata na isto dvojico, ohrani dvojino tudi v prihodnjiku.",
            ),
        ],
        related=["sl-ironic-praise-c2", "sl-idiom-wordplay-c2"],
    ),
    GrammarTopic(
        "sl-ces-da-c2",
        "Češ da: komu pripada utemeljitev?",
        "C2",
        "Glasovi v besedilu",
        "Pri obnovi loči razlog, ki ga kdo navaja, od presoje o njegovi verodostojnosti.",
        "S členkom češ uvedemo tuje pojasnilo ali misel, ki jo komu pripisujemo. V zvezi "
        "»češ da« je pogosto čutiti pridržek. Ali poročevalec razlagi tudi nasprotuje, "
        "pokaže šele nadaljevanje. Za členkom lahko sledi tudi vprašanje brez da.",
        rules=[
            "Vejico zapiši pred zvezo češ da, kadar ta uvaja tujo razlago.",
            "V obnovi poimenuj vir pojasnila, če bi ga lahko pripisali več osebam.",
        ],
        examples=[
            GrammarExample(
                "Vratar naju je zavrnil, češ da sta najini imeni že prečrtani.",
                note="Vratarjevo razlago poznamo, seznama pa nismo videli.",
            ),
            GrammarExample(
                "Sosed se je čudil, češ zakaj bi za tri jabolka plezal na drevo.",
                note="Vprašanje povzema sosedov pomislek.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Vajo so odpovedali, češ, da je dvorana zasedena.",
                "Vajo so odpovedali, češ da je dvorana zasedena.",
                "V tej rabi zveze češ da ne razdružujemo z vejico.",
            ),
        ],
        related=["sl-voice-aside-c2", "sl-free-indirect-voice-c2"],
    ),
    GrammarTopic(
        "sl-voice-aside-c2",
        "Kot se je izrazila sama: vrinjeni stavek",
        "C2",
        "Glasovi v besedilu",
        "Sredi lastne povedi označi prehod k besedam drugega govorca.",
        "Vrinjeni stavek lahko pove, od koga smo si izposodili nenavadno oznako. Če "
        "ga postavimo tik ob izraz, je laže razbrati, kateri del povedi komu pripada. "
        "Pri glasnem branju mejo nakažemo s premorom ali spremembo višine glasu.",
        rules=[
            "Vrinjeni stavek sredi povedi omeji z vejicama ali pomišljajema.",
            "Z narekovaji označi natančno prevzete besede, lastno obnovo pa pusti zunaj.",
        ],
        examples=[
            GrammarExample(
                "Prva vaja je bila, kot se je izrazila dirigentka, »urejen kaos«.",
                note="Duhovita oznaka je dirigentkina.",
            ),
            GrammarExample(
                "Njegov izum – tako mu pravi sam – je v resnici predelan mlinček.",
                note="Pripovedovalec prevzame poimenovanje in ga nato postavi pod vprašaj.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "To je bil, kot pravi stric »družinski podvig«.",
                "To je bil, kot pravi stric, »družinski podvig«.",
                "Z drugo vejico se vrnemo v stavek, ki smo ga prekinili.",
            ),
        ],
        related=["sl-ces-da-c2", "sl-live-correction-c2"],
    ),
    GrammarTopic(
        "sl-free-indirect-voice-c2",
        "Polpremi govor: med pripovedovalcem in osebo",
        "C2",
        "Glasovi v besedilu",
        "Prepoznaj misel književne osebe v tretjeosebnem pripovedovanju.",
        "V polpremem govoru ostane oseba lahko poimenovana v tretji osebi, vprašanja, "
        "vzkliki in besede, kot sta zdaj in jutri, pa nas prestavijo v njen trenutek. "
        "Ob prehodu ni nujno spremnega stavka, kakršen je »si je mislila«.",
        rules=[
            "Poišči osebo, ki prizor doživlja, in ugotovi, kaj lahko v tistem hipu ve.",
            "Pri prehodu v premi govor prilagodi zaimke, ohrani pa stopnjo negotovosti.",
        ],
        examples=[
            GrammarExample(
                "Maja je stisnila vozovnico. Mar naj se zdaj kar sama odpelje v Trst?",
                note="Maja bi se vprašala: »Mar naj se zdaj kar sama odpeljem v Trst?«",
            ),
            GrammarExample(
                "Brata sta obstala pred vrati. Kaj pa, če ju oče sploh ne bo prepoznal?",
                note="V njunem vprašanju bi namesto »ju« slišali »naju«.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Neža je oklevala. Morda ji bodo verjeli. → »Verjeli mi bodo.«",
                "Neža je oklevala. Morda ji bodo verjeli. → »Morda mi bodo verjeli.«",
                "Če izpustimo morda, Nežino upanje spremenimo v napoved brez pridržka.",
            ),
        ],
        related=["sl-voice-aside-c2", "sl-historic-present-c2"],
    ),
    GrammarTopic(
        "sl-le-sele-c2",
        "Le ob petkih ali šele v petek?",
        "C2",
        "Pomenska natančnost",
        "Razlikuj med izključevanjem drugih možnosti in premikom časovne meje.",
        "Le omeji izbor na poudarjeni del povedi. Šele ob časovni oznaki poudari, da "
        "se pred navedeno mejo nekaj ne zgodi, pogosto v nasprotju s pričakovanji. "
        "Besedni red pomaga razjasniti, na kaj se omejitev nanaša.",
        rules=[
            "Le postavi neposredno pred podatek, ki ga želiš izpostaviti kot edino možnost.",
            "Če želiš izključiti zgodnejši termin, uporabi šele ali zvezo ne prej kot.",
        ],
        examples=[
            GrammarExample("Le člani si lahko opremo izposodijo tudi čez noč."),
            GrammarExample(
                "Člani si lahko opremo izposodijo šele po uvodnem tečaju.",
                note="O tem, koliko časa smejo opremo obdržati, ne izvemo ničesar.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Prodaja se začne šele v sredo, torej bo v četrtek že konec prodaje.",
                "Prodaja se začne šele v sredo, torej v torek še ne bo mogoče kupovati.",
                "Šele tu določa začetek prodaje, njen konec ostaja odprt.",
            ),
        ],
        related=["sl-partial-negation-c2", "sl-distributive-dual-c2"],
    ),
    GrammarTopic(
        "sl-partial-negation-c2",
        "Niso vsi, ni vsak, nihče ni",
        "C2",
        "Pomenska natančnost",
        "Zanikaj splošno trditev, ne da bi jo obrnil v nasprotno skrajnost.",
        "S povedjo »Niso vsi odgovorili« povemo, da vsaj en odgovor manjka. Če vemo, "
        "da odgovora ni poslal niti en povabljeni, lahko to izrecno povemo z »nihče ni«. "
        "Pri nihče stoji v knjižni slovenščini tudi glagol v zanikani obliki.",
        rules=[
            "Pri zanikanju posplošitve poudari vsi ali vsak in po potrebi dodaj izjemo.",
            "Če poznaš samo eno izjemo, iz tega še ne sklepaj, kaj je storila večina.",
        ],
        examples=[
            GrammarExample("Ni vsak, ki je podpisal pobudo, tudi član društva."),
            GrammarExample(
                "Nihče od podpisnikov ni zahteval povračila stroškov.",
                note="Med podpisniki ni niti ene izjeme.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Niso vsi glasovali za, torej so bili vsi proti.",
                "Niso vsi glasovali za, torej vsaj eden ni glasoval za.",
                "Nekdo se je glasovanja morda vzdržal. O drugih glasovih še ne vemo dovolj.",
            ),
        ],
        related=["sl-le-sele-c2", "sl-live-correction-c2"],
    ),
    GrammarTopic(
        "sl-distributive-dual-c2",
        "Vsak po dve, oba skupaj dve",
        "C2",
        "Pomenska natančnost",
        "V dvojini jasno izrazi razliko med skupno količino in deležem posameznika.",
        "Ob dvojinskem osebku lahko s po razdelimo enako količino med oba udeleženca. "
        "Besedi vsak in vsaka to porazdelitev še poudarita. Z zvezo oba skupaj ali obe "
        "skupaj usmerimo pozornost na seštevek.",
        rules=[
            "Če je osebek dvojinski, ohrani dvojino glagola tudi ob dodatku vsak ali vsaka.",
            "Pri številu dve preveri, ali šteješ osebi, predmete za vsako osebo ali vse predmete.",
        ],
        examples=[
            GrammarExample(
                "Tekmovalki sta dobili vsaka po dve vstopnici.",
                note="Razdelili so štiri vstopnice.",
            ),
            GrammarExample(
                "Tekmovalki sta skupaj dobili dve vstopnici.",
                note="Ne vemo, kako sta si ju razdelili.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Oba mentorja sta prejela vsak po tri izvode, skupaj torej tri.",
                "Oba mentorja sta prejela vsak po tri izvode, skupaj torej šest.",
                "Vsak po tri pomeni tri za prvega in tri za drugega.",
            ),
        ],
        related=["sl-le-sele-c2", "sl-dual-address-c2"],
    ),
    GrammarTopic(
        "sl-idiom-roles-c2",
        "Komu gledamo skozi prste in pred čim si zatiskamo oči?",
        "C2",
        "Frazemi in besedne igre",
        "Iz zaimkov razberi, kdo komu popušča in kdo česa noče videti.",
        "Kdor komu gleda skozi prste, je do njega prizanesljiv. Osebo, ki ji kaj "
        "spregledamo, izrazimo z dajalnikom. V zvezi »zatiskati si oči pred čim« se si "
        "nanaša na osebek, s pred in orodnikom pa poimenujemo neprijetno dejstvo.",
        rules=[
            "Ob dveh osebah uporabi jima, če prav njima spregledamo prekršek.",
            "Pri zatiskanju oči loči lastno sprenevedanje od prizanesljivosti do drugega.",
        ],
        examples=[
            GrammarExample("Vajencema sem prvi teden gledal skozi prste, zdaj pa zahtevam red."),
            GrammarExample("Pred napakami v svoji delavnici si je mojster zatiskal oči."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Sodnica ju je pri prvem prestopku gledala skozi prste.",
                "Sodnica jima je pri prvem prestopku gledala skozi prste.",
                "V tem frazemu vprašamo, komu je sodnica pogledala skozi prste.",
            ),
        ],
        related=["sl-idiom-negation-c2", "sl-distributive-dual-c2"],
    ),
    GrammarTopic(
        "sl-idiom-negation-c2",
        "Ni od muh in ni mačji kašelj",
        "C2",
        "Frazemi in besedne igre",
        "V ustaljenem zanikanju prepoznaj priznanje sposobnosti ali zahtevnosti.",
        "Za človeka, ki nas preseneti s spretnostjo, lahko rečemo, da ni od muh. Če "
        "nekaj ni mačji kašelj, terja precej truda ali previdnosti. Natančnejši odtenek "
        "zveze »ni od muh« je odvisen od tega, ali govorimo o osebi, ceni ali dosežku.",
        rules=[
            "Pri pohvali ohrani nikalnico: »Tudi mlajša sestra ni od muh.«",
            "Za lahko nalogo lahko uporabiš trdilno obliko »To je zame mačji kašelj.«",
        ],
        examples=[
            GrammarExample("Tale vajenka pa ni od muh! Sama je odkrila napako v napeljavi."),
            GrammarExample("V takem vetru pristati z jadrnico res ni mačji kašelj."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Želim ga pohvaliti za iznajdljivost: »Ta fant je od muh!«",
                "Želim ga pohvaliti za iznajdljivost: »Ta fant ni od muh!«",
                "Z izpustom zanikanja izgubimo ustaljeno obliko pohvale.",
            ),
        ],
        related=["sl-idiom-roles-c2", "sl-idiom-wordplay-c2"],
    ),
    GrammarTopic(
        "sl-idiom-wordplay-c2",
        "Šli smo po gobe, izlet pa tudi",
        "C2",
        "Frazemi in besedne igre",
        "Z izpustom ponovljenega dela povedi poveži dva pomena iste zveze.",
        "Če gredo gobarji po gobe, jih verjetno nameravajo nabrati. Če gre po gobe "
        "izlet, je propadel. Ko v drugem delu izpustimo glagol in njegovo dopolnilo, "
        "ju poslušalec dopolni sam, ob novem osebku pa mora zamenjati še pomen.",
        rules=[
            "Najprej ustvari okoliščine za dobesedno branje, nato zamenjaj osebek.",
            "Pri razvezavi izpusta glagol prilagodi novemu osebku in času pripovedi.",
        ],
        examples=[
            GrammarExample(
                "Šli smo po gobe, naši načrti za mirno nedeljo pa tudi.",
                note="Načrti so šli po gobe, ker se je v gozdu izgubil pes.",
            ),
            GrammarExample(
                "Najprej je v vodo padel telefon, potem pa še dogovor o prodaji.",
                note="Telefon je moker, od prodaje pa ne bo nič.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "V vodo je padel čolnar, z njim pa je padel v vodo še obe stavi.",
                "V vodo je padel čolnar, z njim pa sta padli v vodo še obe stavi.",
                "Če glagol ponovimo, se mora ujemati z dvojinskim osebkom obe stavi.",
            ),
        ],
        related=["sl-idiom-negation-c2", "sl-ironic-praise-c2"],
    ),
    GrammarTopic(
        "sl-participle-recasting-c2",
        "Izrezljan, odkrit, obnovljen: od napisa do zgodbe",
        "C2",
        "Slog pripovedovanja",
        "Razveži deležniške prilastke, ne da bi predmetom pripisal napačno starost.",
        "Ob predmetu se lahko zvrsti več deležnikov na -n ali -t. Vsak veže nase svoje "
        "časovno ali krajevno določilo. Pri ustni razlagi iz vsake zveze naredi samostojen "
        "stavek in loči nastanek predmeta od njegovega poznejšega odkritja.",
        rules=[
            "Po spolu, številu, sklonu in sobesedilu ugotovi, kaj posamezni deležnik opisuje.",
            "Če izvajalec ni znan, uporabi npr. »našli so ga« in ga ne poimenuj na pamet.",
        ],
        examples=[
            GrammarExample(
                "Leta 1910 izrezljani kip, odkrit med prenovo leta 1980, je spet na ogled.",
                note="Kip je nastal sedemdeset let pred odkritjem.",
            ),
            GrammarExample(
                "Vidite skrinjo ob peči? Našli so jo na podstrešju, poslikali pa šele pri nas.",
                note="V govoru sta dogodka razporejena po vrsti.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Lani odkriti meč je torej star eno leto.",
                "Lani odkriti meč so našli lani, kdaj so ga skovali, pa še ne vemo.",
                "Časovno določilo lani se nanaša samo na odkritje.",
            ),
        ],
        related=["sl-historic-present-c2", "sl-voice-aside-c2"],
    ),
    GrammarTopic(
        "sl-dual-address-c2",
        "Ste opazili? Sta opazili? Menjava naslovnika",
        "C2",
        "Slog pripovedovanja",
        "Ob prehodu od vikanja k nagovoru dvojice uskladi zaimke, glagol in deležnik.",
        "Pri polnem vikanju ene osebe uporabljamo množinske oblike moškega spola. "
        "V pogovoru je pogosto tudi polvikanje, na primer »gospa, ste videla«. Če se "
        "obrnemo k dvema prijateljicama, ki ju tikamo, uporabimo žensko dvojino.",
        rules=[
            "V skrbnem javnem nagovoru ene obiskovalke uporabi vi, vas, vam in ste opazili.",
            "Ob nagovoru dveh prijateljic uporabi vidve, vaju, vama in sta opazili.",
        ],
        examples=[
            GrammarExample("Gospa Kralj, ste v odsevu opazili tudi slikarjev obraz?"),
            GrammarExample("Ana in Ema, sta ga vidve že našli ali naj vama pomagam?"),
        ],
        common_mistakes=[
            GrammarMistake(
                "Gospa, ali ste že obiskala našo zbirko?",
                "Gospa, ali ste že obiskali našo zbirko?",
                "Prva različica je pogovorno polvikanje. Pri uradnem vodenju izberi polno vikanje.",
            ),
        ],
        related=["sl-distributive-dual-c2", "sl-intent-repair-c2"],
    ),
    GrammarTopic(
        "sl-historic-present-c2",
        "Piše se leto 1902: zgodovinski sedanjik",
        "C2",
        "Slog pripovedovanja",
        "Poslušalce prestavi v pretekli prizor in jasno označi vrnitev v sedanjost.",
        "Ko čas dogajanja že poznamo, lahko pretekle dogodke pripovedujemo v sedanjiku. "
        "Tudi dovršne oblike, kot sta odpre in stopi, tedaj nizajo dejanja pred našimi "
        "očmi. Beseda zdaj lahko označuje trenutek v zgodbi ali trenutek vodenja.",
        rules=[
            "Prizor najprej časovno umesti z letnico, okoliščino ali preteklikom.",
            "Ob vrnitvi v čas ogleda dodaj jasno oporo, denimo »danes na tem mestu«.",
        ],
        examples=[
            GrammarExample("Bilo je tik pred odprtjem. V dvorano stopi župan in luči ugasnejo."),
            GrammarExample(
                "Leta 1930 tu zraste prva pekarna. Danes na tem mestu stoji knjižnica.",
                note="Oba glagola sta v sedanjiku, časovni izhodišči pa sta različni.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Leta 1912 tu odprejo čitalnico. Še isto leto, torej letos, jo zaprejo.",
                "Leta 1912 tu odprejo čitalnico. Še istega leta jo zaprejo.",
                "Ob zgodovinskem sedanjiku se isto leto nanaša na leto 1912.",
            ),
        ],
        related=["sl-participle-recasting-c2", "sl-free-indirect-voice-c2"],
    ),
    GrammarTopic(
        "sl-spet-presupposition-c2",
        "Zakaj že spet? Skrita predpostavka",
        "C2",
        "Pogovorni nameni",
        "Loči vprašanje o razlogu od namiga, da se nekaj ponavlja.",
        "Kdor vpraša »Zakaj si spet zamudil?«, prejšnjo zamudo že jemlje za dano. "
        "Zveza že spet lahko izraža tudi naveličanost. Odgovor, ki pojasni le današnjo "
        "zamudo, utegne zveneti kot tiho priznanje prejšnje.",
        rules=[
            "Če je sporna ponovitev, najprej popravi časovni okvir, nato odgovori na zakaj.",
            "Če se ne strinjaš niti z opisom današnjega dogodka, to povej posebej.",
        ],
        examples=[
            GrammarExample(
                "Danes res zamujam, ker je obstal vlak. Prejšnjič sem bil tu že ob osmih."
            ),
            GrammarExample(
                "Kako to misliš, spet? Saj sva se danes prvič dogovorila za srečanje.",
                note="Govorec izpodbija možnost prejšnje zamude na takem srečanju.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "»Zakaj si spet odpovedal?« – »Tokrat zaradi bolezni.«",
                "»Zakaj si spet odpovedal?« – »Prvič sem odpovedal, in sicer zaradi bolezni.«",
                "Če želiš zavrniti namig o ponavljanju, ga z besedo tokrat nehote še okrepiš.",
            ),
        ],
        related=["sl-intent-repair-c2", "sl-saj-bi-c2"],
    ),
    GrammarTopic(
        "sl-saj-bi-c2",
        "Saj bi, pa …: zadržek v nedokončani repliki",
        "C2",
        "Pogovorni nameni",
        "V pogojniku brez izrečenega glagola razberi pripravljenost in njene meje.",
        "Na povabilo se lahko odzovemo s »saj bi«, ker je iz njega že jasno, kaj bi "
        "storili. Za pa ali ampak pričakujemo oviro. Ko odgovor obvisi v zraku, lahko "
        "sogovorniku ponudimo drugo možnost, ne da bi od njega zahtevali pojasnilo.",
        rules=[
            "Iz vprašanja obnovi izpuščeni glagol in preveri, kdo bi dejanje opravil.",
            "Nedokončane replike ne štej za dokončno potrditev udeležbe.",
        ],
        examples=[
            GrammarExample("»Bi ostala na večerji?« – »Saj bi, pa morava na zadnji vlak.«"),
            GrammarExample(
                "»Bi prevzela še sobotno izmeno?« – »Saj bi, ampak …« – »Lahko vprašam še koga.«",
                note="Sodelavka ji prihrani pojasnjevanje osebnih okoliščin.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Rekla sta »Saj bi, pa …«, zato sem ju vpisal med potrjene goste.",
                "Rekla sta »Saj bi, pa …«, zato sem ju vprašal, ali naj mesti še hranim.",
                "Izražena želja ob nakazanem zadržku še ni zavezujoč odgovor.",
            ),
        ],
        related=["sl-intent-repair-c2", "sl-minimum-demand-c2"],
    ),
    GrammarTopic(
        "sl-intent-repair-c2",
        "Da ne bo pomote: pojasnilo lastnega namena",
        "C2",
        "Pogovorni nameni",
        "Če prošnja zazveni kot ukaz, z dodatkom razjasni, koliko izbire ima naslovnik.",
        "Zveza »da ne bo pomote« je skrajšano pojasnilo, zakaj nekaj dodajamo. Na začetku "
        "replike lahko uvede tudi ostro opozorilo. Kadar želimo pritisk zmanjšati, "
        "je zato koristno izrecno povedati, kaj se bo zgodilo ob zavrnitvi.",
        rules=[
            "Če po uvodni zvezi napoveš samostojno pojasnilo, ga lahko uvedeš z dvopičjem.",
            "Poimenuj lastni namen in sogovorniku ponudi možnost, ki jo res lahko izbere.",
        ],
        examples=[
            GrammarExample("Da ne bo pomote: tudi če ne nastopite, ste na večerjo lepo vabljeni."),
            GrammarExample(
                "Da ne bo pomote, pravilo velja tudi za nas.",
                note="Govorec vnaprej prepreči sklep, da zase zahteva izjemo.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Da ne bo pomote: izbira je tvoja, vendar pričakujem, da prideš brez izgovorov.",
                "Da ne bo pomote: izbira je tvoja. Če ne prideš, bom sam prevzel dežurstvo.",
                "Če želiš dovoliti zavrnitev, jo z zahtevo po brezpogojnem prihodu izničiš.",
            ),
        ],
        related=["sl-spet-presupposition-c2", "sl-live-correction-c2"],
    ),
    GrammarTopic(
        "sl-concessive-naj-c2",
        "Naj bo še tako …: dopustni odvisnik",
        "C2",
        "Javna razprava",
        "Poudari, da niti zelo tehten razlog ne spremeni tvojega sklepa.",
        "V zvezi »naj bo še tako prepričljiv« naj uvaja dopuščanje skrajne možnosti. "
        "Sledi trditev, ki obvelja celo v tem primeru. V samostojni povedi »Naj bo "
        "prepričljiv!« pa lahko isti členek izraža željo ali zahtevo.",
        rules=[
            "Zvezo še tako postavi pred lastnost, katere največjo mero si pripravljen dopustiti.",
            "Ob spremembi osebka prilagodi glagol in pridevnik tudi v odvisniku.",
        ],
        examples=[
            GrammarExample("Naj bo rešitev še tako domiselna, zanjo nimamo prostora."),
            GrammarExample("Naj bosta priči še tako prepričljivi, posnetka ne moremo prezreti."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Naj bosta ponudbi še tako ugodne, denarja zanju ni.",
                "Naj bosta ponudbi še tako ugodni, denarja zanju ni.",
                "Ob samostalniku ponudbi je tudi povedkovo določilo v ženski dvojini.",
            ),
        ],
        related=["sl-minimum-demand-c2", "sl-saj-bi-c2"],
    ),
    GrammarTopic(
        "sl-minimum-demand-c2",
        "Če že …, pa vsaj …: spodnja meja zahteve",
        "C2",
        "Javna razprava",
        "Povej, pri čem vztrajaš, tudi če se drugi odločitvi ne moreš izogniti.",
        "S »če že« lahko začasno sprejmemo izhodišče, do katerega imamo zadržke. "
        "Nadaljevanje s »pa vsaj« izraža najmanj, kar ob tem pričakujemo. Iz take "
        "zahteve še ne sledi, da je izhodiščna odločitev govorcu všeč.",
        rules=[
            "Loči ravnanje, s katerim se zadržano sprijazniš, od ukrepa, ki ga zahtevaš.",
            "Vsaj postavi pred del povedi, ki predstavlja spodnjo mejo.",
        ],
        examples=[
            GrammarExample("Če že zapirate čitalnico, pa vsaj podaljšajte rok izposoje."),
            GrammarExample(
                "Če že ne moreta priti oba, naj se pa vsaj eden oglasi po telefonu.",
                note="Klic enega od njiju bi bil še sprejemljiv.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Če že selite postajo, naj bo oddaljena vsaj sto metrov od šole.",
                "Če že selite postajo, naj bo oddaljena največ sto metrov od šole.",
                "Če je cilj kratka pot do šole, postavi zgornjo mejo. Vsaj bi dovolil daljšo pot.",
            ),
        ],
        related=["sl-concessive-naj-c2", "sl-le-sele-c2"],
    ),
    GrammarTopic(
        "sl-live-correction-c2",
        "Oziroma, bolje rečeno: popravek med govorom",
        "C2",
        "Javna razprava",
        "Poslušalcu pomagaj razločiti popravek od dodatne možnosti.",
        "Oziroma lahko povezuje dve možnosti ali uvede natančnejši izraz za isto stvar. "
        "Pri podatku, od katerega je odvisno ravnanje poslušalcev, je varneje izrecno "
        "reči »popravljam« in ponoviti ves popravljeni podatek.",
        rules=[
            "Z bolje rečeno napovej pomensko zožitev ali natančnejše poimenovanje.",
            "Če prvi podatek preklicuješ, ponovi tudi enoto, dan ali kraj, na katerega se nanaša.",
        ],
        examples=[
            GrammarExample(
                "Dvorana je razprodana, bolje rečeno, razprodane so vstopnice za premiero."
            ),
            GrammarExample(
                "Zbor bo ob petih – popravljam, ob šestih popoldne pred glavnim vhodom.",
                note="Obvelja en sam čas zbora.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Avtobus odpelje s perona tri oziroma štiri.",
                "Avtobus odpelje s perona tri – popravljam, s perona štiri.",
                "Če prvi peron odpade, bi poslušalci oziroma lahko razumeli kot izbiro.",
            ),
        ],
        related=["sl-voice-aside-c2", "sl-intent-repair-c2"],
    ),
]
