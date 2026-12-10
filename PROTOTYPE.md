# Kurník

Systém pro automatizaci kurníku s detekcí snesených vajec - bakalářská práce

## Zadání

- Prostudujte možnosti automatizace uzavírání kurníku, možné metody detekce snesených vajec a dostupné možnosti komunikace a připojení zařízení do IoT sítě (např. NB-IoT, WiFi, LoRaWAN).
- Navrhněte systém pro automatické otevírání a uzavírání dvířek kurníku s možností rozšíření o jednotky se senzory ve snáškových hnízdech (min. 5 hnízd). Prostudujte možnosti napájení z akumulátoru nebo fotovoltaického panelu. Proveďte analýzu možnosti přenosu dat do cloudu a jejich zobrazení uživateli včetně historie snášek a možnosti vzdáleného ovládání, například skrze aplikaci.
- Na základě analýzy navrhněte způsob vzdálené uživatelské interakce pro zobrazení stavu dvířek, manuální ovládání a počítání snesených vajec.
- Navrhněte schéma zařízení, které bude obsahovat mikrořadič, komunikační modul, senzory, řízení dvířek, napájecí/nabíjecí obvody. Dbejte na nízký příkon celého zařízení. Proveďte návrh desky plošných spojů.
- Zkonstruujte hardwarovou realizaci navrženého systému. Osaďte a zprovozněte řídicí elektroniku. Vytvořte ovládací firmware. Realizujte přenos dat ze zařízení k uživateli včetně ovládacího rozhraní a možnosti zobrazení historie.
- Ověřte funkčnost systému experimentálním měřením a vyhodnoťte spolehlivost detekce a ovládání.
- Zveřejněte veškeré výrobní podklady na vhodné platformě (např. GitHub).

## Schémata

## Elektronika - hlavní

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Schematics/block_schematic_electronics_main_white.png">
  <source media="(prefers-color-scheme: light)" srcset="Schematics/block_schematic_electronics_main_black.png">
  <img alt="electronics_block_schematic_main" src="Schematics/block_schematic_electronics_main_black.png">
</picture>

## Elektronika - hnízda

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Schematics/block_schematic_electronics_nests_white.png" width="80%">
  <source media="(prefers-color-scheme: light)" srcset="Schematics/block_schematic_electronics_nests_black.png" width="80%">
  <img alt="electronics_block_schematic_nests" src="Schematics/block_schematic_electronics_nests_black.png" width="80%">
</picture>

## Komunikace

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Schematics/block_schematic_comms_white.png" width="70%">
  <source media="(prefers-color-scheme: light)" srcset="Schematics/block_schematic_comms_black.png" width="70%">
  <img alt="comms_block_schematic" src="Schematics/block_schematic_comms_black.png" width="70%">
</picture>

<br><br>

> Uživatelské příkazy cestují opačným směrem

## Popis

### 1) Mechanika

### a) Krabičky

Solární panel je uchycen v rámečku vytištěném z materiálu PETG, jehož vnější rozměr (360 × 240 mm) přesahuje rozměr panelu (340 × 220 mm) o 10 mm po každé straně. Tento materiál byl zvolen pro jeho vysokou houževnatost a teplotní odolnost. Kapsa pro panel je hluboká 4 mm, tedy o 1 mm více než tloušťka panelu, aby panel po vložení mírně zapadl pod úroveň okraje rámečku a nedocházelo k zadržování vody na jeho povrchu. Dno kapsy je opatřeno výřezem o rozměru 320 × 200 mm, odpovídajícím aktivní ploše panelu, takže rámeček má tvar pasparty a nestíní dopadající sluneční záření. Po vložení panelu do kapsy je spára mezi jeho okrajem a stěnou rámečku vyplněna venkovním UV odolným silikonovým tmelem, čímž vzniká vodotěsné a zároveň mechanicky pevné spojení bez nutnosti vrtat do samotného panelu. Rámeček je přišroubován přímo ke stěně kurníku vruty 4 × 40 mm s hmoždinkami 6x30 mm, a to přes čtyři otvory o průměru 4,3 mm v rozích mimo aktivní plochu panelu.

Konstrukce obsahuje jednu krabičku pro akumulátor o tloušťce stěny 2,4 mm a jednu krabičku (K) o tloušťce stěny 1,6 mm určenou pro mechaniku a elektroniku dvířek a hlavní mikrořadič. Pro každé snáškové hnízdo je dále vyhrazena samostatná krabička (Kx) se stejnou tloušťkou stěny, obsahující potřebnou elektroniku a hnízdový mikrořadič. Všechny krabičky jsou vytištěny na 3D tiskárně z materiálu PETG.

Víko s přesahem 2 mm (o tloušťce 2,4 mm pro krabičku K a 1,6 mm pro krabičku Kx) je vytištěno samostatně. K tělu krabičky K se upevňuje pomocí šesti šroubů M3×6 mm z nerezové oceli A2, pro které jsou ve víku připraveny průchozí otvory o průměru 3,3 mm. V horních rozích krabičky K (a uprostřed jejích delších stran) jsou umístěny nálitky o průměru 7,5 mm a výšce 7 mm, které jsou ze spodní strany spádované pod úhlem 45° pro snadný tisk bez podpor; obsahují otvory (průměr 3,9 mm, hloubka 6 mm) určené pro zatavení mosazných závitových vložek M3 o délce 5 mm a vnějším průměru 4,2 mm. Víko krabičky Kx je připevněno stejným způsobem, pouze pomocí čtyř šroubů v rohových nálitcích.

Zadní stěna krabiček je ve svislém směru prodloužena a má tloušťku 3,5 mm; v každém rohu této stěny jsou otvory o průměru 4,3 mm pro vruty 4 × 40 mm, které umožňují upevnění krabiček k betonové stěně kurníku pomocí hmoždinek 6x30 mm.

V krabičkách K a Kx jsou desky plošných spojů (o standardní tloušťce 1,6 mm) umístěny u dna, přičemž v krabičce K je deska situována vpravo dole a v krabičce Kx dole. Ke dnu jsou desky upevněny přes montážní otvory (průměr 3,2 mm) pomocí šroubů M3×6 mm z nerezové oceli A2, které vedou shora do distančních sloupků. Ty mají výšku 7 mm, vnější průměr 7,5 mm a jsou opatřeny otvory (průměr 3,9 mm, hloubka 6 mm) pro zatavení mosazných závitových vložek M3 o délce 5 mm a vnějším průměru 4,2 mm.

Krabička K je na stěně umístěna na výšku (anténou směrem vzhůru). Na její horní straně vzadu uprostřed a na pravém boku u stěny nahoře (na výšku) se nacházejí výřezy ve tvaru písmene U (šířka 13 mm, hloubka 8 mm, zaoblení rohů 1 mm); kromě toho disponuje i dodatečně vyvrtaným otvorem o průměru 4 mm pro průchod lanka. Krabička Kx je oproti tomu orientována naležato. Stejný výřez tvaru U má umístěný na její spodní straně vzadu uprostřed a dále po jednom vzadu uprostřed levého i pravého boku, kde jsou orientovány na výšku. Krabička pro akumulátor je pak ve spodní části u zadní stěny uprostřed opatřena totožným výřezem pro průchod napájecích kabelů a dvěma větracími otvory o průměru 4 mm v horní a spodní části, které zajišťují cirkulaci vzduchu uvnitř.

Hlavní vypínač je zvenku na horní stěně krabičky K, vpravo od místa, kde do krabičky vstupuje lišta; zacvakává se do obdélníkového otvoru 13 × 19,2 mm. Hroty západek vypínače jsou 4,16 mm pod spodní hranou jeho rámečku, proto je stěna v okolí otvoru zesílena na 4 mm: západky za ní celé vyskočí a vypínač drží bez vůle, zatímco při tloušťce 1,6 mm by se v otvoru viklal.

### b) Kabeláž

Pro připojení solárního panelu a akumulátoru je použita měděná ohebná licna o průřezu 1,5 mm², připojená přes 4pinovou pružinovou WAGO svorkovnici s roztečí 5,08 mm k desce plošných spojů. Tento průřez poskytuje dostatečnou proudovou rezervu při minimálním úbytku napětí. Kabely akumulátoru jsou připojeny přes izolované zásuvky Faston F1. Mezi akumulátorem a svorkovnicí i mezi solárním panelem a svorkovnicí je sériově zařazen vždy jeden pól hlavního vypínače, připojený taktéž izolovanými zásuvkami Faston F1. Stejným způsobem, avšak za využití licny o průřezu 0,5 mm², jsou k desce plošných spojů připojeny mikrospínače. Motor je u finální verze přes držák připevněn přímo k desce plošných spojů; u prototypu je připojen licnou o průřezu 0,5 mm² přes 2pinovou svorkovnici.

Pro datovou komunikaci byl zvolen kabel UTP CAT5e typu licna, jehož kroucené páry omezují rušení. K deskám plošných spojů je připojený přes konektory RJ45. Prodloužení vodičů tenzometru o průřezu 0,08 mm² zajišťují 4 vodiče plochého kabelu o stejné barvě a průřezu. Spojeny jsou pájkou a přes každý spoj je převlečena smršťovací bužírka s lepidlem o poměru 3:1 a rozměru 3 mm / 1 mm. K desce plošných spojů jsou připojeny přes 4pinovou pružinovou WAGO svorkovnici.

Kabely a vodiče jsou vedeny v klasické elektroinstalační PVC liště o rozměrech 15 × 10 mm, upevněné k betonové stěně, respektive základové desce, pomocí vrutů 3 × 30 mm a hmoždinek 5x25 mm. Spoje jsou utěsněny akrylovým tmelem. Speciální UV odolná lišta není pro kabely vedené po venkovní stěně kurníku potřeba, protože tato stěna je vystavena slunci pouze při jeho západu. Životnost běžné lišty se odhaduje na 5–10 let.

U prototypu jsou využity stejné kabely, vodiče a svorkovnice. Na rozdíl od finální verze jsou ale využity drátky do nepájivého pole o průřezu 0,5 mm², který plně vyhovuje proudovému odběru systému.

### c) Konstrukce

Hlavní část systému je umístěna na vnější stěně kurníku, která splňuje požadavky na umístění solárního panelu popsané v kapitole Napájení. Toto řešení zjednodušuje montáž a zároveň z velké části eliminuje vliv amoniaku ze slepičího trusu na elektroniku.

Na betonovou stěnu jsou pomocí vrutů a hmoždinek připevněny svislé dřevěné hranolky, k jejichž bočním stěnám jsou vruty upevněny hliníkové U-profily se šířkou dna 15 mm, výškou bočních stěn 15 mm, tloušťkou 1,5 mm a délkou 1 m. První vrut je umístěn na horní pozici, nad kterou se dvířka nikdy nedostanou, a druhý vrut na dolní pozici, kam dvířka nikdy nedojedou. U-profily zajišťují přesné vedení dvířek při minimálním tření. V těchto profilech se ve svislém směru pohybují nalakovaná pěněná PVC dvířka o rozměrech 24 × 35 cm a tloušťce 8 mm (pozor na výrobní tolerance). Hmotnost těchto dvířek je 350 g. Při vrtání otvorů do PVC je nutné použít nízké otáčky a nevyvíjet nadměrný přítlak. Pěněné PVC bylo zvoleno pro nízkou hmotnost, odolnost proti vlhkosti a snadnou obrobitelnost.

V horní i dolní části hranolku jsou ve svislé ose uprostřed zapuštěny dva pákové koncové spínače sledující polohu dvířek. Záhlubení široká 6,5 mm a vysoká 20 mm z vnitřní strany a široká 4 mm a vysoká 14 mm z vnější strany vedou skrz hranolek a 15 mm širokou hliníkovou drážku; z vnější strany jsou kabely vyvedeny přímo do 10 mm široké a 15 mm vysoké lišty. Spínače jsou upevněny vruty o průměru 2 mm. Toto provedení představuje jednoduché řešení určování krajních poloh dvířek.

Na horní části přední strany dvířek je umístěno závěsné očko M5 z nerezové oceli A2, upevněné podložkou a samojistnou maticí ze stejného materiálu; očko prochází otvorem o průměru odpovídajícím jeho metrickému závitu. Očkem je protaženo syntetické lanko (zednická šňůra) o průměru 2 mm, zajištěné dračí smyčkou zakápnutou vteřinovým lepidlem. Syntetická šňůra nekoroduje, má nízkou průtažnost a je odolná vůči vlhkosti.

Lanko vede kolmo vzhůru do krabičky K, kde je navíjeno na špulku vytištěnou z materiálu PETG (šířka 2 cm, vnější průměr 2,5 cm). Lanko je provlečeno otvorem o průměru 3 mm na okraji špulky (na straně vzdálenější od motoru) a zajištěno osmičkovým uzlem, rovněž zakápnutým vteřinovým lepidlem; uzel je zapuštěn 8 mm hluboko do záhlubení o průměru 10 mm a lanko z něj vychází na okraji záhlubení směrem k okraji špulky.

Špulka má otvor s D-profilem (průměr 3 mm, hloubka 10 mm); pomocí stavěcího šroubu (červíku) M5x6 mm z nerezové oceli A4 a mosazné závitové vložky M5 (výška 5,8 mm, průměr 7,1 mm) je upevněna na hřídeli nízkootáčkového (20 rpm) stejnosměrného motoru s kovovou převodovkou (6 V), a to ze strany, kde vstupuje lanko. Stejnosměrný motor s převodovkou byl zvolen místo krokového motoru, protože vystačí s jednoduchým budičem, převodovka mu dává vysoký krouticí moment a polohu dvířek určují koncové spínače, takže není potřeba počítat kroky. U finální verze bude motor přes držák připevněn k hlavní desce plošných spojů.

<br>

**Tah motoru pro různé krouticí momenty**

$$
M = F \cdot r
$$

$$
F_j = \frac{M_j}{r_s} = \frac{5\ \text{N·cm}}{12,5\ \text{mm}} = 4\ \text{N} \approx \mathbf{400\ \text{g tahu}}
$$

$$
F_d = \frac{M_d}{r_s} = \frac{4\ \text{N·cm}}{12,5\ \text{mm}} = 3,2\ \text{N} \approx \mathbf{320\ \text{g tahu}}
$$

$$
F_k = \frac{M_k}{r_s} = \frac{25\ \text{N·cm}}{12,5\ \text{mm}} = 20\ \text{N} \approx \mathbf{2\ \text{kg tahu}}
$$

kde:

- $F_j$ ... síla při jmenovitém krouticím momentu
- $F_d$ ... síla při doporučeném dlouhodobém trvalém zatížení
- $F_k$ ... síla při maximálním krátkodobém zatížení
- $M_j$ ... jmenovitý krouticí moment
- $M_d$ ... krouticí moment při doporučeném dlouhodobém trvalém zatížení
- $M_k$ ... krouticí moment při maximálním krátkodobém zatížení
- $r_s$ ... poloměr špulky

Dvířka o hmotnosti 350 g představují mírně vyšší zátěž, než je doporučené trvalé zatížení, tudíž lze očekávat pokles otáček motoru na 15–17 ot./min. Počítá se i s rezervou pro případ mírného drhnutí dvířek v drážkách. Nízkootáčkový motor spolu s menším vnějším průměrem špulky byl zvolen pro zvýšení síly motoru a snížení rizika přetrhnutí lanka nebo vykolejení dvířek.

<br>

Otvor pro mosaznou závitovou vložku má průměr 8 mm a v posledních 6,5 mm směrem ke hřídeli se zužuje na 6,8 mm. Vložka se do otvoru zavede pomocí šroubu M5x16 mm; jakmile narazí na zúženou část otvoru, hlava šroubu se nahřeje mikropájkou, plast se v místě zúžení roztaví a umožní zalisování vložky. Po odejmutí pájky plast opět ztuhne a vložku pevně ukotví.

Vedlejší část systému tvoří spádovaná snášková hnízda s košíkem, orientovaná příčně ke stěně. Celá konstrukce musí být od stěny vzdálena natolik, aby se jí nikde nedotýkala a zároveň za ní zůstal prostor pro vedení kabelu. Návrh je koncipován tak, aby se do prostoru s tenzometrem nemohli dostat ani ti nejmenší hlodavci — rozměr základové desky a výška lišt jsou klíčové.

Pod hnízda je vruty (na vyšší straně hnízda přes dřevěné kvantlíky) připevněna voděodolná OSB 3 deska o rozměrech 37 × 28 cm a tloušťce 12 mm. Další deska (47 × 28 cm, stejná tloušťka) tvoří základovou desku a je připevněna k podlaze kurníku; třetí deska stejné tloušťky, o rozměrech 40 × 50 cm, slouží jako zadní stěna. Řezné hrany desek jsou natřeny lakem. Mezi horní a spodní deskou je u stěny umístěn tenzometr o tloušťce 12,7 mm, orientovaný kratší stranou s vodiči směrem ke stěně. Tenzometr váží s přesností 2 g, což pro vejce o hmotnosti 50–70 g plně postačuje, a je dimenzován na zatížení 20 kg — maximální předpokládané zatížení (dvě desky, hnízdo, dvě slepice a deset vajec) přitom činí přibližně 10 kg. Volný i pevný konec tenzometru je upevněn dvěma zápustnými imbusovými šrouby M5x25 mm z nerezové oceli A2, procházejícími vážicí, respektive základovou deskou skrz otvory o průměru 4,5 mm a zapuštěnými do záhlubení o průměru 10 mm a hloubce 3 mm; hlava šroubu je u vážicí desky zalita akrylovým tmelem. Mezi deskami a závity tenzometru jsou umístěny distanční matice M6x4 mm z nerezové oceli A2.

Optická závora není pro počítání vajec v kurníku vhodná mimo jiné kvůli prachu, peří, podestýlce a zvědavým slepicím, jejichž přítomnost by mohla přerušit laserový paprsek a být chybně vyhodnocena jako propadnuté vejce. Z tohoto důvodu byl pro detekci vajec zvolen tenzometr.

Ze zbytku OSB desky jsou vyrobeny ochranné lišty, přišroubované zespodu (mírně zapuštěné) po bocích základové desky. Lišty jsou vysoké 21,5 mm, protože vzdálenost mezi deskami činí 20,7 mm a celá horní konstrukce musí být podepřena pouze tenzometrem — zároveň musí zůstat zachována vůle alespoň 3 mm. Do zadní lišty je vyvrtán otvor, kterým prochází již prodloužený kabel od tenzometru; kabel nesmí být mechanicky namáhán tahem. Kabel dále vede vzhůru po stěně do krabičky Kx, odkud je z boku vyveden datový kabel, vedoucí vysoko po stěně až do krabičky K. Uprostřed konstrukce, naproti košíku, je vytvořen stavitelný doraz pomocí zápustného imbusového šroubu M5x30 mm z nerezové oceli A2, procházejícího spodní deskou skrz otvor o průměru 4,5 mm a zapuštěného do záhlubení o průměru 10 mm a hloubce 6 mm. Doraz tvoří mosazná kloboučková matice M5 (délka 10 mm, délka závitu 7,5 mm), zvolená kvůli omezení ulpívání nečistot. Optimální vůle dorazu je 0,8 mm, což odpovídá jedné otáčce šroubu M5 nebo přibližně tloušťce běžné platební karty.

### 2) Řízení

Hlavní řídicí jednotkou systému je mikrořadič LoRa-E5 mini (M) se STM32WLE5JC a integrovaným LoRa modulem, komunikujícím přes LoRaWAN stack. Technologie LoRaWAN umožňuje na rozdíl od Wi-Fi komunikaci na velké vzdálenosti při nízké spotřebě energie a na rozdíl od NB-IoT trvalé řešení s dobrým pokrytím. U každého snáškového hnízda je umístěn úsporný mikrořadič STM32 NUCLEO-L031K6 (Mx); vlastní řadič v každém hnízdě zkracuje citlivé analogové vedení od tenzometru a usnadňuje přidání dalších hnízd. K programování slouží programátor ST-Link V2. Před programováním je potřeba programátor připojit k dané desce klasickými kabely DuPont — stačí propojit piny 3V3, SWCLK, SWDIO, GND a nRST. U finální verze jsou desky osazeny v paticích (dutinkových lištách).

Firmware je vyvíjen v prostředí Visual Studio Code s rozšířením STM32CubeIDE a využívá knihovny HAL. U LoRa-E5 mini je potřeba nejprve odstranit tovární AT firmware. Součástí firmwaru hlavního mikrořadiče jsou astronomické hodiny, jež pomocí RTC obvodu počítají čas východu a západu slunce; podle těchto údajů se pak automaticky otevírají a zavírají dvířka kurníku. Z kalendáře dokáže řadič určit i roční období. Prostý časovač nebyl zvolen kvůli proměnlivé délce dne a světelný senzor byl zavržen, protože by mohl vyvolat chybné sepnutí motoru dvířek při zatažené obloze (déšť, bouřka) nebo vlivem pouličního osvětlení či světlometů automobilů.

Hlavní mikrořadič se společně s nezbytnými částmi systému probouzí ráno při východu slunce a večer hodinu po západu slunce kvůli otevření a zavření dvířek. Dvířka se zavírají až hodinu po západu slunce, aby slepice měly dost času zajít dovnitř. Pokud je tento úkon odložen, je zajištěno, aby se nekřížil s žádnou jinou činností. Dále se probouzí každých 10 minut, aby zkontroloval stav solárního panelu a akumulátoru. Nakonec se spolu s hnízdovými mikrořadiči a dalšími potřebnými částmi systému probouzí každou hodinu a postupně u všech hnízd aktualizuje počet vajec, potom se hned provede kontrola solárního panelu a akumulátoru. Probouzení zajišťuje utility timer. Po každé události následuje komunikace.

LoRaWAN rádio může vysílat teprve po vypnutí všech ostatních systémů, a to kvůli jeho vyššímu odběru proudu a ochraně proti rušení. Po každém vysílání má možnost přijímat data, což umožňuje manuální ovládání. Externí RF switch je ovládaný piny PA4 a PA5; pro vysílání je potřeba nastavit PA4 = 0 a PA5 = 1 a pro příjem PA4 = 1 a PA5 = 0. Parametry komunikace jsou: Spreading Factor SF9, vysílací výkon 12 dBm, šířka pásma 125 kHz, kódovací poměr 4/5, LoRaWAN Class A (nejúspornější třída) — primární příjmové okno RX1 a záložní okno RX2. V domě je umístěna LoRaWAN gateway (zapůjčená ze školy), která přijatá data předává do cloudu (TTN).

Síť TTN povoluje jednomu zařízení 30 s vysílání a 10 downlinků za 24 h. Při SF9 odpovídá 120 stavovým a 24 úplným zprávám denně při pěti hnízdech přibližně 24 s vysílání, při SF10 by to bylo už 48 s. Počet hnízd na to má jen malý vliv, protože se týká pouze 24 úplných zpráv — i při 15 hnízdech to je při SF9 asi 25 s. Server pošle nejvýše 7 zpráv s příkazy za 24 h, protože dva downlinky denně spotřebuje synchronizace času a jeden zůstává jako rezerva. Čekající příkazy slučuje do jedné zprávy, kromě vynulování a kalibrace různých hnízd, ty jsou příliš dlouhé.

Raspberry Pi 3 Model B+ s vlastním serverem v Node.js odebírá data z TTN přes MQTT, ukládá je do databáze SQLite a přes WebSocket je hned zobrazuje na webové stránce; příkazy do kurníku putují opačně. Vlastní server byl zvolen místo hotových IoT platforem, aby data zůstala u uživatele a provoz nevyžadoval předplatné. Server běží v kontejneru Docker a mimo domácí síť je dostupný jen přes VPN Tailscale, takže do internetu není otevřený žádný port. Stránku lze přidat na plochu telefonu.

Data jsou z kurníku odesílána ve dvou a více bajtech. První bajt nese 7 bitů s napětím solárního panelu (rozsah 0–12,5 V, krok 100 mV + indikace poruchy) a 1 bit pro indikaci zapnutí/vypnutí kritického režimu. Druhý bajt obsahuje 6 bitů pro napětí akumulátoru (5–8 V, krok 50 mV + indikace poruchy) a 2 bity pro stav dvířek (otevřeno/zavřeno/porucha). Další bajty jsou po čtyřech bitech alokovány pro počet vajec v jednotlivých snáškových hnízdech; hodnota 0–10 udává počet vajec, 11 kvočnu, 12 nezkalibrovanou váhu, 13 váhu, která ještě nebyla ani vynulovaná, 14 poruchu váhy a 15 hnízdo, které neodpovídá. Po kontrole stavu hnízd a po vynulování nebo kalibraci váhy se odešlou všechny bajty, kdykoliv jindy pouze první dva. Nepodaří-li se taková zpráva odeslat, například protože se kurník po resetu ještě nepřipojil k síti, pošlou se všechny bajty s nejbližší další zprávou.

Příjem dat (manuální ovládání) následuje vždy po skončení vysílání, tedy maximálně co 10 minut, a využívá pět nebo více bajtů. V prvním bajtu bit 0 zapne automatiku, bit 1 ji vypne, bit 2 otevře dvířka, bit 3 je zavře, bit 4 dvířka zablokuje (uvede do poruchy) a bit 5 je odblokuje. Bit 6 označuje rozšířený příkaz, za kterým následuje pořadové číslo (1 B) a čas zařazení (3 B), podle kterých kurník ignoruje opakované a více než 30 minut staré příkazy; server ho posílá vždy. Za nimi připadají na každé snáškové hnízdo dva bity, čtyři hnízda na bajt, hnízdo 1 v bitech 0 a 1: kombinace 01 váhu hnízda vynuluje a 10 ji zkalibruje. Nastavení obou bitů jedné dvojice se ignoruje, stejně jako nulová dvojice — v obou případech zůstává daná vlastnost beze změny. Server posílá příkazy jako potvrzované a modem jejich příjem potvrdí do několika sekund, buď zprávou s novým stavem, nebo krátkou zprávou bez dat. Zapnutí či vypnutí systému a poruchu dvířek si hlavní řadič pamatuje v záložním registru RTC i v paměti flash, takže platí i po resetu nebo odpojení akumulátoru.

Kalibrace tenzometrů probíhá vůči etalonu o hmotnosti 1 kg a oba její kroky se spouštějí z webové stránky právě tímto manuálním ovládáním. S prázdným hnízdem se nejprve vynulováním uloží referenční nulová hodnota, poté se s etalonem uprostřed hnízda kalibrací spočítá převodní konstanta (gramy na jeden dílek převodníku); obojí si hnízdový řadič uloží do paměti EEPROM. Vynulování i kalibrace proběhnou ihned po přijetí, a to jen u vybraných hnízd; ostatní hnízda se přitom neměří a po dokončení se odešlou všechny bajty, takže stránka hned ukáže výsledek.

Komunikaci mezi hlavní řídicí jednotkou (master) a hnízdovými řídicími jednotkami (slave), propojenými sériově přes sběrnici RS485 v topologii daisy chain, zajišťuje periferie LPUART (Low-Power UART), která nevyžaduje hodinový signál a vyznačuje se nízkou spotřebou energie. RS485 byla zvolena, protože propojí jedním párem vodičů více jednotek. Topologie daisy chain vystačí s jedním kabelem vedeným od krabičky ke krabičce; hvězda by potřebovala samostatný kabel ke každé krabičce a sběrnici RS485 nesvědčí kvůli odrazům na odbočkách. Sběrnice je pro potlačení odrazů na obou koncích zakončena terminačním rezistorem 120 Ω: na hlavní desce trvale, na hnízdové desce přes pájecí propojku JP1 (TERM), která se propojí jen na posledním hnízdě. Přenosová rychlost je 9600 Bd. Na aplikační vrstvě slouží tradiční a jednoduchý protokol Modbus RTU. Ten vytváří datový rámec obsahující adresu jednotky slave, přenášená data a kontrolní součet CRC pro detekci chyb při přenosu. Hardware LPUART v mikrořadiči následně převádí jednotlivé bajty na sériový datový tok, doplňuje start a stop bity a zajišťuje jejich přenos po sběrnici; na straně přijímače probíhá opačný proces. Během komunikace s hnízdy je na pinu LPUART RX zapnutý interní pull-up, protože SN65HVD72 má při vysílání výstup R ve vysoké impedanci; spotřeba je zanedbatelná.

Hnízdové řadiče mají adresy 1 až N podle pořadí v řetězci (nastavují se 4bitovým DIP přepínačem) a hlavní řadič je obsluhuje jeden po druhém. Nejprve připojí napájení, potom funkcí 0x10 zapíše do registrů 0 a 1 příkaz a jeho parametr: 1 = změřit (parametrem je dnešní datum, aby hnízdový řadič kontroloval drift nanejvýš jednou denně), 2 = vynulovat, 3 = zkalibrovat (parametrem je hmotnost etalonu v gramech) a 4 = uvolnit sběrnici. Na odpověď čeká nejvýše 200 ms; nepřijde-li, zápis zopakuje, celkem nejvýše třikrát. Potom 3,7 s mlčí, aby hnízdový řadič mohl v klidu ustálit HX711 a odebrat 32 vzorků, a následně se ho každých 250 ms, nejdéle však 10 s, ptá na výsledek, což pokryje i kontrolu driftu. Funkcí 0x03 přitom čte registry 2 až 4: stav (0 = čeká, 1 = měří, 2 = hotovo), počet vajec a příznaky (bit 0 kvočna, bit 1 nezkalibrovaná váha, bit 2 porucha váhy, bit 3 nevynulovaná váha). Obsluha jednoho hnízda tak trvá obvykle asi 4 s, nejdéle 15 s. Po příkazu „uvolnit“ vypne hnízdový řadič místní SN65HVD72 a HX711, připojí napájení další krabičky a přejde do režimu Stop bez RTC; po obsloužení všech hnízd odpojí hlavní řadič napájení celé větve. Neozve-li se některé hnízdo, nedostanou napájení ani hnízda za ním. Nepřijde-li hnízdovému řadiči 30 s žádný dotaz, přejde do režimu Stop sám, ale napájení další krabičky nepřipojí.

<br>

**Stavový automat pro algoritmus detekce snesených vajec**

- Probuzení mikrořadičů a připojení napájení k potřebným částem systému
- Čekání 500 ms na dokončení inicializace
- Odebrání 32 vzorků rychlostí 10 SPS (3,2 s)
- Výpočet mediánu
- Výběr 16 vzorků s nejmenší odchylkou od mediánu
- Výpočet aritmetického průměru, aktuální hmotnosti (odečet referenční nulové hodnoty) a směrodatné odchylky
- Pokud hmotnost překročí 1,25 kg, v hnízdě je slepice a měření se zahodí; po třech a více takových po sobě jdoucích měřeních je v GUI hnízdo znázorněno jako obsazené — kvočna
- Pokud směrodatná odchylka překročí 5 g (pohyb slepice, vibrace), měření se zahodí
- Je-li měření stabilní, aktuální hmotnost se porovná s uloženou hodnotou
- Leží-li hmotnost v rozmezí ±25 g, hnízdo je prázdné a počet vajec se vynuluje; nanejvýš jednou denně navíc proběhne kontrola driftu — jsou-li i dvě další měření stabilní a v tomto rozmezí, referenční nulová hodnota se nastaví na průměr všech tří
- Přibude-li alespoň 30 g (polovina vejce), rozdíl se vydělí hmotností vejce (60 g), zaokrouhlí na celá vejce a přičte k počtu vajec; počítá se po přírůstcích, takže se rozdíly ve velikosti vajec nesčítají
- Ubude-li alespoň 30 g, odečte se tolik vajec, kolik odpovídá průměrné hmotnosti vajec v hnízdě
- Menší změny od 10 g (podestýlka, trus) jen posunou uloženou hodnotu, aby se postupně nenasčítaly do falešného vejce
- Při 10 a více vejcích je košík v GUI zobrazen jako plný; víc vajec se do zprávy nevejde
- Odeslání informace o počtu vajec v jednotlivých hnízdech
- Uspání mikrořadičů a odpojení napájení od používaných částí systému

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Flowcharts/egg_detection_flowchart_white.png" width="800px">
  <source media="(prefers-color-scheme: light)" srcset="Flowcharts/egg_detection_flowchart_black.png" width="800px">
  <img alt="egg_detection_flowchart" src="Flowcharts/egg_detection_flowchart_black.png" width="800px">
</picture>

<br><br>

K solárnímu panelu je připojen vysokoimpedanční napěťový dělič tvořený metalizovanými rezistory 1 MΩ a 330 kΩ s tolerancí 1 %, přičemž paralelně k rezistoru R2 (330 kΩ) je zapojen keramický kondenzátor 100 nF / 50 V. Ten slouží jako zásobárna energie: interní vzorkovací kondenzátor uvnitř M se nabíjí přes vysokou výstupní impedanci děliče, a bez tohoto kondenzátoru by se proto nabíjel příliš pomalu na spolehlivé vzorkování; ze stejného důvodu byl pro odebrání vzorku zvolen nejvyšší možný počet cyklů hodin ADC (160,5). Dělič slouží k monitorování napětí panelu; napětí se do M přivádí přes ADC pin v analogovém režimu, pro zvýšení přesnosti se provádí kalibrace a výsledkem je aritmetický průměr 16 vzorků s 12bitovým rozlišením. Vysoká impedance děliče a mizivý svodový proud do M zajišťují zanedbatelný vliv na pracovní bod a účinnost panelu. Modul proudového a napěťového senzoru INA226 s nízkou spotřebou je v krabičce K zapojen mezi akumulátor a vstup Vin pro napájení motoru přes H-můstek; jednou z jeho funkcí je s 16bitovým rozlišením a průměrováním 64 vzorků (1,1 ms/vzorek) monitorovat napětí akumulátoru.

<br>

**Napěťový rozsah děliče**

$$
U_{r} = U_{max} \cdot \frac{R_2}{R_1 + R_2} = 11\ \text{V} \cdot \frac{330\ \text{k}\Omega}{1\ \text{M}\Omega + 330\ \text{k}\Omega} = \mathbf{2,73\ \text{V} < 3,3\ \text{V}}
$$

kde:
- $U_r$ ... maximální napětí na řadiči
- $U_{max}$ ... maximální napětí panelu
- $R_1$ ... první rezistor děliče
- $R_2$ ... druhý rezistor děliče

I při maximálním napětí na solárním panelu nepřesahuje napětí na ADC pinu napájecí napětí M. Napětí na ADC pinu se tudíž pohybuje v bezpečných mezích pro M.

<br>

Na základě údajů z napěťového senzoru a napěťového děliče vyhodnocuje M přes sběrnici I²C, respektive přes ADC pin, stav akumulátoru a solárního panelu. Dostane-li se napětí akumulátoru nad limitní hodnotu (v létě 7,2 V, na jaře a na podzim 7,3 V, v zimě 7,5 V), M panel odpojí. Limitní hodnota není konstantní, protože při nízkých teplotách roste vnitřní odpor akumulátoru, který je potřeba před nabíjením překonat. Když panel nabíjí téměř nabitý akumulátor (méně než 0,5 V pod limitem), kontroluje M napětí každou minutu místo každých 10 minut, aby limit nepřekročil. Při vybití akumulátoru, kdy jeho napětí klesne pod kritickou hodnotu 6,15 V, přejde M do kritického režimu, ve kterém už jen kontroluje napětí panelu a akumulátoru a komunikuje s uživatelem. Kritická hodnota odpovídá podle napětí naprázdno AGM akumulátoru nabití 50 % a platí celý rok: hlubší vybíjení zkracuje životnost akumulátoru a při vybití na 50 % elektrolyt zamrzá až kolem −40 °C, takže vyšší zimní hodnota není potřeba. Panel M znovu připojí, až napětí akumulátoru měřené při odpojeném panelu klesne pod 6,5 V. Kritický režim skončí, když napětí akumulátoru stoupne nad kritickou hodnotu. Hodnota 6,5 V odpovídá napětí plně nabitého akumulátoru na začátku vybíjení. Během nedostatečného slunečního svitu nebo v noci, kdy je napětí panelu nižší než napětí akumulátoru snížené o 50 mV, musí M panel odpojit, aby nevznikl zpětný proud do panelu.

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Flowcharts/separator_flowchart_white.png" width="800px">
  <source media="(prefers-color-scheme: light)" srcset="Flowcharts/separator_flowchart_black.png" width="800px">
  <img alt="separator_flowchart" src="Flowcharts/separator_flowchart_black.png" width="800px">
</picture>

<br><br>

Další funkcí napěťového a proudového senzoru je s 16bitovým rozlišením a průměrováním 16 vzorků (2,2 ms/vzorek) neustále monitorovat napětí a proud při pohybu dvířek; z těchto dat se upravuje střída PWM a mezní proud motoru. Zvýšení proudu nad mezní hodnotu 450 mA (přímé řízení motoru) po dobu 150 ms signalizuje překážku v cestě (typicky slepici) nebo zaseknutí dvířek. V takovém případě M motor na 250 ms zastaví, pokusí se obrátit směr jeho otáčení a vrátit dvířka do původní polohy, poté se uspí a po 5 minutách pokus zopakuje. Nepomůže-li ani zpětný chod (max. 3 pokusy), systém odešle zprávu o poruše dvířek a až do pokynu uživatele s nimi nemanipuluje. Zpráva o poruše je odeslána také tehdy, když motor běží déle než 25 s (potřebná doba pro změnu stavu dvířek + rezerva) nebo když dvířka na začátku pohybu nejsou v krajní poloze. Krátkodobou proudovou špičku při rozběhu motoru, trvající asi 250 ms, je nutné ignorovat.

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Flowcharts/door_flowchart_white.png" width="800px">
  <source media="(prefers-color-scheme: light)" srcset="Flowcharts/door_flowchart_black.png" width="800px">
  <img alt="door_flowchart" src="Flowcharts/door_flowchart_black.png" width="800px">
</picture>

<br><br>

**Řízení motoru**

$$
R_b = \frac{U_{aku} - U_{m}}{I_{aku}} = \frac{x\ \text{V} - x\ \text{V}}{x\ \text{mA}} = x\ \Omega
$$

$$
duty = \frac{U_{m,p} + U_b + U_k}{U_{aku}} \cdot 100 = \frac{U_{m,p} + I_{aku} \cdot R_{b} + U_k}{U_{aku}} \cdot 100 = \frac{6\ \text{V} + x\ \text{mA} \cdot x\ \Omega + 0,4\ \text{V}}{x\ \text{V}} \cdot 100 = \mathbf{x\ \text{\\%}}
$$

$$
I_{m,pwm} = I_{m} \cdot \frac{U_{m,p} + U_b + U_k}{U_{aku}} = I_{m} \cdot \frac{U_{m,p} + I_{aku} \cdot R_{b} + U_k}{U_{aku}} = 450\ \text{mA} \cdot \frac{6\ \text{V} + x\ \text{mA} \cdot x\ \Omega + 0,4\ \text{V}}{x\ \text{V}} = \mathbf{x\ \text{mA}}
$$

kde:
- $R_{b}$ ... náhradní odpor pro H-můstek
- $U_{m}$ ... napětí na motoru při běhu a zátěži
- $duty$ ... střída PWM
- $I_{m,pwm}$ ... mezní proud při řízení pomocí PWM
- $I_{m}$ ... mezní proud při přímém řízení
- $U_{m,p}$ ... požadované napětí na motoru
- $U_b$ ... úbytek napětí na H-můstku
- $U_k$ ... kompenzační napětí
- $U_{aku}$ ... napětí akumulátoru při běhu a zátěži
- $I_{aku}$ ... proud na motoru při běhu a zátěži

Kompenzace přes náhradní odpor udržuje napětí na motoru typicky v rozmezí 200–400 mV od cílové hodnoty. Odchylku způsobuje hlavně závislost odporu MOSFETů na proudu a teplotě a to, že jde jen o zjednodušený model úbytků na můstku a kabeláži. Pokud je napětí akumulátoru větší než 6,3 V (akumulátor nabitý asi na 75 % a více), je napětí na motoru téměř vždy větší než 6 V.

<br>

Časovou základnu hlavního mikrořadiče tvoří obvod RTC taktovaný krystalem LSE 32,768 kHz v binárním režimu. Jeho 32bitový čítač tiká rychlostí 1024 tiků za sekundu i v režimu Stop2 a slouží zároveň jako HAL_GetTick (SysTick se nepoužívá). Nad ním běží utility timer: všechny softwarové časovače (dvířka, hnízda, baterie, LoRaWAN) obsluhuje jediný alarm RTC, nastavený vždy na nejbližší z nich. Čas se uchovává jako unixové sekundy v UTC. Místní datum, čas a pásmo (SEČ/SELČ, přechod poslední neděli v březnu a v říjnu v 01:00 UTC) se dopočítávají až při dotazu. Přesný čas dodává síť LoRaWAN příkazem DeviceTimeReq, a to hned po připojení k síti a potom zhruba každých 12 hodin. Drift krystalu za tu dobu dělá nejvýš asi 3 s. Každou hodinu se referenční čas uloží do záložních registrů RTC, takže po resetu mikrořadiče čas plynule pokračuje. Po úplné ztrátě napájení se až do synchronizace použije náhradní čas a systém ho vede jako neplatný.

Většinu dne je hlavní mikrořadič v režimu Stop2 s RTC. Tento režim se vyznačuje velmi nízkou spotřebou a na rozdíl od režimu Standby s RTC dokáže mimo jiné udržet logické úrovně a nastavení pinů. Řadič je taktován přesným externím krystalem LSE 32 kHz, umístěným na LoRa-E5 mini. Jakmile ale RTC signalizuje, že je čas na práci, řadič se přepne do režimu LP Run (Low-Power Run). V tomto režimu je taktován úsporným interním oscilátorem MSI na 2 MHz — nejnižší kmitočet, při kterém sběrnice I²C k senzoru INA226 ještě funguje. Pro složitý výpočet astronomických hodin řadič volí strategii Race-to-Sleep. Ta spočívá v přepnutí do méně úsporného, ale rychlejšího režimu Run (HSE, 48 MHz) po velmi krátkou dobu. Během přenosu dat je rádio automaticky taktováno přesným externím krystalem HSE na 32 MHz a po skončení přenosu se uspí. Kvůli nízké taktovací frekvenci je potřeba zvýšit dobu probuzení rádia (radio wakeup time) na 5 ms. V režimu LP Run je potřeba snížit napětí interního regulátoru na Scale 2. Tento řadič využívá úsporný napájecí režim SMPS.

Hnízdové mikrořadiče nejsou po většinu dne napájeny; potřebné informace si ukládají do paměti EEPROM. Po připojení napájení se daný řadič inicializuje na výchozím kmitočtu MSI 2 MHz, aby stihl vyhrazený čas, po prvním příkazu se přepne do režimu LP Run (MSI, 131 kHz) a ihned po vykonání úkonu se vrátí do režimu Stop bez RTC — zanedbatelná spotřeba. Do paměti EEPROM v režimu LP Run zapisovat nelze, proto řadič na dobu zápisu krátce zapne hlavní regulátor. Řadiče jsou postupně úkolovány pomocí sběrnice RS485 přes hlavní mikrořadič, proto nepotřebují vlastní RTC. Napětí interního regulátoru je možno kvůli nízké taktovací frekvenci trvale snížit (Voltage Scale 2). Pro inicializaci hnízdových řadičů je vyhrazen zanedbatelný čas 10 ms.

Po připojení napájení VCC k jednotlivým částem systému nebo po jejich probuzení je nutné počkat na jejich ustálení. Obvod INA226 se probudí okamžitě a získání hodnoty trvá při měření napětí s průměrováním 64 vzorků (1,1 ms/vzorek) přibližně 80 ms, při měření proudu s průměrováním 16 vzorků (2,2 ms/vzorek) přibližně 40 ms. Obvod DRV8838 potřebuje pro probuzení 100 µs. U obvodu SN65HVD72 je po připojení napájení potřeba čekat 100 µs kvůli náběhu obvodu a nabití blokovacího kondenzátoru 100 nF mezi VCC a GND; u obvodu HX711 přibližně 500 ms, tedy dobu ustálení analogové části převodníku a dokončení prvního převodu. Po této době již lze z převodníku odečítat stabilní hodnoty; při zvoleném režimu 10 SPS trvá jedna konverze přibližně 100 ms.

Před odpojením napájení VCC od jednotlivých částí systému, před jejich uspáním nebo při jejich nepoužívání je kvůli snížení spotřeby a svodových proudů nutné vypnout periferie (UART, ADC, I²C) i jejich hodinový signál, který plýtvá energií, i když periferie právě nic nepřenáší. Po odpojení VCC je nutné všechny nepoužívané piny, včetně těch pro právě vypnuté periferie, přepnout do analogového režimu bez pull rezistoru (DIV, SCL, SDA, SCK, DT, PH, EN, DI, DE, RO, /RE). Stejný postup se používá i u pinů pro koncové spínače: jakmile dvířka dosáhnou koncové polohy, tyto piny se přepnou do analogového režimu bez pull rezistorů, čímž se eliminuje jejich klidový odběr. Řídicí piny všech tranzistorových spínačů musí být nastaveny do digitálního režimu, aby se předešlo zvýšení odběru proudu.

Kvůli nízkopříkonové povaze systému je nutné u mikrořadiče LoRa-E5 mini odpájet zelenou User LED diodu, TX LED diodu, RX LED diodu, Schottkyho diodu a lineární LDO regulátor. U hnízdových mikrořadičů je nutné odpájet červenou Power LED diodu, zelenou User LED diodu, komunikační dvoubarevnou LED diodu a pájecí můstky SB2, SB3, SB9, SB14 a SB15 (LED diody, lineární LDO regulátor a interní programátor). Zvláštní pozornost je u obou mikrořadičů třeba věnovat plovoucím pinům — nepoužívané piny musí být vždy v analogovém režimu bez pull rezistoru (po vývoji i debug piny SWDIO a SWCLK). Nakonec je u LoRa-E5 mini potřeba, pokud se rádio nepoužívá, nastavit externí RF switch (piny PA4 a PA5) na logickou nulu a vypnout TCXO; u hnízdových mikrořadičů je pak potřeba v power registrech (PWR) zapnout ultra low power režim (bit ULP) a vypnout fast wakeup (bit FWU).

### 3) Elektronika

Prototyp je sestaven z modulů umístěných na nepájivém poli pomocí kolíkových lišt. Finální verze obsahuje jednu hlavní desku plošných spojů a několik (v tomto případě dvě, obecně například pět) vedlejších desek pro jednotlivá snášková hnízda. Na všech deskách jsou moduly nahrazeny čipy a nezbytnými externími SMD součástkami.

Celý systém lze vypnout hlavním vypínačem — dvoupólovým kolébkovým spínačem, jehož jeden pól je zařazen sériově v kladném vodiči akumulátoru a druhý v kladném vodiči solárního panelu, vždy před svorkovnicí. Vypínač slouží k bezpečné manipulaci se systémem (výměna akumulátoru, úpravy kabeláže, přeprava) bez nutnosti rozpojovat svorkovnici. Druhý pól je potřeba proto, že při vypnutí během dne se sepnutým odpojovačem by panel přes odpojovač dál napájel systém, dokud by ho M při nejbližším měření (nejpozději do 10 minut) neodpojil, a na napájecí větev by se dostalo napětí panelu naprázdno, které v mrazu přesahuje 12 V (mezní napětí driveru DRV8838). Datasheet udává pouze střídavé jmenovité hodnoty; proud v obvodu (špičky do 550 mA, nabíjecí proud nejvýše 1,2 A) je ale vůči 6 A velmi malý.

Za akumulátorem je do napájecí větve zařazena vratná polymerová pojistka (PTC) 1812 s přídržným proudem 2 A a vypínacím 3,5 A. Po odstranění poruchy a vychladnutí se sama obnoví, takže ji není potřeba měnit. Tato hodnota poskytuje dostatečnou rezervu vůči běžnému provoznímu odběru systému, který při pohybu dvířek dosahuje pouhých 250 mA, a pojistka snese i krátkodobé proudové špičky do 550 mA při rozběhu nebo zaseknutí motoru. Zároveň je však tato hodnota dostatečně nízká na to, aby pojistka při poruchovém stavu (zkrat na desce plošných spojů nebo zkrat vinutí motoru) spolehlivě omezila proud dříve, než by proud mohl cokoliv poškodit.

Proti přepólování akumulátoru chrání P-MOS tranzistor AO3407A zařazený za pojistkou do kladné napájecí větve: jeho drain je připojen ke straně akumulátoru, source k napájecí větvi systému a gate přímo na zem. Při správné polaritě nejprve vede parazitní dioda tranzistoru, napětí source se tím přiblíží napětí akumulátoru, napětí gate-source dosáhne přibližně −6 V a tranzistor se plně otevře. Při přepólování je napětí gate-source nulové, tranzistor zůstává zavřený a jeho parazitní dioda je v závěrném směru, takže do obvodu neprojde žádný proud. Oproti sériové ochranné diodě, která by znamenala trvalý úbytek několika desetin voltu a zbytečnou ztrátu energie v celé napájecí větvi, je toto řešení prakticky bezeztrátové. Solární panel má přepěťovou ochranu ve formě MOSFET odpojovače, který jej k akumulátoru nepřipojí, pokud je jeho napětí menší než to na akumulátoru, respektive záporné.

Samostatná přepěťová ochrana není do systému zařazena. Napětí akumulátoru je již průběžně softwarově hlídáno hlavním mikrořadičem, který při překročení bezpečné meze odpojuje solární panel pomocí MOSFET odpojovače, a napětí panelu je navíc přirozeně omezeno jeho konstrukčními parametry (naprázdno nepřekračuje bezpečnou hodnotu pro napájecí obvody); dedikovaná přepěťová ochrana by tak měla jen marginální přínos za cenu vyšší klidové spotřeby a složitosti obvodu.

MOSFET odpojovač je tvořen dvěma P-MOS tranzistory AO3407A zapojenými back-to-back (source proti sobě). Toto zapojení umožňuje úplné odpojení kladného napájecího napětí při zachování společné země celého systému. Parazitní diody obou P-MOS tranzistorů vedou směrem ke společnému source, jsou tedy orientovány proti sobě a rozepnutý odpojovač nepropustí proud ani jedním směrem — zamezuje jak zpětnému toku proudu z akumulátoru do panelu, tak dalšímu nabíjení akumulátoru po jeho odpojení. Tyto tranzistory řídí M přes budicí logic-level N-MOS tranzistor BSS138 (sepnutí odpojovače probíhá nastavením logické jedničky na gate N-MOS), protože napětí 3,3 V z GPIO pinu by při napětí panelu a akumulátoru 6-11 V nestačilo k jejich rozepnutí. Za M je sériově zapojen 220 Ω rezistor pro ochranu GPIO pinu před krátkodobou proudovou špičkou při nabíjení/vybíjení kapacity gate. Mezi gate a společnou zem N-MOS tranzistoru je paralelně zapojen 470 kΩ pull-down rezistor zabraňující vzniku nedefinovaného logického stavu nebo falešnému sepnutí. Drain N-MOS tranzistoru je připojen na gate obou P-MOS tranzistorů, které jsou přes 100 kΩ pull-up rezistor spojeny se společným source. Source N-MOS tranzistoru je připojen ke společné zemi. Při rozepnutém N-MOS tranzistoru je proto napětí U<sub>GS</sub> obou P-MOS tranzistorů nulové bez ohledu na to, zda je vyšší napětí panelu, nebo akumulátoru, a oba tranzistory zůstávají zavřené. Společný source se přitom přes parazitní diodu tranzistoru na straně s vyšším napětím nabije na toto napětí snížené o úbytek diody (v noci tedy přibližně na 6 V); proud však dál neteče, protože druhá dioda je v závěrném směru. Při sepnutém N-MOS tranzistoru je gate obou P-MOS tranzistorů stažen k zemi a napětí U<sub>GS</sub> přibližně odpovídá záporné hodnotě napětí akumulátoru, je tedy vždy nižší než −4,5 V. Z toho vyplývá, že R<sub>DSon</sub> každého z nich je maximálně 78 mΩ. Na N-MOS tranzistoru je napětí U<sub>GS</sub> při sepnutí vždy vyšší než 2,5 V — R<sub>DSon</sub> je maximálně 6 Ω. Jelikož jsou tranzistory typu SMD, je pro prototyp potřeba SMD adaptér SOT23 a kolíkové lišty. Co nejblíže za MOSFET odpojovačem jsou v krabičce K paralelně mezi výstupní napájecí větev a společnou zem zapojeny dva kondenzátory: elektrolytický 47 µF / 25 V jako zásobárna energie a blokovací keramický 100 nF / 50 V.

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Schematics/separator_schematic_white.png">
  <source media="(prefers-color-scheme: light)" srcset="Schematics/separator_schematic_black.png">
  <img alt="separator_schematic" src="Schematics/separator_schematic_black.png">
</picture>

<br><br>

**Ověření funkce MOSFET odpojovače**

$$
U_{G,P} = U_{S,max} \cdot \frac{R_{DSon}}{R_{pullup} + R_{DSon}} = 11\ \text{V} \cdot \frac{6\ \Omega}{100\ \text{k}\Omega + 6\ \Omega} = \mathbf{660\ \text{µV} \approx 0\ \text{V}}
$$

$$
U_{GS,P} = U_{G,P} - U_S \approx -U_{aku} \le -U_{aku,min} = \mathbf{-4,8\ \text{V} < -4,5\ \text{V}}
$$

$$
U_{G,N} = I_{leak} \cdot R_{pulldown} = 100\ \text{nA} \cdot 470\ \text{k}\Omega = \mathbf{47\ \text{mV} < 0,8\ \text{V}}
$$

$$
U_{G,N} = U_r \cdot \frac{R_{pulldown}}{R_G + R_{pulldown}} = 3,3\ \text{V} \cdot \frac{470\ \text{k}\Omega}{220\ \Omega + 470\ \text{k}\Omega} = \mathbf{3,29\ \text{V}}
$$

kde:
- $U_{G,P}$ ... napětí na gate P-MOS tranzistorů při sepnutém N-MOS tranzistoru
- $U_{S,max}$ ... maximální napětí společného source (napětí panelu naprázdno)
- $R_{DSon}$ ... vnitřní odpor sepnutého N-MOS tranzistoru
- $R_{pullup}$ ... pull-up rezistor pro P-MOS tranzistory
- $U_{GS,P}$ ... napětí mezi gate a source P-MOS tranzistorů při sepnutém odpojovači
- $U_S$ ... napětí společného source
- $U_{aku}$ ... napětí akumulátoru
- $U_{aku,min}$ ... minimální napětí akumulátoru
- $U_{G,N}$ ... napětí na gate N-MOS tranzistoru
- $I_{leak}$ ... svodový proud tekoucí přes gate
- $U_r$ ... napětí řadiče
- $R_{pulldown}$ ... pull-down rezistor pro N-MOS tranzistor
- $R_G$ ... ochranný rezistor

I při větším R<sub>DSon</sub> dokáže spínač s N-MOS tranzistorem spolehlivě stáhnout gate P-MOS tranzistorů k zemi a tím je otevřít; napětí U<sub>GS</sub> při sepnutí (−4,8 V a méně) přitom s velkou rezervou překračuje jejich prahové napětí −1,4 až −2,4 V. Slabší pull-down rezistor dokáže i navzdory svodovému proudu gate udržet spínač s N-MOS tranzistorem rozepnutý; U<sub>th</sub> je u N-MOS tranzistoru 0,8–1,5 V. Pokles napětí na gate N-MOS tranzistoru způsobený ochranným rezistorem je při jeho spínání zanedbatelný.

<br>

Pro dosažení nízké klidové spotřeby je větev zodpovědná za kontrolu vajec napájena přes tranzistorové spínače a senzor INA226 využívá režim shutdown stejně jako driver DRV8838 (z modulu Pololu je nutné odpájet nSLEEP pull-up rezistor) — většina elektroniky totiž pracuje jen krátkodobě, při měření, komunikaci nebo pohybu dvířek, a trvalé napájení všech obvodů by zbytečně odebíralo energii z akumulátoru. Přes hlavní z těchto spínačů řídí M napájení hlavního SN65HVD72 a zároveň všech krabiček Kx (rozepnutí logickou jedničkou). V každé krabičce Kx jsou pak dva další spínače: první, ve výchozím stavu sepnutý (logická nula na gate), přes Mx napájí místní SN65HVD72 a HX711; druhý, ve výchozím stavu rozepnutý (logická jednička na gate), řídí napájení další krabičky Kx v řadě. Každý z těchto spínačů tvoří pouze jeden přímo řízený P-MOS tranzistor AO3401A, jehož source je připojen na lineární LDO regulátor. Za M je, ze stejného důvodu jako u MOSFET odpojovače, sériově zapojen 220 Ω rezistor a mezi gate tranzistoru a lineární LDO regulátor je zapojen 100 kΩ pull-up rezistor zabraňující vzniku nedefinovaného logického stavu nebo falešnému sepnutí. Ve výchozím stavu sepnuté spínače mají místo pull-up rezistoru pull-down o stejné hodnotě. Typ N-MOS (low-side spínání) nebyl zvolen, protože by u komponent v krabičkách Kx hrozilo uzemnění přes cesty, které k tomu nejsou určeny. Mezi source spínačů a společnou zem je připojen kondenzátor 1 µF / 50 V, který kryje proudový odběr při sepnutí a chrání sdílenou 3,3V větev před poklesem napětí.

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Schematics/peripheral_switches_schematic_white.png" width="800px">
  <source media="(prefers-color-scheme: light)" srcset="Schematics/peripheral_switches_schematic_black.png" width="800px">
  <img alt="peripheral_switches_schematic" src="Schematics/peripheral_switches_schematic_black.png" width="800px">
</picture>

<br><br>

**Funkce a parametry spínačů**

$$
U_G = U_{nap} \cdot \frac{R_G}{R_{pullup} + R_G} = 3,3\ \text{V} \cdot \frac{220\ \Omega}{100\ \text{k}\Omega + 220\ \Omega} = \mathbf{7,24\ \text{mV} \approx 0\ \text{V}}
$$

$$
I_{max} = I_T + 2 \cdot I_{SN,max} + I_{HX} + I_{Mx,max} = 33\ \text{mA} + 2 \cdot 0,95\ \text{mA} + 4,4\ \text{mA} + 37\ \text{µA} \approx \mathbf{40\ \text{mA}}
$$

$$
U_{ztr} = I_{max} \cdot R_{DSon} = 40\ \text{mA} \cdot 85\ \text{m}\Omega \approx \mathbf{3,4\ \text{mV}}
$$

$$
I_G = \frac{U_G - U_{plateau}}{R_G} = \frac{3,3\ \text{V} - 1,4\ \text{V}}{220\ \Omega} = \mathbf{8,64\ \text{mA}}
$$

$$
t_s = \frac{Q_G}{I_G} = \frac{9,4\ \text{nC}}{8,64\ \text{mA}} \approx \mathbf{1,5\ \text{µs}}
$$

$$
t_n = 5 \cdot \tau = 5 \cdot R_{DSon} \cdot C = 5 \cdot 85\ \text{m}\Omega \cdot 1\ \text{µF} \approx \mathbf{0,4\ \text{µs}}
$$

kde:
- $U_G$ ... napětí na gate
- $U_{nap}$ ... napájecí napětí
- $R_{pullup}$ ... pull-up rezistor
- $U_{ztr}$ ... maximální možný úbytek napětí na spínači
- $I_{max}$ ... maximální proud spínačem
- $I_T$ ... proud terminací RS485 při vysílání
- $I_{SN,max}$ ... maximální proud SN65HVD72
- $I_{HX}$ ... proud HX711 a tenzometru
- $I_{Mx,max}$ ... maximální proud Mx v režimu LP Run
- $I_G$ ... proud nabíjející gate
- $U_{plateau}$ ... Millerova plošina
- $R_G$ ... ochranný rezistor
- $t_s$ ... čas sepnutí a běžného rozepnutí
- $Q_G$ ... náboj gate
- $t_n$ ... čas nabití/vybití kondenzátoru
- $\tau$ ... časová konstanta
- $R_{DSon}$ ... maximální vnitřní odpor sepnutého tranzistoru
- $C$ ... kapacita kondenzátoru

I s ochranným rezistorem dokáže spínač spolehlivě stáhnout gate tranzistoru k zemi a tím ho otevřít. U spínačů s pull-down rezistorem platí, že pokles napětí na gate způsobený tímto rezistorem je při jejich rozpínání zanedbatelný. Spínače s pull-up i pull-down rezistorem mají stejný svodový proud gate jako dříve zmíněný spínač s N-MOS tranzistorem, ale silnější pull-down/pull-up rezistor; U<sub>th</sub> je −1,3 až −0,5 V — pull rezistory udržují spínače rozepnuté. Napětí U<sub>GS</sub> je vždy buď nižší než −2,5 V, nebo téměř nulové, tudíž R<sub>DSon</sub> je maximálně 85 mΩ (výrobce ho zaručuje už při U<sub>GS</sub> = −2,5 V). Nejvíce zatížený je spínač napájení větve: při kontrole hnízda jím teče proud terminace (když vysílá kterýkoliv převodník), odběr obou převodníků SN65HVD72 (M a Mx), HX711 s tenzometrem a Mx; proud Mx zkontrolovaných hnízd v režimu Stop je zanedbatelný. Spínače v krabičkách Kx vedou nejvýše o odběr jednoho převodníku méně. I nejvyšší možný úbytek napětí na spínači je tedy zanedbatelný. Náboj gate Q<sub>g</sub> je maximálně 7–9,4 nC. Běžná doba změny stavu tranzistoru, ke které byla přičtena rezerva kvůli odporu pinu a hradla (přibližně 25 Ω), je stejně jako doba nabití kondenzátoru zanedbatelná.

<br>

H-můstek Pololu DRV8838 s nízkou spotřebou pomocí PWM s frekvencí 20 kHz reguluje napětí na motoru (rozlišení 2 %), aby střední hodnota odpovídala 6 V bez ohledu na aktuální napětí akumulátoru. Tato frekvence byla zvolena s ohledem na tři podmínky. Vzhledem k časové konstantě vinutí motoru (u malých kartáčových motorů s převodovkou typicky v řádu stovek µs) je perioda PWM (50 µs) dostatečně krátká, aby proud vinutím zůstal v kontinuálním režimu a nestihl mezi jednotlivými pulzy poklesnout k nule — motor tak pracuje s vyhlazeným stejnosměrným napětím místo trhavých pulzů, což nezvyšuje jeho mechanické namáhání. Během jednoho měření napětí a proudu modulem INA226 (40 ms) proběhne při této frekvenci 800 period PWM, takže výsledek zůstává spolehlivě zprůměrován nezávisle na tom, v jaké fázi PWM cyklu zrovna vzorkování proběhlo. Z hlediska elektrolytického kondenzátoru leží 20 kHz blízko horní hranice jeho frekvenčního rozsahu, kde má nejnižší ESR a snese nejvyšší ripple proud bez nadměrného zahřívání. Zvolená frekvence zároveň zůstává s velkou rezervou pod maximální PWM frekvencí driveru DRV8838 (250 kHz) i mimo slyšitelné pásmo.

Driver je vybaven elektrolytickým kondenzátorem s nízkým ESR (47 µF / 25 V) zapojeným mezi piny Vin a GND, který slouží jako zásobárna energie pro rychlé proudové nároky motoru a zároveň potlačuje indukční napěťové špičky vznikající při vypnutí motoru. Vysokofrekvenční složky PWM svádí do země blokovací keramický kondenzátor 100 nF / 50 V umístěný přímo u pinu Vin. Samotný motor je odrušen keramickým kondenzátorem 100 nF zapojeným přímo mezi jeho vývody a dvěma keramickými kondenzátory 47 nF mezi jednotlivými vývody a kostrou motoru (Faradayova klec); všechny kondenzátory jsou dimenzovány na napětí 50 V. Toto odrušení je nezbytné pro omezení jiskření kartáčků a potlačení vysokofrekvenčního elektromagnetického rušení. H-můstek i motor jsou v krabičce K umístěny co nejdále od ostatní elektroniky. U obou koncových spínačů sloužících k určení polohy dvířek je kontakt COM připojen k lineárnímu LDO regulátoru a kontakt NC (horní spínač) / NO (dolní spínač) k M s aktivovaným interním pull-down rezistorem 40 kΩ — ten je potřeba kvůli kabelům, které se chovají jako antény. Tyto spínače jsou umístěny tak, aby jejich kabely mohly vést co nejdále od silové části a silových cest v krabičce K.

Měření hmotnosti snáškového hnízda zprostředkovává tenzometr se zanedbatelnou nelinearitou (z hlediska rozlišování slepičích vajec) a hysterezí, díky čemuž zůstává kalibrace váhy dlouhodobě stabilní i při neustálém zatěžování. Kabel od tenzometru je připojen k modulu A/D převodníku HX711 umístěnému v krabičce Kx. Modul zesiluje velmi nízké výstupní napětí tenzometru, pohybující se v řádu jednotek milivoltů. Stínění kabelu není potřebné, protože kabel dosahuje pouze krátké vzdálenosti do 1 metru. Převodník je připojen k Mx, který pro komunikaci s M přes datový kabel typu UTP využívá sběrnici RS485. Napájení vede pár 3/6 (oba vodiče paralelně), data A/B pár 4/5 a oba zbývající páry 1/2 a 7/8 propojují společnou zem, takže zem má nízký odpor. Data přenáší čip SN65HVD72, který slouží jako transceiver sběrnice RS485 — jeden čip je před M, druhý před Mx. Tento čip je napájen napětím 3,3 V a vytváří diferenciální signál na dvou linkách, čímž zvyšuje odolnost komunikace proti elektromagnetickému rušení. Obě linky vedou v jednom krouceném páru, takže se rušení naindukuje do obou stejně a přijímač, který vyhodnocuje jen jejich rozdíl, ho potlačí. SN65HVD72 byl zvolen kvůli nízké spotřebě, fail-safe přijímači a dostupnosti. Protože čip nelze přímo zasunout do nepájivého pole, je pro prototyp potřeba adaptér SO8 na DIP8 a kolíkové lišty. Paralelně k vývodům VCC a GND je připojen blokovací keramický kondenzátor 100 nF / 50 V.

Na deskách plošných spojů musí být všechny součástky v jednotlivých krabičkách co nejblíže u sebe a kondenzátory co nejblíže příslušným pinům; silové části a cesty však musí zůstat oddělené od ostatní elektroniky. Souvislou zemní plochu tvoří záporný pól solárního panelu a akumulátoru.

### 4) Napájení

Výrobu energie zajišťuje fotovoltaický panel s parametry Voc = 11 V / Vmpp = 9 V / Isc = 1,23 A / Impp = 1,11 A. Panel je svisle připevněný na stěnu mimo výběh pod malou stříškou a orientovaný na jih, případně na východ nebo západ (v tomto případě na jihozápad), aby co nejlépe využíval dostupnou sluneční energii. Vertikální montáž mimo výběh zároveň omezuje usazování sněhu a nečistot. Tento panel byl zvolen proto, že při použití jednoduchého MOSFET odpojovače poskytuje vhodný poměr mezi napěťovou rezervou pro nabíjení 6V akumulátoru a dostupným nabíjecím proudem; panel je schopen reálně dodat maximálně kolem 1,2 A, tudíž je přesně na hranici nejvyššího povoleného nabíjecího proudu akumulátoru (1,2 A). Panel je vůči spotřebě systému záměrně předimenzovaný: i v zimě a při nejméně výhodné orientaci (na východ) dodá do akumulátoru asi 16krát víc náboje, než systém spotřebuje. Rezerva pokrývá to, s čím výpočet z dlouhodobých průměrů PVGIS nepočítá, tedy delší období mlhy a zatažené oblohy, námrazu, znečištění nebo zastínění panelu. Po delším období bez slunce navíc panel akumulátor znovu nabije během několika dní, takže akumulátor nezůstává dlouho nedobitý a neztrácí kapacitu sulfatací. Výkonnější panel by překročil nejvyšší povolený nabíjecí proud akumulátoru. Ztráty systému byly v nástroji PVGIS zadány 5 %. Zahrnují nepatrný úbytek napětí na krátké kabeláži a postupné stárnutí panelu. Ostatní vlivy počítá PVGIS zvlášť, takže celková ztráta vychází podle orientace panelu 12,6–15,5 %.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Plots/panel_characteristic_white.png">
  <source media="(prefers-color-scheme: light)" srcset="Plots/panel_characteristic_black.png">
  <img alt="panel_characteristic" src="Plots/panel_characteristic_black.png">
</picture>

<br><br>

Systém je napájen z bezúdržbového olověného AGM akumulátoru 6 V / 4 Ah, umístěného venku ve stínu asi 25 cm pod stříškou. Jeho nabíjecí účinnost je přibližně 80 %, samovybíjení činí 3 % měsíčně a v zimě akumulátor ztrácí přibližně 30 % kapacity. Tento typ nesmí být hluboce vybíjen, což je kvůli velmi nízké spotřebě systému splněno. Kapacita 4 Ah je vůči denní spotřebě (nejvýše asi 20 mAh) záměrně velká: s hloubkou vybití rychle klesá počet cyklů, nedobitý akumulátor ztrácí kapacitu sulfatací a vybitý v mrazu snáz zamrzne. Velká kapacita udrží akumulátor celý rok blízko plného nabití, pokryje zimní pokles kapacity i stárnutí a vystačí bez slunce na několik týdnů. Proud panelu 1,2 A je navíc největší nabíjecí proud, který výrobce pro tuto kapacitu dovoluje; menší akumulátor by vyžadoval slabší panel nebo omezení proudu. Akumulátor typu LiFePO4 je sice v mnoha ohledech kvalitnější, nesmí se však nabíjet při teplotě pod 0 °C a vyžaduje složitější nabíjecí systém. Vzhledem k venkovnímu umístění (zvolenému kvůli snížení vlivu amoniaku ze slepičího trusu na akumulátor) a jednoduchému nabíjecímu systému je pro celoroční provoz vhodnější olověný akumulátor. Je důležité mít na paměti životnost 3–5 let a roční ztrátu kapacity 4-7 %.

Před akumulátorem je zapojen nízkopříkonový, mikrořadičem řízený MOSFET odpojovač fotovoltaického zdroje s ochranou akumulátoru. Od použití MPPT regulátoru se ustoupilo, protože u systému s velmi nízkým denním odběrem by zlepšení účinnosti nabíjení nepřineslo oproti jednoduchému odpojovači s téměř nulovou klidovou spotřebou žádný významný energetický přínos. MPPT regulátory se navíc vyplácejí až u panelů s výkonem několika set wattů; u malého 10W panelu by jejich vyšší cena a složitost (spínaný měnič s vlastní spotřebou) převážily zisk nejvýše 22 % výkonu, který systém ani nepotřebuje. Nepoužívá se ani tříkrokové PWM nabíjení (bulk, absorption, float), protože akumulátor je díky malé spotřebě téměř stále nabitý, takže by přineslo jen málo. Odpojovač pracuje jako nespojitý regulátor a udržuje akumulátor v mezích cyklického nabíjení. Omezení proudu není potřeba, protože panel víc než dovolených 1,2 A nedodá. Účinnost pracovního bodu dosahuje 78,0 %, neboť akumulátor stahuje napětí panelu na svou úroveň (při nabíjení 6,5 až 7,5 V) a panel tak nepracuje v bodě maximálního výkonu, ale v oblasti konstantního proudu; účinnost cesty nabíjecího proudu (MOSFET odpojovač, tranzistor ochrany proti přepólování, vratná pojistka a oba póly hlavního vypínače) dosahuje 93,1 %.

Silová část systému pracuje s napětím 6 V, veškerá elektronika pak s napětím 3,3 V. Napětí 6 V odpovídá jmenovitému napětí motoru. Snížení napětí zajišťuje nízkopříkonový LDO regulátor MCP1702 s přesnou stabilizací, dostačujícím výstupním proudem 250 mA a velmi nízkým klidovým proudem. LDO regulátory s ještě nižším klidovým proudem zvoleny nebyly, protože jejich vstupní napětí je omezeno na 6 V — to nestačí ani na nejvyšší nabíjecí napětí akumulátoru 7,5 V, zatímco MCP1702 snese až 13,2 V, tedy i napětí panelu naprázdno (11 V). Na jeho vstupu i výstupu je připojen blokovací keramický kondenzátor 1 µF / 50 V — na vstupu jako filtrace, na výstupu pro stabilizaci napětí. Použití spínaného buck měniče není vhodné kvůli horší dostupnosti nízkopříkonových variant a velmi nízkému odběru systému po většinu dne. Jeho vyšší účinnost by se projevila jen po několik minut denně a kvůli vlastní spotřebě by měnič paradoxně dosahoval nižší celkové účinnosti než jednoduchý lineární LDO regulátor.

## Denní přehled (typicky 5 hnízd, maximálně 15 hnízd)

### Klidová spotřeba (24 h / 0–10 h)

| Komponenta | Proud (typ) | Proud (max) | Spotřeba (typ) | Spotřeba (max) |
|:---|:---:|:---:|:---:|:---:|
| LDO (MCP1702) | 2 µA | 5 µA | 48 µAh | 120 µAh |
| INA226 (shutdown) | 0,6 µA | 2,5 µA | 14,4 µAh | 60 µAh |
| DRV8838 (shutdown) | 80 nA | 120 nA | 1,92 µAh | 2,88 µAh |
| Spínač (N) | 7,1 µA | 7,1 µA | 0 µAh | 71 µAh |
| Odpojovač (leak) | 1,1 µA | 1,5 µA | 15,4 µAh | 36 µAh |
| Spínače (leak) | 1,1 µA | 5,1 µA | 26,4 µAh | 122 µAh |
| M (Stop2 s RTC) | 1 µA | 26 µA | 24 µAh | 624 µAh |
| **Celkem** | **13,0 µA** | **47,3 µA** | **130 µAh** | **1,04 mAh** |

<br>

$$
I_{N} = \frac{U_{nap}}{R_{pulldown} + R_G} + I_{GSS,N} = \frac{3,3\ \text{V}}{470\ \text{k}\Omega + 220\ \Omega} + 100\ \text{nA} \approx \mathbf{7,1\ \text{µA}}
$$

$$
I_{leak,odp,typ} = I_{DSS,N,typ} + I_{DSS,P} = 100\ \text{nA} + 1\ \mu\text{A} = \mathbf{1,1\ \mu\text{A}}
$$

$$
I_{leak,odp,max} = I_{DSS,N,max} + I_{DSS,P} = 500\ \text{nA} + 1\ \mu\text{A} = \mathbf{1,5\ \mu\text{A}}
$$

$$
I_{leak,sp,typ} = I_{DSS,sp,typ} + I_{GSS,sp} = 1\ \mu\text{A} + 100\ \text{nA} = \mathbf{1,1\ \mu\text{A}}
$$

$$
I_{leak,sp,max} = I_{DSS,sp,max} + I_{GSS,sp} = 5\ \mu\text{A} + 100\ \text{nA} = \mathbf{5,1\ \mu\text{A}}
$$

kde:
- $I_{N}$ ... proud tekoucí do gate N-MOS tranzistoru odpojovače a jeho pull-down rezistorem
- $U_{nap}$ ... napájecí napětí
- $R_{pulldown}$ ... pull-down rezistor N-MOS tranzistoru o hodnotě 470 kΩ
- $R_G$ ... ochranný rezistor
- $I_{GSS,N}$ ... svodový proud tekoucí přes gate N-MOS tranzistoru odpojovače
- $I_{leak,odp,typ}$ ... typický svodový proud rozepnutého MOSFET odpojovače
- $I_{leak,odp,max}$ ... maximální svodový proud rozepnutého MOSFET odpojovače
- $I_{DSS,N,typ}$ ... typický svodový proud drainu N-MOS tranzistoru odpojovače
- $I_{DSS,N,max}$ ... maximální svodový proud drainu N-MOS tranzistoru odpojovače
- $I_{DSS,P}$ ... svodový proud drainu P-MOS tranzistoru odpojovače na straně panelu
- $I_{leak,sp,typ}$ ... typický svodový proud spínačů s P-MOS tranzistorem
- $I_{leak,sp,max}$ ... maximální svodový proud spínačů s P-MOS tranzistorem
- $I_{DSS,sp,typ}$ ... typický svodový proud drainu P-MOS tranzistoru spínačů
- $I_{DSS,sp,max}$ ... maximální svodový proud drainu P-MOS tranzistoru spínačů
- $I_{GSS,sp}$ ... svodový proud tekoucí přes gate P-MOS tranzistoru spínačů

U MOSFET odpojovače přispívá do spotřeby pouze pull-down rezistor při sepnutí N-MOS tranzistoru (0–10 hodin denně — jen při nabíjení) a svodový proud tekoucí do gate N-MOS tranzistoru (celý den); přes ochranný rezistor teče proud pouze po velmi krátkou dobu, a to při změně stavu spínače. Při rozepnutém odpojovači (14–24 hodin denně) teče z akumulátoru přes parazitní diodu P-MOS tranzistoru na straně akumulátoru do společného source svodový proud drainu N-MOS tranzistoru (přes pull-up rezistor) a svodový proud drainu P-MOS tranzistoru na straně panelu. U větve zodpovědné za kontrolu vajec je h + 1 spínačů s P-MOS tranzistorem s pull-up rezistorem a h spínačů s P-MOS tranzistorem s pull-down rezistorem (6 a 5 pro 5 hnízd, 16 a 15 pro 15 hnízd). Největší část spotřeby spínačů s P-MOS tranzistorem s pull-up rezistorem tvoří svodové proudy tekoucí přes drain při jejich rozepnutí (téměř celý den) a svodové proudy tekoucí přes gate (celý den); ty tekoucí přes gate jsou při sepnutí zanedbatelné. Všemi těmito spínači teče tentýž svodový proud, klidová spotřeba proto na počtu hnízd nezávisí. U spínačů s P-MOS tranzistorem s pull-down rezistorem tečou svodové proudy pouze po přivedení napájecího napětí, tedy zanedbatelnou dobu.

### Kontrola fotovoltaického panelu a akumulátoru (29 s a 12 s)

| Komponenta | Proud (typ) | Proud (max) | Spotřeba (typ) | Spotřeba (max) |
|:---|:---:|:---:|:---:|:---:|
| INA226 | 330 µA | 420 µA | 1,01 µAh | 1,28 µAh |
| M (LP Run @ 2 MHz) | 220 µA | 490 µA | 2,52 µAh | 5,61 µAh |
| **Celkem** | **550 µA** | **910 µA** | **3,53 µAh** | **6,89 µAh** |

<br>

$$
t_{p,v} = n_{p,v} \cdot \frac{n_{c,v} + n_{c,p}}{f_{clk}} = 16 \cdot \frac{160,5 + 12,5}{1\ \text{MHz}} = 16 \cdot 173\ \text{µs} = 2,77\ \text{ms}
$$

$$
t_p = 144 \cdot (t_u + t_{p,v}) = 144 \cdot (200\ \text{ms} + 2,77\ \text{ms}) \approx \mathbf{29\ \text{s}}
$$

$$
t_a = 144 \cdot n_{a,v} \cdot t_{a,v} = 144 \cdot 64 \cdot 1,1\ \text{ms} \approx 144 \cdot 80\ \text{ms} \approx \mathbf{12\ \text{s}}
$$

kde:
- $t_p$ ... doba měření napětí na panelu
- $t_u$ ... doba ustálení napětí na panelu
- $t_{p,v}$ ... doba vzorkování napětí na panelu
- $n_{p,v}$ ... počet vzorků napětí na panelu
- $n_{c,v}$ ... počet cyklů hodin ADC pro odebrání vzorku
- $n_{c,p}$ ... počet cyklů hodin ADC pro převod
- $f_{clk}$ ... frekvence hodin ADC
- $t_a$ ... doba měření napětí na akumulátoru
- $t_{a,v}$ ... doba převodu jednoho vzorku napětí na akumulátoru
- $n_{a,v}$ ... počet vzorků napětí na akumulátoru

Kontroly po 1 minutě při nabíjení téměř nabitého akumulátoru v tomto výpočtu nejsou; jedna kontrola stojí asi 0,025 µAh, takže ani desítky takových kontrol denně spotřebu znatelně nezmění.

### Pohyb dvířek (32–215 s)

| Komponenta | Proud (typ) | Proud (max) | Spotřeba (typ) | Spotřeba (max) |
|:---|:---:|:---:|:---:|:---:|
| Motor | 100 mA | 250 mA | 0,889 mAh | 14,9 mAh |
| DRV8838 | 340 µA | 600 µA | 3,02 µAh | 35,8 µAh |
| INA226 | 330 µA | 420 µA | 2,93 µAh | 25,1 µAh |
| M (LP Run @ 2 MHz) | 220 µA | 490 µA | 1,96 µAh | 29,3 µAh |
| **Celkem** | **101 mA** | **252 mA** | **0,897 mAh** | **15,0 mAh** |

<br>

$$
O_s = \pi \cdot d_s = \pi \cdot 25\ \text{mm} = 78,5\ \text{mm}
$$

$$
v_{min} = f_{min} \cdot O_s = \frac{15\ \text{rpm}} {60} \cdot 78,5\ \text{mm} = 19,6\ \text{mm/s}
$$

$$
v_{typ} = f_{typ} \cdot O_s = \frac{17\ \text{rpm}} {60} \cdot 78,5\ \text{mm} = 22,3\ \text{mm/s}
$$

$$
t_{typ} = 2 \cdot \frac{h}{v_{typ}} = 2 \cdot \frac{35\ \text{cm}}{22,3\ \text{mm/s}} = 2 \cdot 15,7\ \text{s} \approx \mathbf{32\ \text{s}}
$$

$$
t_{max} = 2 \cdot 2 \cdot n_p \cdot \frac{h}{v_{min}} = 2 \cdot 2 \cdot 3 \cdot \frac{35\ \text{cm}}{19,6\ \text{mm/s}} = 12 \cdot 17,9\ \text{s} \approx \mathbf{215\ \text{s}}
$$

kde:
- $t_{max}$ ... maximální čas potřebný pro otevření a zavření dvířek
- $n_p$ ... počet pokusů pro otevření/zavření dvířek
- $t_{typ}$ ... typický čas potřebný pro otevření a zavření dvířek
- $v_{typ}$ ... typická rychlost otáčení špulky
- $v_{min}$ ... minimální rychlost otáčení špulky
- $f_{typ}$ ... typická frekvence otáčení špulky
- $f_{min}$ ... minimální frekvence otáčení špulky
- $O_s$ ... obvod špulky
- $d_s$ ... průměr špulky
- $h$ ... výška dvířek

Mikrospínače spotřebovávají málo energie, a to jen velmi krátkou dobu; výpočet astronomických hodin trvá pouze jednu milisekundu.

### Kontrola vajec (24–210 min / 16–183 min / 8–26,2 min)

| Komponenta | Proud (typ) | Proud (max) | Spotřeba (typ) | Spotřeba (max) |
|:---|:---:|:---:|:---:|:---:|
| M (LP Run @ 2 MHz) | 220 µA | 490 µA | 29,3 µAh | 214 µAh |
| SN65HVD72 (M) | 0,75 mA | 0,95 mA | 100 µAh | 415 µAh |
| SN65HVD72 (Mx) | 0,75 mA | 0,95 mA | 100 µAh | 415 µAh |
| Mx (LP Run @ 131 kHz) | 32 µA | 37 µA | 4,27 µAh | 16,2 µAh |
| Mx (Stop, zkontrolovaná hnízda) | 0,38 µA | 0,99 µA | 0,10 µAh | 3,03 µAh |
| HX711 a tenzometr | 4,4 mA | 4,4 mA | 587 µAh | 1,92 mAh |
| Spínače (P,pu) | 33 µA | 33 µA | 13,2 µAh | 115 µAh |
| Spínače (P,pd) | 33 µA | 33 µA | 8,8 µAh | 101 µAh |
| Terminace RS485 (průměr) | 0,56 mA | 0,84 mA | 74,1 µAh | 365 µAh |
| **Celkem** | **6,78 mA** | **7,73 mA** | **0,917 mAh** | **3,57 mAh** |

<br>

$$
t = t_i + t_v = t_i + \frac{n_v}{f_v} = 0,5\ \text{s} + \frac{32}{10\ \text{Hz}} = 0,5\ \text{s} + 3,2\ \text{s} = 3,7\ \text{s}
$$

$$
t_{h,typ} = t + n_x \cdot t_x = 3,7\ \text{s} + 3 \cdot 30\ \text{ms} = 3,79\ \text{s} \approx 4\ \text{s}
$$

$$
t_{h,max} = t_{h,typ} + t_p + t_x = 3,79\ \text{s} + 250\ \text{ms} + 30\ \text{ms} = 4,07\ \text{s} \approx 4,1\ \text{s}
$$

$$
t_{typ} = 24 \cdot h \cdot t_{h,typ} = 24 \cdot 5 \cdot 4\ \text{s} = \mathbf{8\ \text{min}}
$$

$$
t_r = 2 \cdot t_v = 2 \cdot 3,2\ \text{s} = 6,4\ \text{s}
$$

$$
t_{max} = 24 \cdot h \cdot t_{h,max} + h \cdot t_r = 24 \cdot 15 \cdot 4,1\ \text{s} + 15 \cdot 6,4\ \text{s} = 1572\ \text{s} \approx \mathbf{26,2\ \text{min}}
$$

$$
t_{T,typ} = 24 \cdot h \cdot n_{B,typ} \cdot t_B = 24 \cdot 5 \cdot 61 \cdot 1,04\ \text{ms} \approx \mathbf{7,6\ \text{s}}
$$

$$
t_{T,max} = 24 \cdot h \cdot n_{B,max} \cdot t_B + h \cdot \frac{t_r}{t_p} \cdot n_{B,s} \cdot t_B = 24 \cdot 15 \cdot 80 \cdot 1,04\ \text{ms} + 15 \cdot \frac{6,4\ \text{s}}{250\ \text{ms}} \cdot 19 \cdot 1,04\ \text{ms} \approx \mathbf{37,5\ \text{s}}
$$

$$
I_T = \frac{U_{diff}}{R} = \frac{U_{diff}}{R_{term} \parallel R_{term}} = \frac{2\ \text{V}}{120\ \Omega \parallel 120\ \Omega} = 33\ \text{mA} \approx \mathbf{35\ \text{mA}}
$$

$$
t_{P,pu,typ} = 24 \cdot t_{h,typ} \cdot \sum_{k=1}^{h} k = 24 \cdot 4\ \text{s} \cdot 15 = \mathbf{24\ \text{min}}
$$

$$
t_{P,pu,max} = (24 \cdot t_{h,max} + t_r) \cdot \sum_{k=1}^{h} k = (24 \cdot 4,1\ \text{s} + 6,4\ \text{s}) \cdot 120 \approx \mathbf{209,6\ \text{min}}
$$

$$
t_{P,pd,typ} = 24 \cdot t_{h,typ} \cdot \sum_{k=1}^{h-1} k = 24 \cdot 4\ \text{s} \cdot 10 = \mathbf{16\ \text{min}}
$$

$$
t_{P,pd,max} = (24 \cdot t_{h,max} + t_r) \cdot \sum_{k=1}^{h-1} k = (24 \cdot 4,1\ \text{s} + 6,4\ \text{s}) \cdot 105 \approx \mathbf{183,4\ \text{min}}
$$

$$
I_P = \frac{U_{nap}}{R_{pull} + R_G} = \frac{3,3\ \text{V}}{100\ \text{k}\Omega + 220\ \Omega} \approx \mathbf{33\ \text{µA}}
$$

kde:
- $t_{max}$ ... maximální denní doba každohodinových kontrol h hnízd
- $t_{typ}$ ... typická denní doba každohodinových kontrol h hnízd
- $h$ ... počet hnízd (5 pro typické, 15 pro maximální hodnoty)
- $t_{h,max}$ ... doba kontroly jednoho hnízda s jedním dotazem na stav navíc (nejdelší možná obsluha s opakováním a časovými limity je 15 s)
- $t_{h,typ}$ ... typická doba kontroly jednoho hnízda
- $n_x$ ... počet výměn rámců při kontrole jednoho hnízda (příkaz, stav, uvolnění)
- $t_x$ ... doba jedné výměny rámců (dotaz a odpověď mají nejvýše 21 B, tj. asi 22 ms, a k tomu rozpoznání konce obou rámců)
- $t$ ... doba měření jednoho hnízda
- $t_i$ ... doba inicializace HX711 (ustálení analogové části a dokončení prvního převodu)
- $n_v$ ... počet vzorků
- $f_v$ ... vzorkovací frekvence HX711
- $t_T$ ... denní doba, po kterou proud teče terminačními rezistory (vysílání rámců)
- $n_{B,typ}$ ... počet přenesených bajtů při kontrole jednoho hnízda (příkaz, stav a uvolnění: 21 + 19 + 21 B)
- $n_{B,max}$ ... počet přenesených bajtů s jedním dotazem a odpovědí na stav navíc
- $n_{B,s}$ ... počet bajtů jednoho dotazu na stav s odpovědí
- $t_B$ ... doba přenosu jednoho bajtu při 9600 Bd (start bit + 8 bitů + stop bit = 10 bitů)
- $I_T$ ... proud terminačními rezistory během vysílání (dva rezistory 120 Ω paralelně)
- $t_r$ ... čas navíc při aktualizaci referenční nulové hodnoty tenzometru (nanejvýš jednou denně)
- $t_v$ ... doba vzorkování
- $t_p$ ... perioda dotazování na stav měření
- $t_{P,pu,typ}$ ... typická denní doba, po kterou teče proud ochrannými a pull-up rezistory spínačů s P-MOS tranzistorem
- $t_{P,pu,max}$ ... maximální denní doba, po kterou teče proud ochrannými a pull-up rezistory spínačů s P-MOS tranzistorem
- $t_{P,pd,typ}$ ... typická denní doba, po kterou teče proud ochrannými a pull-down rezistory spínačů s P-MOS tranzistorem
- $t_{P,pd,max}$ ... maximální denní doba, po kterou teče proud ochrannými a pull-down rezistory spínačů s P-MOS tranzistorem
- $I_P$ ... proud tekoucí pull-down/pull-up rezistorem u spínačů s P-MOS tranzistorem
- $U_{nap}$ ... napájecí napětí
- $R_{pull}$ ... pull-up/pull-down rezistor o hodnotě 100 kΩ
- $R_G$ ... ochranný rezistor

STM32 NUCLEO-L031K6, SN65HVD72, HX711 a tenzometr jsou přítomny v každé krabičce Kx, ale díky chytrému využití tranzistorových spínačů je zapnuté vždy jen to, co zrovna pracuje, což znamená několikanásobně nižší spotřebu. Využito je h + 1 spínačů s P-MOS tranzistorem a pull-up rezistorem a h spínačů s P-MOS tranzistorem a pull-down rezistorem. Spínače s P-MOS tranzistorem s pull-up rezistorem spotřebovávají energii pouze tehdy, když probíhá kontrola vajec a jsou sepnuty (každý z nich je sepnutý jinak dlouho). Spínače s P-MOS tranzistorem s pull-down rezistorem spotřebovávají energii pouze tehdy, když probíhá kontrola vajec a jsou rozepnuty (každý z nich je rozepnutý jinak dlouho). Spínač napájení větve je sepnutý po celou dobu kontroly všech hnízd a každý další v řetězci o jedno hnízdo kratší dobu, odtud součet h + (h − 1) + … + 1 (15 pro 5 hnízd, 120 pro 15 hnízd); spínač s pull-down rezistorem je v krabičce rozepnutý, dokud se kontrolují hnízda za ní, odtud součet (h − 1) + … + 1 (10, resp. 105). Po dokončení kontroly svého hnízda Mx rozepne místní spínač, sepne spínač další krabičky a přejde do režimu Stop, ve kterém zůstává až do odpojení napájení větve; proud ním proto teče po stejnou dobu jako pull-down rezistorem. Přes ochranné rezistory teče proud pouze po velmi krátkou dobu, a to při změně stavu spínače. Teoreticky by bylo možné namísto P-MOS spínačů s pull-down rezistorem čipy SN65HVD72 a HX711 uspávat. To by sice snížilo spotřebu, ale ta se pro tyto spínače pohybuje už tak velmi nízko (8,8 µAh/den typicky pro 5 hnízd, 101 µAh/den maximálně pro 15 hnízd, tedy asi 0,5 % maximální denní spotřeby). Terminace odebírá asi 35 mA jen během vysílání rámců, v tabulce je proto uveden průměrný proud za dobu kontroly vajec.

### Komunikace (25–25,4 s a 5–15 s)

| Komponenta | Proud (typ) | Proud (max) | Spotřeba (typ) | Spotřeba (max) |
|:---|:---:|:---:|:---:|:---:|
| LoRa TX | 21 mA | 21 mA | 146 µAh | 148 µAh |
| LoRa RX | 4,8 mA | 4,8 mA | 6,67 µAh | 20 µAh |
| **Celkem** | **25,8 mA** | **25,8 mA** | **153 µAh** | **168 µAh** |

<br>

$$
T_{sym} = \frac{2^{SF}}{BW} = \frac{2^9}{125\ \text{kHz}} = 4,096\ \text{ms}
$$

$$
n_{sym} = 8 + \left\lceil \frac{8 \cdot n_B - 4 \cdot SF + 44}{4 \cdot SF} \right\rceil \cdot 5
$$

$$
t_{2B} = (n_{pre} + 4,25 + n_{sym}) \cdot T_{sym} = (8 + 4,25 + 28) \cdot 4,096\ \text{ms} = 164,9\ \text{ms}
$$

$$
t_{5B} = (n_{pre} + 4,25 + n_{sym}) \cdot T_{sym} = (8 + 4,25 + 33) \cdot 4,096\ \text{ms} = 185,3\ \text{ms}
$$

$$
t_{10B} = (n_{pre} + 4,25 + n_{sym}) \cdot T_{sym} = (8 + 4,25 + 38) \cdot 4,096\ \text{ms} = 205,8\ \text{ms}
$$

$$
t_{v,typ} = 24 \cdot t_{5B} + 2 \cdot t_{2B} + 120 \cdot t_{2B} + 2 \cdot t_{2B} = 24 \cdot 185,3\ \text{ms} + 2 \cdot 164,9\ \text{ms} + 120 \cdot 164,9\ \text{ms} + 2 \cdot 164,9\ \text{ms} = 24,9\ \text{s} \approx \mathbf{25\ \text{s}}
$$

$$
t_{v,max} = 24 \cdot t_{10B} + 2 \cdot t_{2B} + 120 \cdot t_{2B} + 2 \cdot t_{2B} = 24 \cdot 205,8\ \text{ms} + 2 \cdot 164,9\ \text{ms} + 120 \cdot 164,9\ \text{ms} + 2 \cdot 164,9\ \text{ms} = 25,38\ \text{s} \approx \mathbf{25,4\ \text{s}}
$$

$$
t_{p,typ} = 148 \cdot t_{o,typ} = 148 \cdot 30\ \text{ms} = 4,44\ \text{s} \approx \mathbf{5\ \text{s}}
$$

$$
t_{p,max} = 2 \cdot 148 \cdot t_{o,max} = 2 \cdot 148 \cdot 50\ \text{ms} = 14,8\ \text{s} \approx \mathbf{15\ \text{s}}
$$

kde:
- $t_{v,typ}$ ... doba vysílání pro 5 hnízd
- $t_{v,max}$ ... doba vysílání pro 15 hnízd
- $t_{2B}$ ... doba vysílání zprávy s 2 B dat
- $t_{5B}$ ... doba vysílání úplné zprávy s 5 B dat (5 hnízd)
- $t_{10B}$ ... doba vysílání úplné zprávy s 10 B dat (15 hnízd)
- $n_{pre}$ ... počet symbolů preambule
- $n_{sym}$ ... počet symbolů záhlaví, dat a CRC (28 pro zprávu s 2 B, 33 pro zprávu s 5 B, 38 pro zprávu s 10 B)
- $n_B$ ... délka rámce v bajtech: data a 13 B režie LoRaWAN (hlavička, port a MIC)
- $T_{sym}$ ... doba jednoho symbolu
- $SF$ ... rozprostírací faktor
- $BW$ ... šířka pásma
- $t_{p,typ}$ ... typická doba příjmu
- $t_{p,max}$ ... maximální doba příjmu
- $t_{o,typ}$ ... typická doba příjmového okna
- $t_{o,max}$ ... maximální doba příjmového okna

Číslo 44 ve vzorci pro $n_{sym}$ zahrnuje i 16 bitů CRC a násobek 5 odpovídá kódovacímu poměru 4/5; optimalizace pro nízkou přenosovou rychlost se při SF9 nepoužívá. Downlink CRC nemá, takže jeho příjem je o něco kratší; přichází navíc jen při manuálním ovládání, takže jeho vliv na spotřebu je zanedbatelný.

CPU je většinu času v režimu Stop2 s RTC.

### Procentuální rozložení a celková denní spotřeba

| Blok | Spotřeba (typ) | Podíl | Spotřeba (max) | Podíl |
|:---|:---:|:---:|:---:|:---:|
| Kontrola vajec | 917 µAh | 43,6 % | 3,57 mAh | 18,0 % |
| Pohyb dvířek | 897 µAh | 42,7 % | 15,0 mAh | 75,8 % |
| Komunikace | 153 µAh | 7,3 % | 168 µAh | 0,9 % |
| Klidový režim | 130 µAh | 6,2 % | 1,04 mAh | 5,3 % |
| Kontrola panelu a baterie | 3,53 µAh | 0,2 % | 6,89 µAh | < 0,1 % |
| **Celkem** | **2,10 mAh** | **100 %** | **19,8 mAh** | **100 %** |

### Energie dodávaná do akumulátoru

| Orientace | Léto (mAh/den) | Zima (mAh/den) |
|:---|:---:|:---:|
| Jih | 2332 | 1390 |
| Východ | 2234 | 397 |
| Západ | 2332 | 497 |
| Jihozápad | 2429 | 1092 |

<br>

$$
P_{vst} = U_{aku} \cdot I_{max} = 6,5\ \text{V} \cdot 1,2\ \text{A} = 7,8\ \text{W}
$$

$$
P_{ztr} = I_{max}^2 \cdot (3 \cdot R_{DSon} + R_{PTC} + 2 \cdot R_{sw}) = 1,2^2\ \text{A} \cdot (3 \cdot 78\ \text{m}\Omega + 70\ \text{m}\Omega + 2 \cdot 35\ \text{m}\Omega) = 539\ \text{mW}
$$

$$
U_{ztr} = I_{max} \cdot (3 \cdot R_{DSon} + R_{PTC} + 2 \cdot R_{sw}) = 1,2\ \text{A} \cdot (3 \cdot 78\ \text{m}\Omega + 70\ \text{m}\Omega + 2 \cdot 35\ \text{m}\Omega) = 449\ \text{mV}
$$

$$
\eta_{bias} = \frac{P_{vst}}{P_{max}} = \frac{7,8\ \text{W}}{10\ \text{W}} = 0,780
$$

$$
\eta_{mos} = \frac{P_{vst} - P_{ztr}}{P_{vst}} = \frac{7,8\ \text{W} - 539\ \text{mW}}{7,8\ \text{W}} = 0,931
$$

**Příklad výpočtu pro léto, jih**

$$
E_{den} = \frac{E_{červen} + E_{červenec} + E_{srpen}}{\text{92 dní}} = \frac{0,7 + 0,8 + 0,9\ \text{kWh}}{92} = 26,09\ \text{Wh/den}
$$

$$
E_{aku} = E_{den} \cdot \eta_{bias} \cdot \eta_{mos} \cdot \eta_{aku} = 26,09\ \text{Wh/den} \cdot 0,780 \cdot 0,931 \cdot 0,80 = \mathbf{15,16\ \text{Wh/den}}
$$

$$
Q_{aku} = \frac{E_{aku}}{U_{aku}} = \frac{15,16\ \text{Wh/den}}{6,5\ \text{V}} = \mathbf{2332\ \text{mAh/den}}
$$

kde:
- $E_{den}$ ... energie vyrobená za jeden den
- $E_{měsíc}$ ... energie vyrobená za daný měsíc
- $E_{aku}$ ... energie nabíjející akumulátor
- $\eta_{bias}$ ... účinnost pracovního bodu
- $\eta_{mos}$ ... účinnost cesty nabíjecího proudu (MOSFET odpojovač, tranzistor ochrany proti přepólování, vratná pojistka a oba póly hlavního vypínače)
- $\eta_{aku}$ ... účinnost nabíjení akumulátoru
- $P_{vst}$ ... dosažitelný výkon panelu při plném osvitu v pracovním bodě daném akumulátorem
- $P_{ztr}$ ... ztrátový výkon v cestě nabíjecího proudu
- $U_{ztr}$ ... úbytek napětí v cestě nabíjecího proudu
- $R_{DSon}$ ... maximální odpor sepnutého tranzistoru použitého v napájecí větvi
- $R_{PTC}$ ... maximální odpor vratné pojistky PTC
- $R_{sw}$ ... maximální odpor jednoho pólu hlavního vypínače
- $P_{max}$ ... maximální výkon panelu při plném osvitu
- $I_{max}$ ... maximální proud panelu při plném osvitu
- $Q_{aku}$ ... náboj nabíjející akumulátor
- $U_{aku}$ ... napětí akumulátoru při nabíjení (dolní mez)

Pro zjištění výkonu fotovoltaického panelu v lokalitě kurníku byl použit nástroj PVGIS. Úbytek napětí MOSFET odpojovače nijak zvlášť neovlivňuje účinnost pracovního bodu panelu, protože panel pracuje v oblasti konstantního proudu. Vliv pull-up rezistoru pro P-MOS tranzistor a svodového proudu tekoucího přes gate P-MOS tranzistoru je na účinnost MOSFET odpojovače a pracovního bodu panelu minimální. Svodový proud drainu P-MOS i N-MOS tranzistoru je ve srovnání s napájecím proudem z panelu zanedbatelný a teče pouze tehdy, když jsou spínače rozepnuty.

### Energetická bilance

| Orientace | Léto (mAh/den) | Zima (mAh/den) |
|:---|:---:|:---:|
| Jih | +2307 | +1365 |
| Východ | +2209 | +372 |
| Západ | +2307 | +472 |
| Jihozápad | +2404 | +1067 |

<br>

$$
Q_{ztr} = Q_{aku} \cdot \frac{rate}{30} = 4\ \text{Ah} \cdot \frac{3\ \\%}{30} = \mathbf{4\ \text{mAh/den}}
$$

$$
t_{typ} = \frac{Q_{aku} \cdot (1 - k_{z}) \cdot (1 - k_{krit})}{Q_{den,typ} + Q_{ztr}} = \frac{4\ \text{Ah} \cdot 0,7 \cdot 0,5}{2,10\ \text{mAh/den} + 4\ \text{mAh/den}} \approx \mathbf{230\ \text{dní}}
$$

$$
t_{max} = \frac{Q_{aku} \cdot (1 - k_{z}) \cdot (1 - k_{krit})}{Q_{den,max} + Q_{ztr}} = \frac{4\ \text{Ah} \cdot 0,7 \cdot 0,5}{19,8\ \text{mAh/den} + 4\ \text{mAh/den}} \approx \mathbf{59\ \text{dní}}
$$

kde:
- $t_{typ}$ ... výdrž plně nabitého akumulátoru bez dobíjení v zimě při typické denní spotřebě
- $t_{max}$ ... výdrž plně nabitého akumulátoru bez dobíjení v zimě při maximální denní spotřebě
- $k_{z}$ ... zimní pokles kapacity akumulátoru (30 %)
- $k_{krit}$ ... kritická hodnota nabití akumulátoru (50 %)
- $Q_{den,typ}$ ... typická denní spotřeba systému pro 5 hnízd
- $Q_{den,max}$ ... maximální denní spotřeba systému pro 15 hnízd
- $Q_{ztr}$ ... náboj ztracený samovybíjením akumulátoru
- $Q_{aku}$ ... náboj akumulátoru
- $rate$ ... míra samovybíjení za měsíc

Energetická bilance je rozdílem energie dodávané do akumulátoru a součtu maximální denní spotřeby pro 15 hnízd (19,8 mAh), náboje ztraceného samovybíjením akumulátoru (4 mAh) a rezervy (1,2 mAh) — celkem 25 mAh.

Systém nabízí spolehlivý celoroční provoz s velkou energetickou rezervou nehledě na orientaci fotovoltaického panelu. I se zohledněním zimního poklesu kapacity akumulátoru o 30 % vydrží plně nabitý akumulátor bez dobíjení až do kritické hodnoty (50 %) přibližně 230 dní při typické denní spotřebě 5 hnízd a 59 dní při maximální denní spotřebě 15 hnízd včetně samovybíjení — v praxi provozní dobu omezuje spíše několik týdnů nepříznivého počasí v kombinaci s přirozeným stárnutím akumulátoru než samotná spotřeba systému a samovybíjení.

## Nákup

| Položka | Množství | Odkaz | Cena (bez DPH) | Cena (s DPH) |
|:---|:---:|:---:|:---:|:---:|
| Kabel CYA 1x1,5 červený | 5 m | [Odkaz][cya-15-cerveny] | 37,19 Kč | 45,00 Kč |
| Kabel CYA 1x1,5 černý | 5 m | [Odkaz][cya-15-cerny] | 37,19 Kč | 45,00 Kč |
| Kabel CYA 1x0,5 červený | 5 m | [Odkaz][cya-05-cerveny] | 14,46 Kč | 17,50 Kč |
| Kabel CYA 1x0,5 černý | 5 m | [Odkaz][cya-05-cerny] | 14,46 Kč | 17,50 Kč |
| Kabel UTP CAT5e 3 m | 1 ks | [Odkaz][utp-3m] | 82,00 Kč | 99,00 Kč |
| Kabel UTP CAT5e 0,5 m | 1 ks | [Odkaz][utp-05m] | 70,00 Kč | 85,00 Kč |
| Kabel plochý barevný | 3 m | [Odkaz][plochy] | 18,20 Kč | 22,00 Kč |
| Bužírka | 1 ks | [Odkaz][buzirka] | 45,45 Kč | 55,00 Kč |
| Lišty | 10 m | [Odkaz][listy] | 115,70 Kč | 140,00 Kč |
| Ukončovací profil vnější úhel | 2 ks | [Odkaz][profil-vnejsi] | 14,88 Kč | 18,00 Kč |
| Ukončovací profil vnitřní úhel | 4 ks | [Odkaz][profil-vnitrni] | 29,75 Kč | 36,00 Kč |
| Ukončovací profil plochý úhel | 5 ks | [Odkaz][profil-plochy] | 41,32 Kč | 50,00 Kč |
| Ukončovací profil T-kus | 2 ks | [Odkaz][profil-t] | 24,79 Kč | 30,00 Kč |
| Ukončovací profil | 2 ks | [Odkaz][profil-u] | 14,88 Kč | 18,00 Kč |
| WAGO svorkovnice 2pól 5,08 mm | 1 ks | [Odkaz][wago-motor] | 12,40 Kč | 15,00 Kč |
| WAGO svorkovnice 4pól 5,08 mm | 2 ks | [Odkaz][wago-baterie] | 74,38 Kč | 90,00 Kč |
| WAGO svorkovnice 4pól 2,54 mm | 2 ks | [Odkaz][wago-hnizda] | 65,54 Kč | 79,30 Kč |
| WAGO svorka | 8 ks | [Odkaz][wago-svorka] | 112,40 Kč | 136,00 Kč |
| Konektor RJ45 | 4 ks | [Odkaz][rj45] | 82,64 Kč | 100,00 Kč |
| Vypínač | 1 ks | [Odkaz][vypinac] | 14,05 Kč | 17,00 Kč |
| Konektor Faston F1 | 6 ks | [Odkaz][faston] | 16,38 Kč | 19,80 Kč |
| Solární panel | 1 ks | [Odkaz][solar] | 479,34 Kč | 580,00 Kč |
| N-MOS tranzistor | 5 ks | [Odkaz][n-mos] | 10,05 Kč | 12,15 Kč |
| P-MOS tranzistor AO3407A | 5 ks | [Odkaz][odpojovac] | 17,12 Kč | 20,72 Kč |
| P-MOS tranzistor AO3401A | 5 ks | [Odkaz][spinac] | 20,54 Kč | 24,85 Kč |
| Akumulátor | 1 ks | [Odkaz][akumulator] | 156,00 Kč | 189,00 Kč |
| Lineární LDO regulátor | 2 ks | [Odkaz][ldo] | 33,48 Kč | 40,51 Kč |
| Master | 1 ks | [Odkaz][master] | 525,62 Kč | 636,00 Kč |
| Slave | 2 ks | [Odkaz][slave] | 813,22 Kč | 984,00 Kč |
| Programátor | 1 ks | [Odkaz][programator] | 114,10 Kč | 138,00 Kč |
| H-můstek DRV8838 | 1 ks | [Odkaz][h-mustek] | 81,82 Kč | 99,00 Kč |
| Motor | 1 ks | [Odkaz][motor] | 88,00 Kč | 107,00 Kč |
| Koncový spínač | 2 ks | [Odkaz][koncak] | 39,60 Kč | 48,00 Kč |
| Senzor INA226 | 1 ks | [Odkaz][ina226] | 97,50 Kč | 118,00 Kč |
| Tenzometr | 2 ks | [Odkaz][tenzometr] | 211,60 Kč | 256,00 Kč |
| Převodník HX711 | 2 ks | [Odkaz][hx711] | 39,60 Kč | 48,00 Kč |
| Transceiver SN65HVD72 | 3 ks | [Odkaz][sn65hvd72] | 160,68 Kč | 194,43 Kč |
| DIP přepínač 4pól | 2 ks | [Odkaz][prepinac] | 13,22 Kč | 16,00 Kč |
| Rezistor 1 MΩ | 2 ks | [Odkaz][odpor-1M] | 1,65 Kč | 2,00 Kč |
| Rezistor 330 kΩ | 2 ks | [Odkaz][odpor-330k] | 1,65 Kč | 2,00 Kč |
| Rezistor 120 Ω | 3 ks | [Odkaz][odpor-120] | 2,48 Kč | 3,00 Kč |
| Kondenzátor 1 µF | 10 ks | [Odkaz][kondik-1u] | 4,46 Kč | 5,40 Kč |
| Kondenzátor s nízkým ESR | 20 ks | [Odkaz][kondik-esr] | 23,44 Kč | 28,36 Kč |
| Adaptér pro SO8 | 3 ks | [Odkaz][so8] | 9,92 Kč | 12,00 Kč |
| Adaptér pro SOT23 | 10 ks | [Odkaz][sot23] | 66,12 Kč | 80,00 Kč |
| Nepájivé pole | 1 ks | [Odkaz][pole] | 246,30 Kč | 298,00 Kč |
| Dvířka | 1 ks | [Odkaz][dvirka] | 61,98 Kč | 75,00 Kč |
| Hliníková drážka | 1 ks | [Odkaz][drazka] | 147,93 Kč | 179,00 Kč |
| Oko se závitem | 2 ks | [Odkaz][oko] | 11,07 Kč | 13,40 Kč |
| Stavební provázek | 1 ks | [Odkaz][provazek] | 80,17 Kč | 97,00 Kč |
| Snáškové hnízdo | 2 ks | [Odkaz][hnizdo] | 824,79 Kč | 998,00 Kč |
| OSB 3 deska | 1 ks | [Odkaz][osb] | 433,88 Kč | 525,00 Kč |
| Šroub M5x30 | 2 ks | [Odkaz][sroub-m5x30] | 3,24 Kč | 3,92 Kč |
| Šroub M5x25 | 10 ks | [Odkaz][sroub-m5x25] | 12,98 Kč | 15,70 Kč |
| Šroub M5x16 | 1 ks | [Odkaz][sroub-m5x16] | 1,08 Kč | 1,31 Kč |
| Šroub M3x6 | 26 ks | [Odkaz][sroub-m3x6] | 20,66 Kč | 25,00 Kč |
| Červík | 4 ks | [Odkaz][cervik] | 2,98 Kč | 3,60 Kč |
| Matice M5 | 10 ks | [Odkaz][matice-m5] | 3,80 Kč | 4,60 Kč |
| Matice M5 samojistná | 2 ks | [Odkaz][matice-samojistna] | 1,12 Kč | 1,36 Kč |
| Matice M5 klobouková | 2 ks | [Odkaz][matice-kloboukova] | 7,52 Kč | 9,10 Kč |
| Podložka M5 | 4 ks | [Odkaz][podlozka] | 0,89 Kč | 1,08 Kč |
| **Celkem** | | | **5 810 Kč** | **7 031 Kč** |

> Do celkové ceny *není* započtena doprava


[cya-15-cerveny]: https://www.gme.cz/v/1512358/elektrokabel-cya-1x15-cerveny-h07v-k-izolovany-vodic-lanko
[cya-15-cerny]: https://www.gme.cz/v/1512357/elektrokabel-cya-1x15-cerny-h07v-k-izolovany-vodic-lanko
[cya-05-cerveny]: https://www.gme.cz/v/1512382/elektrokabel-cya-1x05-cerveny-h05v-k-izolovany-vodic-lanko
[cya-05-cerny]: https://www.gme.cz/v/1512360/elektrokabel-cya-1x05-cerny-h05v-k-izolovany-vodic-lanko
[utp-3m]: https://www.alza.cz/alzapower-patch-cat5e-utp?dq=6592175
[utp-05m]: https://m.alza.cz/alzapower-patch-cat5e-utp?dq=6592172
[plochy]: https://www.kondik.cz/kabel-plochy-ds1058-1-27mm-barevny/
[buzirka]: https://www.hornbach.cz/p/smrstovaci-buzirka-s-lepidlem-3-1mm-cerna/8570253/
[listy]: https://www.hornbach.cz/p/lista-na-kabely-malpro-15x10-mm-2m-bila/6647360/
[profil-vnejsi]: https://www.hornbach.cz/p/ukoncovaci-profil-vnejsi-uhel-15x10-mm/6647272/
[profil-vnitrni]: https://www.hornbach.cz/p/ukoncovaci-profil-vnitrni-uhel-15x10-mm/6647265/
[profil-plochy]: https://www.hornbach.cz/p/ukoncovaci-profil-15x10mm-plochy-uhel/6647251/
[profil-t]: https://www.hornbach.cz/p/ukoncovaci-profil-t-kus-15x10-mm/6647258/
[profil-u]: https://www.hornbach.cz/p/ukoncovaci-profil-15x10-mm-bily-9003/6647353/
[wago-motor]: https://www.gme.cz/v/1501431/wago-256-402-svorkovnice-2pol-roztec-508mm-24a-320v-vstup-45-pruzina
[wago-baterie]: https://www.gme.cz/v/1499112/wago-256-404-svorkovnice-4pol-roztec-508mm-24a-320v-vstup-45-pruzina
[wago-hnizda]: https://www.gme.cz/v/1502769/wago-233-504-svorkovnice-4pol-roztec-254mm-6a-160v-vstup-45-pruzina
[wago-svorka]: https://www.gme.cz/v/1513875/wago-221-2411-svorka-bezsroubova-2pol-vodic-do-4mm2
[rj45]: https://www.hezkyden.cz/shop/adapter-rj45/
[vypinac]: https://www.gme.cz/v/1499828/mrs-201-2-c3-b-b-kolebkovy-spinac
[faston]: https://www.gme.cz/v/1498755/kss-pv2-5a-faston-na-kabel-48mm
[solar]: https://www.dexhal.cz/fotovoltaicky-panel-9v-1110ma-10w-solarni-clanek_z2900/
[n-mos]: https://www.gme.cz/v/1496204/diodes-bss138-7-f-unipolarni-tranzistor
[odpojovac]: https://www.tme.eu/en/details/ao3407a/smd-p-channel-transistors/alpha-omega-semiconductor/
[spinac]: https://www.tme.eu/cz/details/ao3401a/tranzistory-s-kanalem-p-smd/alpha-omega-semiconductor/
[akumulator]: https://www.levne-baterky.cz/Green-Cell-AGM-Baterie-6V-4Ah-d5516.htm
[ldo]: https://www.tme.eu/cz/details/mcp1702-3302e_to/stabilizatory-napeti-neregulovane-ldo/microchip-technology/
[master]: https://botland.cz/lora-lorawan/19267-lora-e5-mini-stm32wle5jc-modul-lorawan-868-915-mhz-seeedstudio-113990939-5904422369026.html
[slave]: https://botland.cz/stm32-nucleo/18799-stm32-nucleo-l031k6-s-stm32l031k6-mcu-kompatibilni-s-arduino-nano-5904422364878.html
[programator]: https://www.laskakit.cz/st-link-v2-programator-stm8-stm32/
[h-mustek]: https://botland.cz/ovladace-stejnosmerneho-motoru/2695-drv8838-jednokanalovy-budic-motoru-11v-17a-pololu-2990-5903351244855.html
[motor]: https://dratek.cz/arduino-platforma/3197-stejnosmerny-motor-s-prevodovkou-dc-6v-20-rpm.html
[koncak]: https://www.laskakit.cz/omron-koncovy-spinac-pakovy-5a-125vac/
[ina226]: https://www.laskakit.cz/laskakit-ina226-sensor-pro-mereni-napeti--proudu-a-vykonu/
[tenzometr]: https://www.laskakit.cz/vazici-senzor-20kg-adc-modul-hx711/
[hx711]: https://www.laskakit.cz/ad-prevodnik-modul-24-bit-2-kanaly-hx711/
[sn65hvd72]: https://www.tme.eu/cz/details/sn65hvd72dr/integr-obvody-rs232-rs422-rs485/texas-instruments/
[prepinac]: https://www.gme.cz/v/1498853/connfly-dip-04-blue-dip-prepinac-4pol
[odpor-1M]: https://dratek.cz/arduino-platforma/7658-rezistor-1m-0.25-w-1.html
[odpor-330k]: https://dratek.cz/arduino-platforma/174965-metalizovany-rezistor-330k-0-25w-1.html
[odpor-120]: https://dratek.cz/arduino-platforma/148642-rezistor-120r-0.25-w-1.html
[kondik-1u]: https://www.gme.cz/v/1486151/hitano-ck-1u-50v-x7r-rm508-10-keramicky-kondenzator
[kondik-esr]: https://www.tme.eu/cz/details/ed1e470mnn0511u/elektrolyticke-kondenzatory-tht/elite/
[so8]: https://dratek.cz/arduino-platforma/1046-dps-adapter-sop8-so8-soic8-na-dip8.html
[sot23]: https://www.hezkyden.cz/shop/smd-adapter-sot23/
[pole]: https://www.laskakit.cz/velke-nepajive-kontaktni-pole-s-napajecimi-svorkami-2860-pinu/
[dvirka]: https://allegro.cz/produkt/penene-pvc-bile-pcw-pvc-8mm-na-miru-01278396-27c1-4066-92e1-551ca5185488?offerId=10795365198
[drazka]: https://www.hornbach.cz/p/u-profil-hlinik-stribrny-eloxovany-15x15x1-5-mm-1-m/10346788/
[oko]: https://www.hornbach.cz/p/oko-s-metrickym-zavitem-m5x20-mm-nerez-ocel-a2-1-ks/12120479/
[provazek]: https://www.hornbach.cz/p/stavebni-provazek-2-mm-50-m-cerveny/5040757/
[hnizdo]: https://www.lihneme.cz/plastova-snaskova-hnizda/hf44x37x50-zelene/
[osb]: https://www.hornbach.cz/conf/osb-deska-kronospan-osb-3-f0-12-x-1250-x-2500-mm-nebrousena/3880511/
[sroub-m5x30]: https://www.prumex.cz/sroub-zapustny-inbus-din-7991-m5x30-nerez-a2/
[sroub-m5x25]: https://www.prumex.cz/sroub-zapustny-inbus-din-7991-m5x25-nerez-a2/
[sroub-m5x16]: https://www.prumex.cz/sroub-sestihranny-cely-zavit-din-933-m5x16-nerez-a2-70/
[sroub-m3x6]: https://www.prumex.cz/sroub-s-drazkou-phillips-din-7985-m3x6-nerez-a2/
[cervik]: https://www.hornbach.cz/p/staveci-sroub-s-vnitrnim-sestihranem-a-hrotem-m5x6-mm-nerez-ocel-a4-1-ks/12120029/
[matice-m5]: https://www.prumex.cz/matice-din-934-m5-nerez-a2/
[matice-samojistna]: https://www.prumex.cz/matice-samojistna-nizka-din-985-m5-nerez-a2/
[matice-kloboukova]: https://www.hornbach.cz/p/kloboukova-matice-din-1587-m5-mosaz-1-ks/3830903/
[podlozka]: https://www.prumex.cz/podlozka-plocha-din-125a-m5-nerezova-ocel-a2-5-3x10x1/
