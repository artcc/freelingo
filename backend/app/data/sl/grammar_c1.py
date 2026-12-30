"""Standard Slovenian C1 grammar in context."""

from app.data._types import GrammarExample, GrammarMistake, GrammarTopic

C1_GRAMMAR_TOPICS: list[GrammarTopic] = [
    GrammarTopic(
        "sl-source-attribution-c1",
        "Navajanje vira: po besedah, kot navaja",
        "C1",
        "Viri informacij",
        "Pokaži, kje se konča navedba vira in začne tvoja presoja.",
        "Z zvezo »po besedah« pripišeš trditev določeni osebi. V odvisniku s »kot« "
        "lahko že z izbiro glagola poveš, ali vir kaj potrjuje, ocenjuje ali domneva. "
        "Ob prehodu k svoji razlagi to posebej označi.",
        structure="po besedah + rodilnik; kot + glagol poročanja + osebek, …",
        rules=[
            "Za začetnim določilom »po besedah kustosinje« praviloma ni vejice.",
            "Vrinjeni stavek s »kot« na obeh straneh loči z vejico.",
        ],
        examples=[
            GrammarExample(
                "Po besedah najditelja je bila skrinja prazna. Sam o tem dvomim.",
                note="Dvomi govorec, ne najditelj.",
            ),
            GrammarExample(
                "Obroč je, kot ocenjuje arheologinja, star vsaj tisoč let.",
                note="Starost je strokovna ocena.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Po besedah obema pričama je pokrov manjkal.",
                "Po besedah obeh prič je pokrov manjkal.",
                "Vprašamo se »po besedah koga?«; obe besedi sta v rodilniku dvojine.",
            ),
        ],
        related=["sl-reported-evidence-c1", "sl-inference-c1"],
    ),
    GrammarTopic(
        "sl-reported-evidence-c1",
        "Nepotrjena vest z »naj bi« in navodilo z »naj«",
        "C1",
        "Viri informacij",
        "Iz sobesedila razberi, ali gre za tujo navedbo, načrt ali navodilo.",
        "V novici zveza »naj bi« pogosto kaže, da pisec povzema še nepreverjeno trditev. "
        "Ob napovedanem datumu lahko izraža tudi načrt. V zvezi »naročili so, naj …« "
        "sporočaš, kaj naj kdo stori.",
        structure="naj bi + deležnik na -l; naročiti, naj + sedanjik",
        rules=[
            "Pri »naj bi« se deležnik ujema z osebkom v spolu in številu.",
            "Čas dogodka po potrebi določi s prislovom ali datumom.",
        ],
        examples=[
            GrammarExample(
                "Pod tlakom naj bi že lani odkrili mozaik, a poročila še ni.",
                note="Čas nakaže »lani«, zadržek glede zanesljivosti pa »naj bi«.",
            ),
            GrammarExample(
                "Vodja nama je naročila, naj najdbo pustiva na mestu.",
                note="Navodilo velja za govorca in še eno osebo.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Plošči naj bi pripadale isti posodi.",
                "Plošči naj bi pripadali isti posodi.",
                "Ob osebku »plošči« potrebujemo žensko dvojinsko obliko deležnika.",
            ),
        ],
        related=["sl-source-attribution-c1", "sl-reported-requests-c1"],
    ),
    GrammarTopic(
        "sl-inference-c1",
        "Sklepanje po sledeh: sodeč po, kaže, da",
        "C1",
        "Stopnja gotovosti",
        "Navedi opažanje, na katero opiraš sklep, in dopusti drugo razlago.",
        "Zveza »sodeč po« usmeri pozornost na znamenje, iz katerega nekaj sklepaš. "
        "Z »vse kaže, da« izraziš precejšnje zaupanje v sklep, z »mogoče je, da« pa "
        "predstaviš eno od možnosti. Nobena od teh zvez sama ne jamči za resničnost sklepa.",
        structure="sodeč po + mestnik; vse kaže, da …; mogoče je, da …",
        rules=[
            "Za »sodeč po« uporabi mestnik tudi pri množinskih oblikah.",
            "Pred »da« postavi vejico in sklep izrazi s celim stavkom.",
        ],
        examples=[
            GrammarExample("Sodeč po obrabljenih robovih je bil kovanec dolgo v obtoku."),
            GrammarExample(
                "Vse kaže, da je bil tu nekoč vhod. Mogoče je tudi, da gre za nišo.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Sodeč po ohranjene napise je tu stala delavnica.",
                "Sodeč po ohranjenih napisih je tu stala delavnica.",
                "Znamenje izrazimo z zvezo »po čem?«.",
            ),
        ],
        related=["sl-source-attribution-c1", "sl-reported-evidence-c1"],
    ),
    GrammarTopic(
        "sl-polite-distance-c1",
        "Vikanje ene osebe in prehod na tikanje",
        "C1",
        "Jezikovna zvrst in nagovor",
        "Prilagodi oblike v prošnji odnosu do naslovnika.",
        "Pri knjižnem vikanju ene osebe uporabimo drugo osebo množine in moško množinsko "
        "obliko deležnika ali povedkovega pridevnika. V pogovorih slišiš tudi polvikanje, "
        "na primer »ste prejela«. V uradnem dopisu se drži polnega vikanja.",
        structure="bi bili pripravljeni + nedoločnik; bi bila pripravljena + nedoločnik",
        rules=[
            "Pri vikanju ohrani množino tudi v odvisniku, ki se nanaša na isto osebo.",
            "Pri predlogu za medsebojno tikanje dveh oseb uporabi dvojino: »Se tikava?«.",
        ],
        examples=[
            GrammarExample("Gospa Kralj, ali bi bili pripravljeni predstaviti zbirko?"),
            GrammarExample("Če si za to, se lahko tikava. Bi mi pokazala še drugo vitrino?"),
        ],
        common_mistakes=[
            GrammarMistake(
                "Spoštovana gospa Kralj, ali ste prejela našo vlogo?",
                "Spoštovana gospa Kralj, ali ste prejeli našo vlogo?",
                "Polvikanje iz pogovora v uradnem dopisu nadomestimo s knjižnim vikanjem.",
            ),
        ],
        related=["sl-formal-prepositions-c1", "sl-tentative-proposals-c1"],
    ),
    GrammarTopic(
        "sl-formal-prepositions-c1",
        "Podlaga in predmet dopisa: na podlagi, v zvezi z",
        "C1",
        "Uradno sporazumevanje",
        "Razlikuj med razlogom za ukrep in zadevo, o kateri pišeš.",
        "»Na podlagi« uvaja listino ali okoliščino, ki omogoča odločitev. Z »v zvezi z« "
        "napoveš temo, ne da bi s tem že utemeljil odločitev. Kadar pišeš v tujem imenu, "
        "lahko s »po pooblastilu« navedeš, kdo ti je to dovolil.",
        structure="na podlagi + rodilnik; v zvezi z/s + orodnik; po pooblastilu + rodilnik",
        rules=[
            "Pri »v zvezi z« izberi z ali s glede na naslednji glas: z vlogo, s prošnjo.",
            "Za »na podlagi« se vprašaj »česa?«, za »v zvezi z« pa »s čim?«.",
        ],
        examples=[
            GrammarExample("Po pooblastilu predsednice vam pišem v zvezi z izposojo nakita."),
            GrammarExample("Na podlagi priloženega potrdila vam priznamo popust."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Oglasila sem se v zvezi vašega dopisa.",
                "Oglasila sem se v zvezi z vašim dopisom.",
                "Drugi predlog je del zveze in zahteva orodnik.",
            ),
        ],
        related=["sl-polite-distance-c1", "sl-nominalisation-roles-c1"],
    ),
    GrammarTopic(
        "sl-nominalisation-roles-c1",
        "Kdo komu kaj izroči? Razvezovanje samostalniških zvez",
        "C1",
        "Uradno sporazumevanje",
        "Strnjeno poimenovanje dejanja pretvori v razumljivo navodilo.",
        "V zvezi »izročitev ključa skrbniku« je v rodilniku predmet izročitve, v dajalniku "
        "pa prejemnik. Kdo ključ izroči, tu ni povedano. Pri pretvorbi v stavek poišči "
        "vršilca v sobesedilu ali vprašaj po njem.",
        structure="izročitev česa komu → kdo izroči kaj komu",
        rules=[
            "Ob pretvorbi v trdilni stavek postavi predmet glagola »izročiti« v tožilnik.",
            "Ohrani prejemnika v dajalniku in preveri, na katero dejanje se nanaša rok.",
        ],
        examples=[
            GrammarExample(
                "Za izročitev slik muzeju je zadolžena Ana. Ana bo slike izročila muzeju.",
            ),
            GrammarExample(
                "Po vrnitvi opreme društvu zahtevajte potrdilo.",
                note="Ko opremo vrnete društvu, zahtevajte potrdilo.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Za predajo kovčkov kurirju skrbi Nika. Kurir bo kovčke predal Niki.",
                "Za predajo kovčkov kurirju skrbi Nika. Nika bo kovčke predala kurirju.",
                "Prva razlaga zamenja vlogi: kurir je prejemnik.",
            ),
        ],
        related=["sl-formal-prepositions-c1", "sl-reported-requests-c1"],
    ),
    GrammarTopic(
        "sl-conditional-offer-c1",
        "Od tipanja do zaveze: lahko bi, pripravljeni smo",
        "C1",
        "Pogajanja",
        "Predlagaj menjavo uslug in določi, koliko se z njo že zavezuješ.",
        "Z »lahko bi« odpreš možnost za razpravo. »Pripravljeni smo« izraža pripravljenost "
        "za dogovor. Če nameravaš ob izpolnitvi pogoja nekaj zares storiti, lahko v "
        "glavnem stavku uporabiš prihodnjik.",
        structure="lahko bi + deležnik na -l; če + pogoj, bomo + deležnik na -l",
        rules=[
            "Če nekaj ponujata dva pogajalca v svojem imenu, uporabita dvojino.",
            "Ob ponudbi povej, kaj bo storila vsaka stran, da bo menjava jasna.",
        ],
        examples=[
            GrammarExample("Lahko bi prevzela dežurstvo, vidva pa bi v zameno uredila prevoz."),
            GrammarExample("Če zagotovite spremstvo, bomo krili stroške prenočitve."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Če bi nam odstopili dvorano, bi bomo pripravili delavnico.",
                "Če bi nam odstopili dvorano, bi pripravili delavnico.",
                "Pri pogojniku ne dodajamo prihodnje oblike pomožnika.",
            ),
        ],
        related=["sl-necessary-condition-c1", "sl-tentative-proposals-c1"],
    ),
    GrammarTopic(
        "sl-necessary-condition-c1",
        "Nujni in zadostni pogoj: le pod pogojem, da; dovolj je, da",
        "C1",
        "Pogajanja",
        "Preveri, ali po izpolnitvi pogoja ostaja še kakšna ovira.",
        "»Le pod pogojem, da« uvede zahtevo, brez katere dogovora ni. Iz nje ne izvemo, ali "
        "je treba izpolniti tudi druge zahteve. Z »dovolj je, da« pa izrecno poveš, "
        "da navedeno zadošča za določen namen.",
        structure="… le pod pogojem, da …; za … je dovolj, da …",
        rules=[
            "Nujni pogoj lahko povzameš tudi z zvezo »brez« in rodilnikom.",
            "Ob »dovolj je« povej, za kateri korak v postopku nekaj zadošča.",
        ],
        examples=[
            GrammarExample("Prevoz bomo naročili le pod pogojem, da bo zbirka zavarovana."),
            GrammarExample("Za začasno rezervacijo termina je dovolj, da nam pišete."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Polog je nujen za potrditev termina. Polog torej zagotavlja potrditev.",
                "Polog je nujen za potrditev termina. Brez pologa potrditve ne bo.",
                "Prvi sklep spremeni nujni pogoj v jamstvo.",
            ),
        ],
        related=["sl-conditional-offer-c1", "sl-exception-clauses-c1"],
    ),
    GrammarTopic(
        "sl-exception-clauses-c1",
        "Izjema od dogovora: razen če, razen ob",
        "C1",
        "Pogajanja",
        "Oblikuj splošno pravilo in omeji izjemo na dogovorjeni primer.",
        "Za »razen če« opišeš izjemo s stavkom. Če okoliščino poimenuješ s samostalnikom, "
        "lahko uporabiš »razen ob«. Vprašaj se, ali izjema zadeva rok, plačilo ali celo "
        "obveznost, in jo postavi k ustreznemu delu dogovora.",
        structure="pravilo, razen če + stavek; razen ob + mestnik",
        rules=[
            "Vejico postavi pred celotno zvezo »razen če«.",
            "Pri preoblikovanju preveri, ali se je zaradi dodanega zanikanja izjema obrnila.",
        ],
        examples=[
            GrammarExample("Vračilo uredimo v petek, razen če se pisno dogovorimo drugače."),
            GrammarExample("Ogledi potekajo vsak dan razen ob državnih praznikih."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Stroške krije gostitelj, razen, če prevoz odpove društvo.",
                "Stroške krije gostitelj, razen če prevoz odpove društvo.",
                "Večbesednega veznika ne razdelimo z vejico.",
            ),
        ],
        related=["sl-necessary-condition-c1", "sl-modal-scope-c1"],
    ),
    GrammarTopic(
        "sl-discourse-particles-c1",
        "Saj in pa v odzivu na sogovornika",
        "C1",
        "Členki v pogovoru",
        "Prepoznaj razliko med pomiritvijo, opominom in začudenjem.",
        "S »saj« lahko sogovornika spomniš na nekaj, kar naj bi že vedel. Ob mirnem tonu "
        "ga s tem potolažiš, ob ostrem pa lahko izzveni kot očitek. Poudarjeni »pa« v "
        "odzivu pogosto nakaže, da je kaj drugače od pričakovanj.",
        structure="saj + poved; to pa + povedek",
        rules=[
            "Pri presoji namena upoštevaj tudi prejšnjo repliko in naglas.",
            "Členka »pa« znotraj zveze »to pa« ne ločuj z vejico.",
        ],
        examples=[
            GrammarExample("»Vse sem pokvarila.« – »Saj se da popraviti, nič ne skrbi.«"),
            GrammarExample("»Obe skupini sta že končali.« – »To pa je bilo hitro!«"),
        ],
        common_mistakes=[
            GrammarMistake(
                "To, pa res prvič slišim!",
                "To pa res prvič slišim!",
                "»Pa« tu stopnjuje začudenje in ne uvaja novega stavka.",
            ),
        ],
        related=["sl-tentative-proposals-c1", "sl-corrective-focus-c1"],
    ),
    GrammarTopic(
        "sl-tentative-proposals-c1",
        "Pobuda brez ukazovanja: kaj ko bi, kaj pa če",
        "C1",
        "Členki v pogovoru",
        "Povabi sogovornika k skupnemu iskanju rešitve.",
        "Vprašanje »Kaj ko bi …?« v pogovoru pogosto uvaja predlog. »Kaj pa če …?« "
        "lahko ponudi drugo možnost ali opozori na tveganje. Iz nadaljevanja razberi, "
        "ali sogovornik pričakuje odločitev ali odgovor na pomislek.",
        structure="kaj ko bi + deležnik na -l; kaj pa če + osebna glagolska oblika",
        rules=[
            "Pri pobudi, ki zadeva dve osebi, uporabi dvojino: »Kaj ko bi se zamenjala?«.",
            "Po »kaj pa če« lahko s prihodnjikom odpreš vprašanje o možnem zapletu.",
        ],
        examples=[
            GrammarExample("Kaj ko bi si midve razdelili klice, ti pa bi preveril naslove?"),
            GrammarExample("Kaj pa če se nam do večera nihče ne oglasi? Imamo rezervni načrt?"),
        ],
        common_mistakes=[
            GrammarMistake(
                "Kaj ko bi midve poklicale mentorico?",
                "Kaj ko bi midve poklicali mentorico?",
                "V knjižni slovenščini se oblika ob »midve« konča na -li.",
            ),
        ],
        related=["sl-discourse-particles-c1", "sl-conditional-offer-c1"],
    ),
    GrammarTopic(
        "sl-corrective-focus-c1",
        "Popravek nesporazuma: ne …, ampak …; prav",
        "C1",
        "Členki v pogovoru",
        "Usmeri popravek na sporni podatek in ohrani veljavni del sporočila.",
        "V paru »ne …, ampak …« postavi nasproti istovrstna dela povedi. Če je sogovornik "
        "izločil ravno pravo možnost, jo lahko poudariš s »prav«. Tako se izogneš vtisu, "
        "da zavračaš vse, kar je povedal.",
        structure="ne + prvi člen, ampak + drugi člen; prav + poudarjeni člen",
        rules=[
            "Oba člena prilagodi isti glagolski vezavi, tudi če glagol poveš le enkrat.",
            "»Prav« postavi tik pred tisto, kar želiš izpostaviti.",
        ],
        examples=[
            GrammarExample("Pomoč potrebujemo ne pri selitvi, ampak pri popisu."),
            GrammarExample("»Naj stare mape pustim tu?« – »Prav te mape morava odnesti.«"),
        ],
        common_mistakes=[
            GrammarMistake(
                "Govorim ne o ceni, ampak o rok.",
                "Govorim ne o ceni, ampak o roku.",
                "Ob »govoriti o« sta oba primerjana izraza v mestniku.",
            ),
        ],
        related=["sl-discourse-particles-c1", "sl-scalar-particles-c1"],
    ),
    GrammarTopic(
        "sl-modal-scope-c1",
        "Ni treba, ne smeš in ne moreš",
        "C1",
        "Doseg zanikanja",
        "Loči odsotnost obveznosti od prepovedi in dejanske ovire.",
        "»Ni ti treba« te razbremeni obveznosti. »Ne smeš« praviloma izraža prepoved, "
        "»ne moreš« pa lahko kaže na oviro. Ker se zadnja zveza v pogovoru uporablja "
        "tudi za zavrnitev, pri pisanju pravil izrecno navedi, kaj je prepovedano.",
        structure="komu + ni treba + nedoločnik; ne smeti / ne moči + nedoločnik",
        rules=[
            "V zvezi »ni vam treba« je oseba v dajalniku.",
            "Pri »ne smete« in »ne morete« se glagol ujema z osebkom.",
        ],
        examples=[
            GrammarExample("Na uvod vam ni treba priti, med vajo pa ne smete vstopati."),
            GrammarExample("Prijavnice ne morem oddati, ker se stran ne odpre."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Vi ni treba čakati v vrsti.",
                "Vam ni treba čakati v vrsti.",
                "Poudarjeno osebo ob »ni treba« izrazimo z dajalnikom.",
            ),
        ],
        related=["sl-quantified-negation-c1", "sl-exception-clauses-c1"],
    ),
    GrammarTopic(
        "sl-quantified-negation-c1",
        "Zanikanje celote: niso vsi, nihče ni",
        "C1",
        "Doseg zanikanja",
        "Pri povzemanju izidov ohrani obseg izvirne trditve.",
        "»Niso vsi glasovali za« izključuje soglasno podporo, ne pove pa, koliko glasov "
        "je predlog dobil. »Nihče ni glasoval za« število glasov za jasno postavi na nič. "
        "Vzdržanega glasu ne štej samodejno med glasove proti.",
        structure="niso vsi + deležnik; nihče ni + deležnik; nobeden od + rodilnik",
        rules=[
            "Ob nikalnem zaimku »nihče« v stavku zanikaš tudi povedek.",
            "Ob »nobeden od njiju« ostane povedek v ednini.",
        ],
        examples=[
            GrammarExample("Vseh deset je prišlo, vendar niso vsi oddali glasovnice."),
            GrammarExample("Nobeden od njiju ni glasoval proti. Oba sta se vzdržala."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Nihče od navzočih je zahteval ponovitev.",
                "Nihče od navzočih ni zahteval ponovitve.",
                "Ob »nihče« zanikamo glagol, predmet pa preide v rodilnik.",
            ),
        ],
        related=["sl-modal-scope-c1", "sl-scalar-particles-c1"],
    ),
    GrammarTopic(
        "sl-scalar-particles-c1",
        "Doseg členkov le, celo in šele",
        "C1",
        "Poudarek in omejitev",
        "Z izbiro in mestom členka sporoči, kaj je omejeno ali nepričakovano.",
        "»Le« izloči druge možnosti, »celo« vključi tudi malo pričakovano možnost, "
        "»šele« pa mejo pogosto predstavi kot pozno ali težko dosegljivo. V govoru "
        "pomaga naglas, v pisnem navodilu pa skrbno izberi besedni red.",
        structure="le + oseba / dejanje / čas; celo + nepričakovani člen; šele + meja",
        rules=[
            "Za nedvoumno omejitev postavi »le« neposredno pred omejeni izraz.",
            "Pri »šele po« preveri, kateri dogodek mora najprej nastopiti.",
        ],
        examples=[
            GrammarExample(
                "Le člani lahko vadijo ob nedeljah. Člani lahko vadijo le ob nedeljah.",
                note="Prvič omejimo krog ljudi, drugič dneve vadbe.",
            ),
            GrammarExample("Celo nastopajoči so za spremembo izvedeli šele ob prihodu."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Le dijaki imajo popust ob sredah.",
                "Dijaki imajo popust le ob sredah.",
                "Če želiš omejiti dneve popusta za dijake, mora biti poudarjen čas.",
            ),
        ],
        related=["sl-corrective-focus-c1", "sl-quantified-negation-c1"],
    ),
    GrammarTopic(
        "sl-narrative-perspective-c1",
        "Pogled nazaj: takrat, dotlej, zdaj",
        "C1",
        "Pripoved",
        "Usmeri poslušalca od nekdanjega doživljanja k današnji presoji in nazaj.",
        "»Takrat« zasidra pripoved v izbranem trenutku, »dotlej« zajame čas do njega. "
        "Če danes o dogodku veš več, to nakaži z »zdaj« ali »danes«. Poslušalec tako "
        "dejstev, ki si jih odkril pozneje, ne bo pripisal tvojemu tedanjemu jazu.",
        structure="takrat …; dotlej …; danes vem, da …; tistega dne pa …",
        rules=[
            "Pred »dotlej« vzpostavi jasno časovno mejo.",
            "Po današnjem komentarju ponovi časovno ali krajevno oporo prekinjenega prizora.",
        ],
        examples=[
            GrammarExample(
                "Tisto jesen sem prvič sedla na vlak. Dotlej sem ga le gledala z mostu."
            ),
            GrammarExample(
                "Danes vem, da je šlo za vajo. Tisto jutro pa sem na peronu trepetal od strahu.",
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Pri šestih sva prvič sedla na vlak. Odtlej sva hodila le peš.",
                "Pri šestih sva prvič sedla na vlak. Dotlej sva hodila le peš.",
                "Če opisuješ čas pred prvo vožnjo, uporabi »dotlej«. »Odtlej« meri naprej.",
            ),
        ],
        related=["sl-future-in-past-c1", "sl-historic-present-c1"],
    ),
    GrammarTopic(
        "sl-future-in-past-c1",
        "Prihodnost z vidika preteklega dogodka",
        "C1",
        "Pripoved",
        "Povzemi nekdanja pričakovanja, tudi če se niso uresničila.",
        "V povedi »Mislila sem, da se bom vrnila« se vrnitev umešča za trenutek "
        "razmišljanja. Lahko je že davno za nami ali pa je sploh ni bilo. Kadar je "
        "pomemben izid, ga dodaj v naslednjem stavku.",
        structure="pričakoval sem, da bom …; ni slutila, da bo čez …",
        rules=[
            "Prihodnjik v odvisniku lahko ohraniš ob pretekliku v glavnem stavku.",
            "Za čas po opisanem dnevu uporabi »naslednji dan«, kadar bi bil »jutri« dvoumen.",
        ],
        examples=[
            GrammarExample(
                "Leta 1995 sva računala, da se bova jeseni vrnila. Ostala sva tri leta."
            ),
            GrammarExample("Nihče ni slutil, da bo čez teden dni po tej progi peljal zadnji vlak."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Mislili sva, da se bove vrnile zvečer.",
                "Mislili sva, da se bova vrnili zvečer.",
                "V knjižnem jeziku pri ženski dvojini rečemo »da se bova vrnili«.",
            ),
        ],
        related=["sl-narrative-perspective-c1", "sl-reported-evidence-c1"],
    ),
    GrammarTopic(
        "sl-historic-present-c1",
        "Pripovedni sedanjik v živem prizoru",
        "C1",
        "Pripoved",
        "Približaj pretekli dogodek poslušalcu in nato skleni pripoved.",
        "Ko čas že določiš s preteklikom ali datumom, lahko dogajanje prikažeš, kot da "
        "se odvija pred poslušalcem. V pripovednem sedanjiku tudi dovršni glagoli "
        "nizajo posamezne dogodke. S preteklikom se lahko vrneš k povzetku posledic.",
        structure="preteklik za okvir → sedanjik za prizor → preteklik za izid",
        rules=[
            "Časovni okvir postavi, preden poslušalca prestaviš v središče prizora.",
            "Prehod lahko označiš z »nenadoma«, vrnitev pa s »pozneje«.",
        ],
        examples=[
            GrammarExample(
                "Bilo je sredi zime. Naenkrat vlak obstane, luči ugasnejo in vse utihne."
            ),
            GrammarExample(
                "Odprem vrata in zagledam brata. Šele pozneje mi je povedal, zakaj je prišel."
            ),
        ],
        common_mistakes=[
            GrammarMistake(
                "Stopim na peron in zagledal strojevodjo.",
                "Stopim na peron in zagledam strojevodjo.",
                "Za nadaljevanje prizora v sedanjiku uporabi osebno obliko tudi za »in«.",
            ),
        ],
        related=["sl-narrative-perspective-c1", "sl-future-in-past-c1"],
    ),
    GrammarTopic(
        "sl-reported-requests-c1",
        "Prenos prošnje z »naj« in dvojinskimi zaimki",
        "C1",
        "Posredovanje",
        "Posreduj prošnjo tako, da bo jasno, kdo naj komu ustreže.",
        "Ob spremembi naslovnika se spremeni tudi oseba zaimkov. Če ti dva lastnika "
        "rečeta »Pošljite nama načrt«, ju pri pogovoru z načrtovalko zastopa »jima«. "
        "Če odgovarjaš lastnikoma, se nanju obrneš z »vama«.",
        structure="prosita, naj jima …; sporočim vama, da …",
        rules=[
            "V odvisniku z »naj« glagolsko osebo prilagodi tistemu, ki naj kaj stori.",
            "Pri dveh prejemnikih loči »nama«, »vama« in »jima« glede na udeležence pogovora.",
        ],
        examples=[
            GrammarExample("Gospodar in gospodinja prosita, naj jima pošljete osnutek pogodbe."),
            GrammarExample("Obema sporočam, da vama bo geodet jutri pokazal mejo."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Oba soseda prosita, naj mu vrnemo ključ.",
                "Oba soseda prosita, naj jima vrnemo ključ.",
                "Če sta prejemnika oba soseda, ju zastopa dvojinska oblika »jima«.",
            ),
        ],
        related=["sl-reported-evidence-c1", "sl-nominalisation-roles-c1"],
    ),
    GrammarTopic(
        "sl-thematic-contrast-c1",
        "Soočenje stališč: kar zadeva, medtem ko",
        "C1",
        "Posredovanje",
        "Primerjaj stališči glede istega vprašanja in loči spor od soglasja.",
        "S »kar zadeva« omejiš povzetek na eno temo. Z »medtem ko« lahko izpostaviš "
        "nasprotje med stališčema tudi takrat, ko ju osebi nista izrazili sočasno. "
        "Pri menjavi teme znova poimenuj obe strani, če bi bili zaimki nejasni.",
        structure="kar zadeva + tožilnik, …; eni …, medtem ko drugi …",
        rules=[
            "Ob »kar zadeva« uporabi tožilnik: »kar zadeva novo traso«.",
            "Kadar »medtem ko« uvaja primerjavo, postavi vejico pred celotno zvezo.",
        ],
        examples=[
            GrammarExample("Kar zadeva oznake, se društvi strinjata, glede ograje pa še ne."),
            GrammarExample("Vodniki želijo prehod ob potoku, medtem ko kmetje predlagajo obvoz."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Kar zadeva nove trase, sta lastnika soglasna glede nje.",
                "Kar zadeva novo traso, sta lastnika soglasna glede nje.",
                "Ob eni predlagani trasi potrebujemo tožilnik ednine, ne rodilnika.",
            ),
        ],
        related=["sl-mediation-links-c1", "sl-corrective-focus-c1"],
    ),
    GrammarTopic(
        "sl-mediation-links-c1",
        "Zapis dogovora: da, ali in vprašalni odvisnik",
        "C1",
        "Posredovanje",
        "Loči vsebino sprejetega sklepa od vprašanja, ki ostaja odprto.",
        "Po »dogovorili smo se, da« navedeš sprejeto vsebino. Po »preverili bomo, ali« "
        "odgovor še ni znan. Če je dogovorjeno dejanje, ne pa njegov izvajalec, združi "
        "obe informaciji in odprti del uvedi s »kdo«.",
        structure="dogovorili smo se, da …; odprto ostaja, ali / kdo / kdaj …",
        rules=[
            "Pri povzemanju razlikuj med sklepom, da se nekaj preveri, in izidom preverjanja.",
            "Če je celotna poved trdilna, jo kljub vključenemu vprašanju končaj s piko.",
        ],
        examples=[
            GrammarExample("Sklenili smo, da preverimo, ali občina lahko odkupi pas zemljišča."),
            GrammarExample("Most bomo obnovili. Odprto ostaja, kdo bo med deli urejal obvoz."),
        ],
        common_mistakes=[
            GrammarMistake(
                "Preverili bomo, ali poteka meja ob jarku?",
                "Preverili bomo, ali poteka meja ob jarku.",
                "V zapisniku s to povedjo poročamo o nalogi in ne sprašujemo bralca.",
            ),
        ],
        related=["sl-thematic-contrast-c1", "sl-necessary-condition-c1"],
    ),
]
