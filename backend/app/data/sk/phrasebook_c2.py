"""Slovak C2 phrases for humour, attribution and conversational repair."""

from app.data._types import PhrasebookCategory, PhrasebookEntry

C2_CATEGORIES: list[PhrasebookCategory] = [
    PhrasebookCategory(
        "sk-sharing-a-joke-c2",
        "C2",
        "Keď sa kamarát chytí vtipu",
        "🎭",
        [
            PhrasebookEntry(
                "Ja a orientačný zmysel? Veď ja by som sa stratil aj na kruhovom objazde.",
                "S úsmevom odpovedáš na poznámku, že si zase odbočil priskoro.",
                "informal",
                "c2-unit-1",
            ),
            PhrasebookEntry(
                "Tak toto je ten tvoj vánok? Veď mi odfúklo čiapku!",
                "Doberáš si kamaráta, ktorý pred výletom zľahčoval silu vetra.",
                "informal",
                "c2-unit-1",
            ),
            PhrasebookEntry(
                "Už len to nám chýbalo! Kto z vás vie tlačiť auto do kopca?",
                "Po ďalšej poruche sa snažíš rozosmiať posádku.",
                "informal",
                "c2-unit-1",
            ),
            PhrasebookEntry(
                "To tvoje „veľa šťastia“ mám brať ako povzbudenie či ako varovanie?",
                "Pred náročnou schôdzkou si hravo overuješ zmysel dvojznačného želania.",
                "informal",
                "c2-unit-1",
            ),
            PhrasebookEntry(
                "Teraz vážne, neprehnal som to s tou poznámkou pred ostatnými?",
                "Po spoločnom obede sa kolegyne medzi štyrmi očami pýtaš na svoj žart.",
                "neutral",
                "c2-unit-1",
            ),
        ],
    ),
    PhrasebookCategory(
        "sk-keeping-voices-distinct-c2",
        "C2",
        "Keď v príbehu zaznie viac hlasov",
        "🎙",
        [
            PhrasebookEntry(
                "Použila slovo „nátlak“ priamo pani riaditeľka, alebo tak situáciu vnímate vy?",
                "V rozhovore si overuješ pôvod hodnotiaceho výrazu.",
                "formal",
                "c2-unit-2",
            ),
            PhrasebookEntry(
                "Za presné znenie neručím, ale v tomto duchu sa vyjadril.",
                "Kamarátovi približuješ obsah rozhovoru, z ktorého nemáš záznam.",
                "neutral",
                "c2-unit-2",
            ),
            PhrasebookEntry(
                "Vraj sa tam zmestíme všetci. Bol si sa v tej sále vôbec pozrieť?",
                "Pochybuješ o odhade kapacity a pýtaš sa na osobnú skúsenosť.",
                "informal",
                "c2-unit-2",
            ),
            PhrasebookEntry(
                "Toľko z listu pani starostky. Teraz mi dovoľte pripojiť vlastný postreh.",
                "Pri verejnom čítaní oddeľuješ záver citátu od svojho komentára.",
                "formal",
                "c2-unit-2",
            ),
            PhrasebookEntry(
                "Tu už podľa mňa počujeme dcéru. Kto iný by mal taký strach z návratu domov?",
                "V čitateľskom klube vysvetľuješ, čie obavy zaznievajú v rozprávaní.",
                "neutral",
                "c2-unit-2",
            ),
        ],
    ),
    PhrasebookCategory(
        "sk-precise-minutes-c2",
        "C2",
        "Spresňovanie zápisnice pred podpisom",
        "📝",
        [
            PhrasebookEntry(
                "Mohli by sme namiesto „zamietla“ uviesť „odložila na ďalšie rokovanie“?",
                "Upozorňuješ na rozdiel medzi konečným verdiktom rady a odkladom.",
                "formal",
                "c2-unit-3",
            ),
            PhrasebookEntry(
                "Platí to len pre členov výboru alebo aj pre ich náhradníkov?",
                "Overuješ si okruh ľudí, ktorí majú dostať podklady.",
                "neutral",
                "c2-unit-3",
            ),
            PhrasebookEntry(
                "Čí návrh má napokon Eva predstaviť, svoj alebo Zuzanin?",
                "V zápise sa spomínajú dve autorky aj dve verzie riešenia.",
                "neutral",
                "c2-unit-3",
            ),
            PhrasebookEntry(
                "Dajme tam radšej meno, z toho „jej“ sa nedá vyčítať, o kom je reč.",
                "Pri spoločnej úprave textu navrhuješ kolegovi odstrániť dvojznačnosť.",
                "informal",
                "c2-unit-3",
            ),
            PhrasebookEntry(
                "Výhrada sa týkala výlučne spôsobu výpočtu. Samotnú sadzbu sme nespochybnili.",
                "Pred podpisom vymedzuješ rozsah námietky svojho oddelenia.",
                "formal",
                "c2-unit-3",
            ),
        ],
    ),
    PhrasebookCategory(
        "sk-turns-of-phrase-c2",
        "C2",
        "Ako vystihnúť situáciu jednou vetou",
        "💬",
        [
            PhrasebookEntry(
                "Tým si asi niekomu stúpila na otlak. Zrazu bolo v sále ticho.",
                "Po besede komentuješ reakciu publika na kamarátkinu otázku.",
                "informal",
                "c2-unit-4",
            ),
            PhrasebookEntry(
                "Ešteže som si včas stúpil na jazyk, už som ti skoro prezradil koniec.",
                "Pri rozhovore o detektívke sa pribrzdíš pred rozuzlením zápletky.",
                "informal",
                "c2-unit-4",
            ),
            PhrasebookEntry(
                "Doteraz nám hádzali polená pod nohy a zrazu sa chcú pridať?",
                "Čuduješ sa, že dlhoroční odporcovia projektu prejavili záujem o spoluprácu.",
                "informal",
                "c2-unit-4",
            ),
            PhrasebookEntry(
                "S tým rozpisom služieb ste trafili klinec po hlavičke.",
                "Oceňuješ, že kolegyňa pomenovala skutočnú príčinu sporov v tíme.",
                "neutral",
                "c2-unit-4",
            ),
            PhrasebookEntry(
                "Ako sa u nás v kancelárii hovorí, kto prv príde, ten odvápňuje kávovar.",
                "Novému kolegovi žartom vysvetľuješ, prečo sa ráno nikto neponáhľa.",
                "informal",
                "c2-unit-4",
            ),
        ],
    ),
    PhrasebookCategory(
        "sk-public-notices-c2",
        "C2",
        "Keď sa ľudia pýtajú, čo oznam znamená pre nich",
        "📢",
        [
            PhrasebookEntry(
                "Ak vám prišla výzva na doplnenie, pošlite len doklady, ktoré sú v nej uvedené.",
                "Pri priehradke vysvetľuješ, kto má doplniť žiadosť a v akom rozsahu.",
                "neutral",
                "c2-unit-5",
            ),
            PhrasebookEntry(
                "Rozhoduje, kedy zásielku dostaneme, nie dátum na pečiatke pošty.",
                "Telefonicky objasňuješ, ako sa posudzuje dodržanie lehoty.",
                "neutral",
                "c2-unit-5",
            ),
            PhrasebookEntry(
                "Zastúpiť vás môže aj dcéra, ak jej na prevzatie udelíte plnú moc.",
                "Vysvetľuješ klientovi možnosť vyzdvihnutia dokladu v zastúpení.",
                "formal",
                "c2-unit-5",
            ),
            PhrasebookEntry(
                "Poviem ti to po lopate: ak už máš číslo, do radu sa znova stavať nemusíš.",
                "Kamarátovi prekladáš do bežnej reči zložitý pokyn na tabuli.",
                "informal",
                "c2-unit-5",
            ),
            PhrasebookEntry(
                "V ozname sa uvádza, kto opravu vykoná. O tom, kto ju nariadil, sa tam nepíše.",
                "Na stretnutí vlastníkov oddeľuješ overený údaj od domnienky.",
                "neutral",
                "c2-unit-5",
            ),
        ],
    ),
    PhrasebookCategory(
        "sk-sensitive-replies-c2",
        "C2",
        "Ako sa ohradiť a ako sa ospravedlniť",
        "🤝",
        [
            PhrasebookEntry(
                "Ak dovolíte, už v samotnej otázke je nepresnosť. Toto je naša prvá žiadosť.",
                "Pri rozhovore s úradníkom opravuješ predpoklad, že žiadosť podávate opakovane.",
                "formal",
                "c2-unit-6",
            ),
            PhrasebookEntry(
                "Ale áno, ozvala som sa mu. Len som nechcela písať všetkým naraz.",
                "Po otázke, či si kolegu nechala bez odpovede, vysvetľuješ súkromnú správu.",
                "neutral",
                "c2-unit-6",
            ),
            PhrasebookEntry(
                "Nie, súhlas som nedal. Povedal som len, že si návrh prečítam.",
                "Po zápornej otázke potvrdzuješ, že si sa ešte k ničomu nezaviazal.",
                "neutral",
                "c2-unit-6",
            ),
            PhrasebookEntry(
                "Prepáč, že som to pred nimi vytiahol. Mal som sa ťa najprv opýtať.",
                "Uznávaš, že si bez dovolenia otvoril súkromnú tému medzi priateľmi.",
                "informal",
                "c2-unit-6",
            ),
            PhrasebookEntry(
                "Mrzí ma, že som vám pripísala cudzí výrok. Ak si želáte, prečítam opravu aj v éteri.",
                "Po rozhovore v rádiu uznávaš omyl a hosťovi ponúkaš verejnú nápravu.",
                "formal",
                "c2-unit-6",
            ),
        ],
    ),
    PhrasebookCategory(
        "sk-public-debate-c2",
        "C2",
        "Reakcie na pripomienky z publika",
        "🙋",
        [
            PhrasebookEntry(
                "Pomôcť nám to pomôže, lenže prvé výsledky uvidíme až o rok.",
                "Na schôdzi uznávaš prínos návrhu a zároveň mierniš očakávania.",
                "neutral",
                "c2-unit-7",
            ),
            PhrasebookEntry(
                "V tomto vám dávam za pravdu. Pri otázke financovania sa však rozchádzame.",
                "Po vystúpení oponentky vymedzuješ, kam až siaha tvoj súhlas.",
                "formal",
                "c2-unit-7",
            ),
            PhrasebookEntry(
                "Bez súhlasu vlastníkov sa do toho nepustíme. Ani potom však nebude rozhodnuté.",
                "Vysvetľuješ, prečo podpisy vlastníkov samy osebe nezaručia začatie stavby.",
                "neutral",
                "c2-unit-7",
            ),
            PhrasebookEntry(
                "Údaj o počte hlasov beriem späť. Na výsledku hlasovania sa tým nič nemení.",
                "Po upozornení z publika odvolávaš len chybný údaj.",
                "formal",
                "c2-unit-7",
            ),
            PhrasebookEntry(
                "Skôr než udelím slovo ďalšiemu hosťovi, vrátim sa k žiadosti o opravu.",
                "Ako moderátorka dávaš priestor na uvedenie nepresnosti na pravú mieru.",
                "formal",
                "c2-unit-7",
            ),
        ],
    ),
]
