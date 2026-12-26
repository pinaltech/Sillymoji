"""Subdivision (ISO 3166-2) tag-sequence flags for the Extended set: U+1F3F4 + tag letters + U+E007F  ->  extended/10-flags/<stem>.svg (flat, like src/10-flags)

Policy: only regions that actually have a flag are included (no flag -> no emoji): e.g. Indian states, Danish/Icelandic regions,
El Salvador/Honduras/Guatemala departments and most Caribbean parishes/districts are deliberately absent.

Usage: python3 scripts/flags/gen_subdiv.py [code-or-name-substring ...]     (no args = every region defined below)

Designs are traced from Wikimedia Commons (fetch_commons.py -> subdiv_traced.json) and redrawn here with the same waving-cloth kit as the
country flags (flaglib.build).  To add a region: add it to REGIONS, fetch and trace its flag, then run this script.
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen_lane_A  # noqa: F401  (registers the brown, pine, silver ... ramps)
import emblem
import flaglib
from flaglib import X0, Y0, W, H, dens

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
flaglib.OUT = os.path.join(ROOT, "src", "extended", "10-flags")
flaglib.GRAD.update({
    "orange": ["#FFB36B", "#FF8A3D", "#E8602A"],
    "purple": ["#C58CFF", "#8E4BDB", "#5E2AA8"],
    "teal": ["#5CE0D0", "#1FB2A6", "#0D7F85"],
    "rose": ["#FFC2D6", "#FF7BA6", "#D6457A"],
    "lime": ["#F0FF9C", "#B6EB3F", "#5CC24A"],
})
# (country prefix, "region:Name;...") in catalogue order
REGIONS = [
    ("us", "al:Alabama;ak:Alaska;az:Arizona;ar:Arkansas;ca:California;co:Colorado;ct:Connecticut;de:Delaware;fl:Florida;ga:Georgia;hi:Hawaii;id:Idaho;il:Illinois;in:Indiana;ia:Iowa;ks:Kansas;ky:Kentucky;la:Louisiana;me:Maine;md:Maryland;ma:Massachusetts;mi:Michigan;mn:Minnesota;ms:Mississippi;mo:Missouri;mt:Montana;ne:Nebraska;nv:Nevada;nh:New Hampshire;nj:New Jersey;nm:New Mexico;ny:New York;nc:North Carolina;nd:North Dakota;oh:Ohio;ok:Oklahoma;or:Oregon;pa:Pennsylvania;ri:Rhode Island;sc:South Carolina;sd:South Dakota;tn:Tennessee;tx:Texas;ut:Utah;vt:Vermont;va:Virginia;wa:Washington;wv:West Virginia;wi:Wisconsin;wy:Wyoming;dc:Washington DC"),
    ("ca", "ab:Alberta;bc:British Columbia;mb:Manitoba;nb:New Brunswick;nl:Newfoundland and Labrador;ns:Nova Scotia;nt:Northwest Territories;nu:Nunavut;on:Ontario;pe:Prince Edward Island;qc:Quebec;sk:Saskatchewan;yt:Yukon"),
    ("au", "act:Australian Capital Territory;nsw:New South Wales;nt:Northern Territory;qld:Queensland;sa:South Australia;tas:Tasmania;vic:Victoria;wa:Western Australia"),
    ("de", "bw:Baden-Wuerttemberg;by:Bavaria;be:Berlin;bb:Brandenburg;hb:Bremen;hh:Hamburg;he:Hesse;mv:Mecklenburg-Western Pomerania;ni:Lower Saxony;nw:North Rhine-Westphalia;rp:Rhineland-Palatinate;sl:Saarland;sn:Saxony;st:Saxony-Anhalt;sh:Schleswig-Holstein;th:Thuringia"),
    ("at", "1:Burgenland;2:Carinthia;3:Lower Austria;4:Upper Austria;5:Salzburg;6:Styria;7:Tyrol;8:Vorarlberg;9:Vienna"),
    ("ch", "zh:Zurich;be:Bern;lu:Lucerne;ur:Uri;sz:Schwyz;ow:Obwalden;nw:Nidwalden;gl:Glarus;zg:Zug;fr:Fribourg;so:Solothurn;bs:Basel-Stadt;bl:Basel-Landschaft;sh:Schaffhausen;ar:Appenzell Ausserrhoden;ai:Appenzell Innerrhoden;sg:St. Gallen;gr:Graubuenden;ag:Aargau;tg:Thurgau;ti:Ticino;vd:Vaud;vs:Valais;ne:Neuchatel;ge:Geneva;ju:Jura"),
    ("gb", "nir:Northern Ireland"),
    ("ie", "c:Connacht;l:Leinster;m:Munster;u:Ulster"),
    ("be", "bru:Brussels-Capital Region;vlg:Flanders;wal:Wallonia"),
    ("nl", "dr:Drenthe;fl:Flevoland;fr:Friesland;ge:Gelderland;gr:Groningen;li:Limburg;nb:North Brabant;nh:North Holland;ov:Overijssel;ut:Utrecht;ze:Zeeland;zh:South Holland"),
    ("es", "an:Andalusia;ar:Aragon;as:Asturias;cb:Cantabria;ce:Ceuta;cl:Castile and Leon;cm:Castilla-La Mancha;cn:Canary Islands;ct:Catalonia;ex:Extremadura;ga:Galicia;ib:Balearic Islands;mc:Murcia;md:Madrid;me:Melilla;nc:Navarre;pv:Basque Country;ri:La Rioja;vc:Valencia"),
    ("it", "21:Piedmont;23:Aosta Valley;25:Lombardy;32:Trentino-South Tyrol;34:Veneto;36:Friuli-Venezia Giulia;42:Liguria;45:Emilia-Romagna;52:Tuscany;55:Umbria;57:Marche;62:Lazio;65:Abruzzo;67:Molise;72:Campania;75:Apulia;77:Basilicata;78:Calabria;82:Sicily;88:Sardinia"),
    ("fr", "ara:Auvergne-Rhone-Alpes;bfc:Bourgogne-Franche-Comte;bre:Brittany;cvl:Centre-Val de Loire;cor:Corsica;hdf:Hauts-de-France;idf:Ile-de-France;nor:Normandy;naq:Nouvelle-Aquitaine;occ:Occitania;pdl:Pays de la Loire;pac:Provence-Alpes-Cote d'Azur"),
    ("br", "ac:Acre;al:Alagoas;ap:Amapa;am:Amazonas;ba:Bahia;ce:Ceara;df:Federal District;es:Espirito Santo;go:Goias;ma:Maranhao;mt:Mato Grosso;ms:Mato Grosso do Sul;mg:Minas Gerais;pa:Para;pb:Paraiba;pr:Parana;pe:Pernambuco;pi:Piaui;rj:Rio de Janeiro;rn:Rio Grande do Norte;rs:Rio Grande do Sul;ro:Rondonia;rr:Roraima;sc:Santa Catarina;sp:Sao Paulo;se:Sergipe;to:Tocantins"),
    ("ar", "c:Buenos Aires City;b:Buenos Aires Province;k:Catamarca;h:Chaco;u:Chubut;x:Cordoba;w:Corrientes;e:Entre Rios;p:Formosa;y:Jujuy;l:La Pampa;f:La Rioja;m:Mendoza;n:Misiones;q:Neuquen;r:Rio Negro;a:Salta;j:San Juan;d:San Luis;z:Santa Cruz;s:Santa Fe;g:Santiago del Estero;v:Tierra del Fuego;t:Tucuman"),
    ("jp", "01:Hokkaido;02:Aomori;03:Iwate;04:Miyagi;05:Akita;06:Yamagata;07:Fukushima;08:Ibaraki;09:Tochigi;10:Gunma;11:Saitama;12:Chiba;13:Tokyo;14:Kanagawa;15:Niigata;16:Toyama;17:Ishikawa;18:Fukui;19:Yamanashi;20:Nagano;21:Gifu;22:Shizuoka;23:Aichi;24:Mie;25:Shiga;26:Kyoto;27:Osaka;28:Hyogo;29:Nara;30:Wakayama;31:Tottori;32:Shimane;33:Okayama;34:Hiroshima;35:Yamaguchi;36:Tokushima;37:Kagawa;38:Ehime;39:Kochi;40:Fukuoka;41:Saga;42:Nagasaki;43:Kumamoto;44:Oita;45:Miyazaki;46:Kagoshima;47:Okinawa"),
    ("ru", "ad:Adygea;al:Altai Republic;alt:Altai Krai;amu:Amur Oblast;ark:Arkhangelsk Oblast;ast:Astrakhan Oblast;ba:Bashkortostan;bel:Belgorod Oblast;bry:Bryansk Oblast;bu:Buryatia;ce:Chechnya;che:Chelyabinsk Oblast;chu:Chukotka;cu:Chuvashia;da:Dagestan;in:Ingushetia;irk:Irkutsk Oblast;iva:Ivanovo Oblast;kb:Kabardino-Balkaria;kgd:Kaliningrad Oblast;kl:Kalmykia;klu:Kaluga Oblast;kam:Kamchatka Krai;kc:Karachay-Cherkessia;kr:Karelia;kem:Kemerovo Oblast;kha:Khabarovsk Krai;kk:Khakassia;khm:Khanty-Mansi Autonomous Okrug;kir:Kirov Oblast;ko:Komi Republic;kos:Kostroma Oblast;kda:Krasnodar Krai;kya:Krasnoyarsk Krai;kgn:Kurgan Oblast;krs:Kursk Oblast;len:Leningrad Oblast;lip:Lipetsk Oblast;mag:Magadan Oblast;me:Mari El;mo:Mordovia;mos:Moscow Oblast;mow:Moscow;mur:Murmansk Oblast;nen:Nenets Autonomous Okrug;niz:Nizhny Novgorod Oblast;ngr:Novgorod Oblast;nvs:Novosibirsk Oblast;oms:Omsk Oblast;ore:Orenburg Oblast;orl:Oryol Oblast;pnz:Penza Oblast;per:Perm Krai;pri:Primorsky Krai;psk:Pskov Oblast;ros:Rostov Oblast;rya:Ryazan Oblast;sa:Sakha (Yakutia);sak:Sakhalin Oblast;sam:Samara Oblast;spe:Saint Petersburg;sar:Saratov Oblast;se:North Ossetia-Alania;smo:Smolensk Oblast;sta:Stavropol Krai;sve:Sverdlovsk Oblast;tam:Tambov Oblast;ta:Tatarstan;tom:Tomsk Oblast;tul:Tula Oblast;ty:Tuva;tve:Tver Oblast;tyu:Tyumen Oblast;ud:Udmurtia;uly:Ulyanovsk Oblast;vla:Vladimir Oblast;vgg:Volgograd Oblast;vlg:Vologda Oblast;vor:Voronezh Oblast;yan:Yamalo-Nenets Autonomous Okrug;yar:Yaroslavl Oblast;yev:Jewish Autonomous Oblast;zab:Zabaykalsky Krai"),
    ("no", "03:Oslo;11:Rogaland;15:More og Romsdal;18:Nordland;42:Agder;46:Vestland;50:Trondelag"),
    ("fi", "01:Aland;02:South Karelia;03:South Ostrobothnia;04:South Savo;05:Kainuu;06:Kanta-Hame;07:Central Ostrobothnia;08:Central Finland;09:Kymenlaakso;11:Pirkanmaa;13:North Karelia;15:North Savo;16:Paijat-Hame;17:Satakunta;18:Uusimaa;19:Southwest Finland"),
    ("pl", "02:Lower Silesia;04:Kuyavian-Pomeranian;06:Lublin;08:Lubusz;10:Lodz;12:Lesser Poland;14:Masovian;16:Opole;18:Subcarpathian;20:Podlaskie;22:Pomeranian;24:Silesian;26:Swietokrzyskie;28:Warmian-Masurian;30:Greater Poland;32:West Pomeranian"),
    ("bo", "b:Beni;c:Cochabamba;h:Chuquisaca;l:La Paz;n:Pando;o:Oruro;p:Potosi;s:Santa Cruz;t:Tarija"),
    ("cl", "ai:Aysen;an:Antofagasta;ap:Arica and Parinacota;ar:Araucania;at:Atacama;bi:Biobio;co:Coquimbo;li:OHiggins;ll:Los Lagos;lr:Los Rios;ma:Magallanes;ml:Maule;nb:Nuble;rm:Santiago Metropolitan;ta:Tarapaca;vs:Valparaiso"),
    ("co", "ama:Amazonas;ant:Antioquia;ara:Arauca;atl:Atlantico;bol:Bolivar;boy:Boyaca;cal:Caldas;caq:Caqueta;cas:Casanare;cau:Cauca;ces:Cesar;cho:Choco;cor:Cordoba;cun:Cundinamarca;dc:Bogota;gua:Guainia;guv:Guaviare;hui:Huila;lag:La Guajira;mag:Magdalena;met:Meta;nar:Narino;nsa:Norte de Santander;put:Putumayo;qui:Quindio;ris:Risaralda;sap:San Andres and Providencia;san:Santander;suc:Sucre;tol:Tolima;vac:Valle del Cauca;vau:Vaupes;vid:Vichada"),
    ("cr", "a:Alajuela;c:Cartago;g:Guanacaste;h:Heredia;l:Limon;p:Puntarenas;sj:San Jose"),
    ("ec", "a:Azuay;b:Bolivar;c:Carchi;d:Orellana;e:Esmeraldas;f:Canar;g:Guayas;h:Chimborazo;i:Imbabura;l:Loja;m:Manabi;n:Napo;o:El Oro;p:Pichincha;r:Los Rios;s:Morona-Santiago;sd:Santo Domingo de los Tsachilas;se:Santa Elena;t:Tungurahua;u:Sucumbios;w:Galapagos;x:Cotopaxi;y:Pastaza;z:Zamora-Chinchipe"),
    ("pa", "1:Bocas del Toro;2:Cocle;3:Colon;4:Chiriqui;5:Darien;6:Herrera;7:Los Santos;9:Veraguas;10:West Panama;em:Embera;ky:Guna Yala;nb:Ngabe-Bugle;nt:Naso Tjer Di"),
    ("py", "1:Concepcion;2:San Pedro;3:Cordillera;4:Guaira;5:Caaguazu;6:Caazapa;7:Itapua;8:Misiones;9:Paraguari;10:Alto Parana;11:Central;12:Neembucu;13:Amambay;14:Canindeyu;15:Presidente Hayes;16:Alto Paraguay;19:Boqueron;asu:Asuncion"),
    ("pe", "ama:Amazonas;anc:Ancash;apu:Apurimac;are:Arequipa;aya:Ayacucho;caj:Cajamarca;cal:Callao;cus:Cusco;huv:Huancavelica;huc:Huanuco;ica:Ica;jun:Junin;lal:La Libertad;lam:Lambayeque;lim:Lima;lor:Loreto;mdd:Madre de Dios;moq:Moquegua;pas:Pasco;piu:Piura;pun:Puno;sam:San Martin;tac:Tacna;tum:Tumbes;uca:Ucayali"),
    ("uy", "ar:Artigas;ca:Canelones;cl:Cerro Largo;co:Colonia;du:Durazno;fs:Flores;fd:Florida;la:Lavalleja;ma:Maldonado;pa:Paysandu;rn:Rio Negro;rv:Rivera;ro:Rocha;sl:Salto;sj:San Jose;so:Soriano;tt:Treinta y Tres"),
    ("ve", "a:Capital District;b:Anzoategui;c:Apure;d:Aragua;e:Barinas;f:Bolivar;g:Carabobo;h:Cojedes;i:Falcon;j:Guarico;k:Lara;l:Merida;m:Miranda;n:Monagas;o:Nueva Esparta;p:Portuguesa;r:Sucre;s:Tachira;t:Trujillo;u:Yaracuy;v:Zulia;x:La Guaira;y:Delta Amacuro;z:Amazonas"),
    ("tt", "tob:Tobago"),
    ("gd", "10:Southern Grenadine Islands"),
    ("kn", "n:Nevis"),
    ("gb", "con:Cornwall;ken:Kent;ork:Orkney;zet:Shetland"),
    ("pt", "20:Azores;30:Madeira"),
    ("md", "ga:Gagauzia;sn:Transnistria"),
    ("ge", "ab:Abkhazia"),
    ("az", "nx:Nakhchivan"),
    ("rs", "vo:Vojvodina"),
    ("ba", "srp:Republika Srpska"),
    ("gr", "m:Crete;69:Mount Athos"),
    ("uz", "qr:Karakalpakstan"),
    ("iq", "kr:Kurdistan Region"),
    ("be", "van:Antwerp;vbr:Flemish Brabant;vli:Limburg;vov:East Flanders;vwv:West Flanders;wbr:Walloon Brabant;wht:Hainaut;wlg:Liege;wlx:Luxembourg;wna:Namur"),
    ("ua", "43:Crimea;71:Cherkasy Oblast;74:Chernihiv Oblast;77:Chernivtsi Oblast;12:Dnipropetrovsk Oblast;14:Donetsk Oblast;26:Ivano-Frankivsk Oblast;63:Kharkiv Oblast;65:Kherson Oblast;68:Khmelnytskyi Oblast;35:Kirovohrad Oblast;30:Kyiv;32:Kyiv Oblast;09:Luhansk Oblast;46:Lviv Oblast;48:Mykolaiv Oblast;51:Odesa Oblast;53:Poltava Oblast;56:Rivne Oblast;59:Sumy Oblast;61:Ternopil Oblast;05:Vinnytsia Oblast;07:Volyn Oblast;21:Zakarpattia Oblast;23:Zaporizhzhia Oblast;18:Zhytomyr Oblast;40:Sevastopol"),
    ("by", "br:Brest Region;ho:Gomel Region;hr:Grodno Region;ma:Mogilev Region;mi:Minsk Region;vi:Vitebsk Region;hm:Minsk"),
    ("hr", "01:Zagreb County;02:Krapina-Zagorje County;03:Sisak-Moslavina County;04:Karlovac County;05:Varazdin County;06:Koprivnica-Krizevci County;07:Bjelovar-Bilogora County;08:Primorje-Gorski Kotar County;09:Lika-Senj County;10:Virovitica-Podravina County;11:Pozega-Slavonia County;12:Brod-Posavina County;13:Zadar County;14:Osijek-Baranja County;15:Sibenik-Knin County;16:Vukovar-Syrmia County;17:Split-Dalmatia County;18:Istria County;19:Dubrovnik-Neretva County;20:Medimurje County;21:Zagreb"),
    ("cz", "10:Prague;20:Central Bohemian Region;31:South Bohemian Region;32:Plzen Region;41:Karlovy Vary Region;42:Usti nad Labem Region;51:Liberec Region;52:Hradec Kralove Region;53:Pardubice Region;63:Vysocina Region;64:South Moravian Region;71:Olomouc Region;72:Zlin Region;80:Moravian-Silesian Region"),
    ("sk", "bc:Banska Bystrica Region;bl:Bratislava Region;ki:Kosice Region;ni:Nitra Region;pv:Presov Region;tc:Trencin Region;ta:Trnava Region;zi:Zilina Region"),
    ("hu", "bk:Bacs-Kiskun;ba:Baranya;be:Bekes;bz:Borsod-Abauj-Zemplen;bu:Budapest;cs:Csongrad-Csanad;fe:Fejer;gs:Gyor-Moson-Sopron;hb:Hajdu-Bihar;he:Heves;jn:Jasz-Nagykun-Szolnok;ke:Komarom-Esztergom;no:Nograd;pe:Pest;so:Somogy;sz:Szabolcs-Szatmar-Bereg;to:Tolna;va:Vas;ve:Veszprem;za:Zala"),
    ("ee", "37:Harju County;39:Hiiu County;44:Ida-Viru County;49:Jogeva County;51:Jarva County;57:Laane County;59:Laane-Viru County;65:Polva County;67:Parnu County;70:Rapla County;74:Saare County;78:Tartu County;82:Valga County;84:Viljandi County;86:Voru County"),
    ("lt", "al:Alytus County;ku:Kaunas County;kl:Klaipeda County;mr:Marijampole County;pn:Panevezys County;sa:Siauliai County;ta:Taurage County;te:Telsiai County;ut:Utena County;vl:Vilnius County"),
    ("tw", "cha:Changhua County;cyi:Chiayi;cyq:Chiayi County;hsq:Hsinchu County;hsz:Hsinchu;hua:Hualien County;ila:Yilan County;kee:Keelung;khh:Kaohsiung;kin:Kinmen County;lie:Lienchiang County;mia:Miaoli County;nan:Nantou County;nwt:New Taipei;pen:Penghu County;pif:Pingtung County;txg:Taichung;tnn:Tainan;tpe:Taipei;ttt:Taitung County;tao:Taoyuan;yun:Yunlin County"),
    ("kr", "11:Seoul;26:Busan;27:Daegu;28:Incheon;29:Gwangju;30:Daejeon;31:Ulsan;50:Sejong;41:Gyeonggi Province;42:Gangwon Province;43:North Chungcheong;44:South Chungcheong;45:North Jeolla;46:South Jeolla;47:North Gyeongsang;48:South Gyeongsang;49:Jeju"),
    ("pk", "ba:Balochistan;kp:Khyber Pakhtunkhwa;pb:Punjab;sd:Sindh;jk:Azad Kashmir;gb:Gilgit-Baltistan"),
    ("lk", "1:Western Province;2:Central Province;3:Southern Province;4:Northern Province;5:Eastern Province;6:North Western Province;7:North Central Province;8:Uva Province;9:Sabaragamuwa Province"),
    ("my", "01:Johor;02:Kedah;03:Kelantan;04:Malacca;05:Negeri Sembilan;06:Pahang;07:Penang;08:Perak;09:Perlis;10:Selangor;11:Terengganu;12:Sabah;13:Sarawak;14:Kuala Lumpur;15:Labuan;16:Putrajaya"),
    ("id", "ac:Aceh;su:North Sumatra;sb:West Sumatra;ri:Riau;kr:Riau Islands;ja:Jambi;ss:South Sumatra;bb:Bangka Belitung Islands;be:Bengkulu;la:Lampung;jk:Jakarta;jb:West Java;bt:Banten;jt:Central Java;yo:Yogyakarta;ji:East Java;ba:Bali;nb:West Nusa Tenggara;nt:East Nusa Tenggara;kb:West Kalimantan;kt:Central Kalimantan;ks:South Kalimantan;ki:East Kalimantan;ku:North Kalimantan;sa:North Sulawesi;st:Central Sulawesi;sn:South Sulawesi;sg:Southeast Sulawesi;go:Gorontalo;sr:West Sulawesi;ma:Maluku;mu:North Maluku;pa:Papua;pb:West Papua"),
    ("ae", "az:Abu Dhabi;aj:Ajman;fu:Fujairah;sh:Sharjah;du:Dubai;rk:Ras Al Khaimah;uq:Umm Al Quwain"),
    ("za", "ec:Eastern Cape;fs:Free State;gp:Gauteng;kzn:KwaZulu-Natal;lp:Limpopo;mp:Mpumalanga;nc:Northern Cape;nw:North West;wc:Western Cape"),
    ("ng", "ab:Abia;ad:Adamawa;ak:Akwa Ibom;an:Anambra;ba:Bauchi;by:Bayelsa;be:Benue;bo:Borno;cr:Cross River;de:Delta;ed:Edo;ek:Ekiti;en:Enugu;fc:Federal Capital Territory;go:Gombe;im:Imo;ji:Jigawa;kn:Kano;ke:Kebbi;ko:Kogi;kw:Kwara;la:Lagos;na:Nasarawa;ni:Niger;og:Ogun;on:Ondo;os:Osun;oy:Oyo;pl:Plateau;ri:Rivers;so:Sokoto;yo:Yobe;za:Zamfara"),
    ("et", "aa:Addis Ababa;af:Afar;am:Amhara;be:Benishangul-Gumuz;dd:Dire Dawa;ga:Gambela;ha:Harari;or:Oromia;sn:Southern Nations;so:Somali;ti:Tigray;si:Sidama;sw:South West Ethiopia"),
    ("km", "a:Anjouan;g:Grande Comore;m:Moheli"),
    ("mu", "ro:Rodrigues"),
    ("st", "p:Principe"),
    ("ph", "abr:Abra;agn:Agusan del Norte;ags:Agusan del Sur;akl:Aklan;alb:Albay;ant:Antique;apa:Apayao;aur:Aurora;bas:Basilan;ban:Bataan;btn:Batanes;ben:Benguet;bil:Biliran;bul:Bulacan;can:Camarines Norte;cas:Camarines Sur;cam:Camiguin;cap:Capiz;cat:Catanduanes;cav:Cavite;ceb:Cebu;nco:Cotabato;com:Davao de Oro;dav:Davao del Norte;das:Davao del Sur;dvo:Davao Occidental;dao:Davao Oriental;din:Dinagat Islands;gui:Guimaras;ifu:Ifugao;iln:Ilocos Norte;ils:Ilocos Sur;ili:Iloilo;isa:Isabela;kal:Kalinga;lun:La Union;lan:Lanao del Norte;mad:Marinduque;mas:Masbate;mdc:Mindoro Occidental;mdr:Mindoro Oriental;mgn:Maguindanao del Norte;mgs:Maguindanao del Sur;msc:Misamis Occidental;msr:Misamis Oriental;mou:Mountain Province;nec:Negros Occidental;ner:Negros Oriental;nsa:Northern Samar;nue:Nueva Ecija;nuv:Nueva Vizcaya;plw:Palawan;pam:Pampanga;pan:Pangasinan;que:Quezon;qui:Quirino;riz:Rizal;rom:Romblon;wsa:Samar;sar:Sarangani;sig:Siquijor;slu:Sulu;sun:Surigao del Norte;sur:Surigao del Sur;tar:Tarlac;taw:Tawi-Tawi;zmb:Zambales;zan:Zamboanga del Norte;zas:Zamboanga del Sur;zsi:Zamboanga Sibugay;btg:Batangas;boh:Bohol;buk:Bukidnon;cag:Cagayan;las:Lanao del Sur;lag:Laguna;eas:Eastern Samar;ley:Leyte;sor:Sorsogon;sco:South Cotabato;sle:Southern Leyte;suk:Sultan Kudarat"),
    ("ke", "01:Baringo;02:Bomet;03:Bungoma;04:Busia;05:Elgeyo-Marakwet;06:Embu;07:Garissa;08:Homa Bay;09:Isiolo;10:Kajiado;11:Kakamega;12:Kericho;13:Kiambu;14:Kilifi;15:Kirinyaga;16:Kisii;20:Laikipia;21:Lamu;22:Machakos;23:Makueni;24:Mandera;25:Marsabit;27:Migori;28:Mombasa;29:Muranga;30:Nairobi City;34:Nyamira;35:Nyandarua;36:Nyeri;37:Samburu;39:Taita-Taveta;40:Tana River;42:Trans Nzoia;43:Turkana;44:Uasin Gishu;45:Vihiga;46:Wajir"),
    ("mx", "agu:Aguascalientes;bcn:Baja California;bcs:Baja California Sur;cam:Campeche;chp:Chiapas;chh:Chihuahua;cmx:Mexico City;coa:Coahuila;col:Colima;dur:Durango;gua:Guanajuato;gro:Guerrero;hid:Hidalgo;mex:State of Mexico;mic:Michoacan;mor:Morelos;nay:Nayarit;nle:Nuevo Leon;oax:Oaxaca;pue:Puebla;que:Queretaro;roo:Quintana Roo;slp:San Luis Potosi;sin:Sinaloa;son:Sonora;tab:Tabasco;tam:Tamaulipas;ver:Veracruz;zac:Zacatecas;jal:Jalisco;tla:Tlaxcala"),
    ("se", "ab:Stockholm County;ac:Vasterbotten County;bd:Norrbotten County;c:Uppsala County;d:Sodermanland County;e:Ostergotland County;f:Jonkoping County;g:Kronoberg County;h:Kalmar County;i:Gotland County;k:Blekinge County;m:Skane County;n:Halland County;o:Vastra Gotaland County;s:Varmland County;t:Orebro County;u:Vastmanland County;w:Dalarna County;x:Gavleborg County;y:Vasternorrland County;z:Jamtland County"),
    ("no", "34:Innlandet;39:Vestfold;40:Telemark;56:Finnmark"),
    ("pg", "nsb:Bougainville"),
]
REG = [(prefix + code, name) for prefix, regions in REGIONS for code, name in (item.split(":", 1) for item in regions.split(";"))]


# ================================================================ traced designs (Wikimedia Commons flag geometry redrawn in the cloth kit)
import colorsys, json
TRACED_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "subdiv_traced.json")
TRACED = json.load(open(TRACED_PATH)) if os.path.exists(TRACED_PATH) else {}
_CK = {}


def _hex(h):
    return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))


def _tohex(r, g, b):
    return "#%02X%02X%02X" % tuple(max(0, min(255, round(v * 255))) for v in (r, g, b))


# Commons colours are print-accurate and read dull next to the RGI cloth kit (§13.5), so traced fills snap to
# the shared flag ramps when close in hue and lightness, and otherwise get a ramp lifted to the same vibrancy.
SNAP = ("red", "green", "gold", "navy", "sky", "cobalt", "saffron", "wine", "amber")


def _hls(hx):
    return colorsys.rgb_to_hls(*[v / 255 for v in _hex(hx)])


def _lift(l):
    return l + (0.5 - l) * 0.3


def _snap(h, l, s_):
    best, bd, raw, l = None, 1.0, l, _lift(l)
    for k in SNAP:
        hk, lk, sk = _hls(flaglib.GRAD[k][1])
        # the maroon and brown ramps are only for colours that really are that dark
        if k in ("wine", "amber") and raw > 0.32:
            continue
        dh = min(abs(h - hk), 1 - abs(h - hk)) * 360
        d = (dh / 18) ** 2 + ((l - lk) / 0.26) ** 2
        if d < bd:
            best, bd = k, d
    return best


def _lch(hx):
    """CIELAB lightness, chroma and hue angle: colour names follow these, not the HLS values."""
    r, g, b = (v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in (c / 255 for c in _hex(hx)))
    x, y, z = (v ** (1 / 3) if v > 0.008856 else 7.787 * v + 16 / 116 for v in
               ((0.4124 * r + 0.3576 * g + 0.1805 * b) / 0.95047, 0.2126 * r + 0.7152 * g + 0.0722 * b, (0.0193 * r + 0.1192 * g + 0.9505 * b) / 1.08883))
    a, b = 500 * (x - y), 200 * (y - z)
    return 116 * y - 16, math.hypot(a, b), math.degrees(math.atan2(b, a)) % 360


def _named(hx, k):
    """Correct a snap that would change the name of the colour (navy, maroon, brown or tan)."""
    l, c, h = _lch(hx)
    if k == "sky" and l < 37:
        return None if h < 275 else "navy" if l < 32.5 else "cobalt"
    if k == "cobalt" and l > 62:
        return None         # a light blue: `cobalt` is 26 darker, so it takes a ramp of its own
    if k is None and l < 11.5 and c > 45 and 300 < h < 306.5:
        return "navy"       # like #000066: a ramp of its own would come out darker than any national flag
    if k == "red" and l < 37 and c < 62 or k == "red" and l < 32:
        return "wine"
    if k == "amber" or k == "saffron" and l < 54.5 and 45 < h < 80 and c < 56:
        return "brown"
    if k == "saffron" and l < 59 and 52 < h < 78:
        return "amber"
    if k == "gold" and (l < 50 or c > 50 and h > 100 and l < 85):
        return "tan" if h > 100 else None
    if k == "saffron" and (c < 50 or c < 57 and l < 72):
        # a dull print of heraldic gold is lifted like any other colour; only fur, skin and buff stay as pale as they are
        return None if h > 78 and c > 30 else "tan"
    return k


def ckey(hx):
    """Map an arbitrary flag colour to a ramp key; called per flag, `_CK` is reset in `build_one`."""
    if hx in _CK:
        return _CK[hx]
    h, l, s_ = _hls(hx)
    chroma = (max(_hex(hx)) - min(_hex(hx))) / 255
    if l < 0.17 and chroma < 0.17:      # deep navy and bottle green are still colours, not black
        k = "ink"
    elif l > 0.9 and (s_ < 0.3 or chroma < 0.08):
        k = "pearl"
    elif s_ < 0.1:
        k = "silver" if l > 0.45 else "ink"
    else:
        for src, k2 in _CK.items():
            if k2 not in ("ink", "pearl", "silver") and sum((a - b_) ** 2 for a, b_ in zip(_hex(hx), _hex(src))) < 28 ** 2:
                _CK[hx] = k2
                return k2
        k = _named(hx, _snap(h, l, s_) if s_ >= 0.35 and l <= 0.8 else None)
        # two distinct source colours must not collapse into one ramp inside a single flag
        if k in (None, "tan") or k in _CK.values():
            tan, k = k == "tan", "t" + hx[1:].upper()
            # pastels and tints are already light; lifting them would turn them into saturated mid-tones
            s2, l2 = (s_, l) if l > 0.8 else (max(s_, min(0.88, s_ * 1.2 + 0.12)), min(0.68, max(0.24 if l < 0.17 else 0.32, _lift(l))))
            if tan:
                s2, l2 = s_, l
            elif 100 < _lch(hx)[2] < 170 and _lch(_tohex(*colorsys.hls_to_rgb(h, l2, s2)))[1] > 70:
                # a plain green is far from the bluish `green` ramp; lifting its saturation as well makes it neon
                s2, l2 = min(s2, max(0.55, min(s_, 0.75))), max(l2, min(l, 0.8))
            core = colorsys.hls_to_rgb(h, l2, s2)
            hi = colorsys.hls_to_rgb(h, min(0.94, l2 + 0.14), s2 * 0.92)
            lo = colorsys.hls_to_rgb((h - 0.015) % 1, max(0.12, l2 - 0.13), min(1, s2 * 1.05))
            flaglib.GRAD[k] = [_tohex(*hi), _tohex(*core), _tohex(*lo)]
    _CK[hx] = k
    return k


# a small emblem on the first layers must not take the ramp that a whole stripe needs
# near-black blue: `navy` is far too light for it, and a lifted ramp comes out violet
flaglib.GRAD["midnight"] = ["#33439E", "#212C74", "#1A1B52"]
RAMPS = {"vem": {"#f7d117": "gold"}, "idyo": {"#000055": "midnight"}, "idpa": {"#000055": "midnight"}}
# layers that contain a hairline drawn round the source image rather than part of the design
FRAMES = {("fi19", 2), ("it55", 1), ("rumur", 1), ("uypa", 1)}
DRAWN_EDGE = {"cabc", "ruvor"}      # ink drawings run off the cloth: rim_cuts() would bend their lines
PLUM_HEM = {"bevbr", "clrm", "idyo", "idpa"}      # cloths that are plum or midnight blue edge to edge need the stronger hem (spec 13.1)
TAPER = {"fi19": 0.663}      # share of its height a streamer loses towards the fly


def traced_layers(code):
    out, base = [], None
    squeeze = max(1.0, TRACED[code][0]["aspect"] / (W / H)) if TRACED[code][0]["aspect"] > 3 else 1.0
    for i, ly in enumerate(TRACED[code]):
        key = ckey(ly["fill"])
        polys = []
        for pl in ly["polys"]:
            if (code, i) in FRAMES and max(x for x, _ in pl) - min(x for x, _ in pl) > 0.5:
                continue
            # a long streamer shows its hoist end at true scale; the rest runs off the fly
            tp = TAPER.get(code, 0)
            pts = [(X0 + W * min(1.02, x * squeeze), Y0 + H * (0.5 + (y - 0.5) / (1 - tp * x))) for x, y in pl]
            if len(pts) > 1 and pts[0] == pts[-1]:
                pts = pts[:-1]
            if len(pts) >= 3:
                polys.append(dens(pts, 2.4))
        if not polys:
            continue
        full = len(ly["polys"]) == 1 and len(ly["polys"][0]) <= 5 and all(-0.01 <= x <= 1.01 and -0.01 <= y <= 1.01 for x, y in ly["polys"][0]) and \
            (max(x for x, _ in ly["polys"][0]) - min(x for x, _ in ly["polys"][0])) > 0.98 and (max(y for _, y in ly["polys"][0]) - min(y for _, y in ly["polys"][0])) > 0.98
        if i == 0 and full:
            base = key
            continue
        if ly.get("wave"):      # a panel or building that stays on the wave while the charges settle
            polys = flaglib.Field(polys)
        if len(polys) == 1:
            out.append((flaglib.Field(polys[0]) if isinstance(polys, flaglib.Field) else polys[0], key, None))
        else:
            out.append((polys, key, None, "m", ly.get("rule", "nonzero")))
    return out, (base or (out[0][1] if out else "pearl"))


def _inside(p, polys, rule):
    x, y = p
    n = 0
    for ps in polys:
        for (xa, ya), (xb, yb) in zip(ps, ps[1:] + ps[:1]):
            if (ya > y) != (yb > y) and x < xa + (y - ya) * (xb - xa) / (yb - ya):
                n += 1 if yb > ya else -1
    return n % 2 == 1 if rule == "evenodd" else n != 0


def light_edges(layers, base):
    """Let the cloth's own base be the lightest thing under its outline (spec 13.1).

    A darker base under a white or lighter field shows as a hairline there.  It becomes a layer with those fields cut out of it:
    even-odd with a frame wider than anything on the cloth, so no edge of it falls on the outline.  The base is then white if a
    white field reaches the outline, or else the lighter colour with the longest share of it; a second light colour stays as it is.
    """
    if base == "pearl":
        return layers, base
    subs = [(emblem.subs(it[0]), it[4] if len(it) > 4 else "nonzero", it[1]) for it in layers]
    edge = [i for i, (polys, _, _) in enumerate(subs) if any(_on_edge(emblem.bbox(p)) for p in polys)]
    e, rim = 0.4, []
    for a, b in (((X0, Y0), (X0 + W, Y0)), ((X0 + W, Y0), (X0 + W, Y0 + H)), ((X0 + W, Y0 + H), (X0, Y0 + H)), ((X0, Y0 + H), (X0, Y0))):
        k = int(math.dist(a, b))
        rim += [(min(max(a[0] + (b[0] - a[0]) * j / k, X0 + e), X0 + W - e), min(max(a[1] + (b[1] - a[1]) * j / k, Y0 + e), Y0 + H - e)) for j in range(k)]
    top = [next((i for i in reversed(edge) if _inside(p, *subs[i][:2])), None) for p in rim]
    # gold and paler: a mid colour would show under a dark field as much as the dark one does under it
    dark = _lch(flaglib.GRAD[base][1])[0]
    runs, light = [], {i for i in edge if subs[i][2] == "pearl" or _lch(flaglib.GRAD[subs[i][2]][1])[0] > max(72, dark + 12)}
    start = next((j for j in range(len(top)) if top[j] != top[j - 1]), 0)
    for i in top[start:] + top[:start]:
        if runs and runs[-1][0] == i:
            runs[-1][1] += 1
        else:
            runs.append([i, 1])
    length = {}
    for i, n in runs:
        if i in light and n > 30:
            length[subs[i][2]] = length.get(subs[i][2], 0) + n
    if not length:
        return layers, base
    under = "pearl" if "pearl" in length else max(length, key=length.get)
    fields = sorted({i for i, n in runs if i in light and n > 30 and subs[i][2] == under})
    # where coloured fields overlap, even-odd would bring the base back
    spots = [(X0 + W * (i + 0.5) / 58, Y0 + H * (j + 0.5) / 36) for i in range(58) for j in range(36)]
    if under != "pearl" and any(sum(_inside(p, *subs[i][:2]) for i in fields) > 1 for p in spots):
        return layers, base
    frame = [(X0 - 60, Y0 - 60), (X0 + W + 60, Y0 - 60), (X0 + W + 60, Y0 + H + 60), (X0 - 60, Y0 + H + 60)]
    out = [([frame] + [p for i in fields for p in subs[i][0]], base, None, "m", "evenodd")]
    for i, it in enumerate(layers):
        if i in fields and all(subs[j][2] == under for j in range(i)):
            continue        # nothing else lies under it: the base itself is this field
        out.append(it)
    return out, under


def rim_cuts(layers, base):
    """Take every darker layer away where a lighter field covers it along the cloth's outline (spec 12.10).

    Traced stripes are nested: the red one of a white-red-gold flag runs on under the white one, and its colour shows as a dashed
    hairline above it.  Each such layer loses a strip 2px deep under the field, even-odd, and the strip runs far off the cloth so that
    no edge of it falls on the outline.  A dark base under a mid colour (red on black) becomes such a layer itself, over pearl.
    """
    depth, off = 2.0, 60.0
    light = {k: _lch(flaglib.GRAD[k][1])[0] for k in {it[1] for it in layers} | {base}}
    # the hoist and fly edges lie on whole pixels at 128px and show nothing; only the wavy ones do
    sides = [lambda t, d: (t, Y0 + d), lambda t, d: (t, Y0 + H - d)]

    def far(p):
        x, y = p
        return x, y - 80 if y < Y0 + 0.4 else y + 80 if y > Y0 + H - 0.4 else y

    def shapes(ls):
        return [(emblem.subs(it[0]), it[4] if len(it) > 4 else "nonzero", it[1]) for it in ls]

    def tops(subs):
        # only pieces that come near the outline are worth testing
        near = [(i, [p for p in polys if _on_edge(emblem.bbox(p))], rule) for i, (polys, rule, _) in enumerate(subs)][::-1]
        near = [n for n in near if n[1]]
        return [[(t, *(next((i for i, polys, rule in near if _inside(at(t, d), polys, rule)), -1) for d in (0.4, depth + 0.6)))
                 for t in (X0 + 0.5 + i for i in range(int(W)))] for at in sides]

    def runs(hits):
        out = []
        for t in hits:
            if out and t - out[-1][1] < 1.5:
                out[-1][1] = t
            else:
                out.append([t, t])
        return [r for r in out if r[1] - r[0] > 30]

    rim = tops(shapes(layers))
    if base != "pearl" and any(runs([t for t, i, k in side if i == k == j and light[layers[j][1]] - light[base] > 35]) for side in rim for j in range(len(layers))):
        frame = [(X0 - 80, Y0 - 80), (X0 + W + 80, Y0 - 80), (X0 + W + 80, Y0 + H + 80), (X0 - 80, Y0 + H + 80)]
        layers, base = [(flaglib.Field(dens(frame, 2.4)), base, None)] + list(layers), "pearl"
        rim = tops(shapes(layers))
    spots = [(X0 + W * (i + 0.5) / 58, Y0 + H * (k + 0.5) / 36) for i in range(58) for k in range(36)]
    out = []
    for j, (polys, rule, key) in enumerate(shapes(layers)):
        bands = []
        for at, side in zip(sides, rim):
            hits = [t for t, i, k in side if i == k and i > j and light[layers[i][1]] - light[key] > 24
                    and _inside(at(t, 0.4), polys, rule) and _inside(at(t, depth + 0.6), polys, rule)]
            for a, b in runs(hits):
                bands.append(dens([at(a, -off), at(b, -off), at(b, depth), at(a, depth)], 2.0))
        if not bands or rule != "evenodd" and any(_inside(p, polys, rule) != _inside(p, polys, "evenodd") for p in spots):
            out.append(layers[j])
            continue
        out.append((flaglib.Field([[far(p) for p in ps] for ps in polys] + bands), key, layers[j][2], "m", "evenodd"))
    return out, base


# Left out because no flag could be confirmed (Wikidata and Commons, December 2026):
# frges (only a logo) and ngkt (only the name on white) have no real flag design either.
# fi10, fi12, fi14, ke41, ngeb, ngkd, ngta, pa8, uymo, uyta


# ---------------------------------------------------------------- emblems
# Emblems that touch a stripe or border, so they cannot be moved as separate pieces: centre x, y (share of the cloth) and
# radius (share of its height), then optionally the width of the easing ring around it and the lean (0 = upright).
# Everything inside keeps its true shape and the cloth around it eases back onto the wave.
JOINED = {
    "ke01": (0.505, 0.5, 0.42), "ke10": (0.5, 0.5, 0.47, 0.3),
    "ke11": (0.51, 0.5, 0.39), "ke12": (0.5, 0.5, 0.38), "ke13": (0.485, 0.5, 0.21), "ke14": (0.5, 0.5, 0.45),
    "ke16": (0.5, 0.5, 0.35), "ke22": (0.5, 0.5, 0.38), "ke25": (0.5, 0.5, 0.4), "ke39": (0.5, 0.5, 0.28),
    "ngba": (0.5, 0.5, 0.35, 0.6, 0), "phley": (0.5, 0.5, 0.27), "phsor": (0.5, 0.5, 0.32),
    "uyfs": (0.51, 0.5, 0.38, 0.6, 0.15), "phdvo": (0.5, 0.6, 0.27), "phnuv": (0.5, 0.5, 0.37),
    "rukb": (0.5, 0.5, 0.17), "usut": (0.5, 0.5, 0.4),
}
KEEP_BELOW = {"phapa": 0.78}      # lettering under the emblem, from this share of the height down, follows the wave
KEEP_WAVE = {"canl", "hr20", "ruvor", "usca", "twila", "it62",      # flags whose charge is built into the field and must follow the wave
             "canb", "chvd", "ke04", "usmd", "ven"}
ONE_PIECE = {      # wide emblems, star rings and rows of characters that must settle as a whole
    "bebru", "bob", "clap", "esmd", "frnor", "gr69", "jp02", "jp05", "jp06", "jp16", "jp17", "jp24", "jp25", "jp27", "jp35", "jp43", "jp45", "ke02",
    "ke20", "ke35", "kr27", "kr41", "kr44", "kr45", "kr46", "kr47", "kr49", "kr50", "muro", "ngab", "ngyo", "no39", "pa3", "pa4", "pa6", "pa9",
    "phcag", "phceb", "phmas", "pkpb", "ruspe", "twcha", "twcyi", "twcyq", "twhsz", "twkee", "twkin", "twlie", "twmia", "twnwt", "twpen", "twpif",
    "usct", "usms", "usnd", "uspa", "usri", "uydu",
}


def _near(a, b, gap):
    return a[0] - gap < b[2] and b[0] - gap < a[2] and a[1] - gap < b[3] and b[1] - gap < a[3]


def _groups(boxes, gap):
    left, out = set(range(len(boxes))), []
    while left:
        todo, g = [left.pop()], []
        while todo:
            i = todo.pop()
            g.append(i)
            hit = {j for j in left if _near(boxes[i], boxes[j], gap)}
            left -= hit
            todo += hit
        out.append(sorted(g))
    return out


def _clusters(boxes, gap):
    """Like `_groups`, but small pieces side by side (lettering) hold together across wider gaps, so words never split."""
    small = [b[3] - b[1] < 0.17 * H and b[2] - b[0] < 0.17 * W for b in boxes]
    links = [b if not t else (b[0] - 4, b[1], b[2] + 4, b[3]) for b, t in zip(boxes, small)]
    rows = _groups([(b[0], b[1] + 0.3 * (b[3] - b[1]), b[2], b[3] - 0.3 * (b[3] - b[1])) if t else (1e4 + 9 * i, 0, 1e4 + 9 * i, 0)
                    for i, (b, t) in enumerate(zip(links, small))], 0)
    root = list(range(len(boxes)))

    def find(i):
        while root[i] != i:
            i = root[i]
        return i
    for g in rows + _groups(boxes, gap):
        for i in g[1:]:
            root[find(i)] = find(g[0])
    out = {}
    for i in range(len(boxes)):
        out.setdefault(find(i), []).append(i)
    return list(out.values())


def _on_edge(b):
    return b[0] < X0 + 0.8 or b[2] > X0 + W - 0.8 or b[1] < Y0 + 0.8 or b[3] > Y0 + H - 0.8


def _is_box(pts):
    x0, y0, x1, y1 = emblem.bbox(pts)
    return all(min(abs(x - x0), abs(x - x1), abs(y - y0), abs(y - y1)) < 0.4 for x, y in pts)


def _smooth(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


def ease(layers, aspect, x, y, r, ring=0.6, lean=emblem.LEAN):
    """Straighten the disc (x, y, r) of a flag in place; see JOINED."""
    c = (X0 + W * x, Y0 + H * y)
    s = (W / H) / aspect
    sy = min(s ** 0.5, max(1.0, 0.47 / r)) if s > 1 else s ** 0.5
    sx = sy / s

    def one(p):
        dx, dy = p[0] - c[0], p[1] - c[1]
        k = 1 - _smooth((math.hypot(dx / s, dy) / (r * H) - 1.03) / ring)
        k *= _smooth(min(p[1] - Y0, Y0 + H - p[1]) / 3)          # the cloth's own edge stays put
        if k <= 0:
            return p
        q = emblem.rigid_pts([(c[0] + dx * sx, c[1] + dy * sy)], c, lean)[0]
        return p[0] + (q[0] - p[0]) * k, p[1] + (q[1] - p[1]) * k
    return [([[one(p) for p in ps] for ps in it[0]] if emblem.multi(it[0]) else [one(p) for p in it[0]],) + tuple(it[1:]) for it in layers]


def settle(code, layers, aspect):
    """Give every emblem of a traced or drawn flag its true shape back (spec 13.1).

    Stripes, borders and cantons keep the wave.  Emblems are clustered across layers, un-stretched from the source flag's
    aspect ratio to the cloth's, and moved rigidly.  Clusters wider than half the cloth stay on the wave as a whole, because
    settling only some of their parts would pull them apart.
    """
    if code in KEEP_WAVE:
        return layers
    if code in JOINED:
        return ease(layers, aspect, *JOINED[code])
    parts = []           # (layer index, polygons, box) for every connected piece of every layer
    for i, it in enumerate(layers):
        polys = emblem.subs(it[0])
        boxes = [emblem.bbox(p) for p in polys]
        for g in _groups(boxes, 0.05):
            parts.append((i, [polys[k] for k in g], emblem.union([boxes[k] for k in g])))
    free = [k for k, (i, _, b) in enumerate(parts) if not _on_edge(b) and b[1] < Y0 + H * KEEP_BELOW.get(code, 1) and not isinstance(layers[i][0], flaglib.Field)]
    moved = {}
    boxes = [parts[k][2] for k in free]
    for g in [list(range(len(free)))] if code in ONE_PIECE else _clusters(boxes, 1.2):
        ks = [free[j] for j in g]
        x0, y0, x1, y1 = emblem.union([parts[k][2] for k in ks])
        c = ((x0 + x1) / 2, (y0 + y1) / 2)
        s = (W / H) / aspect
        # grow only as far as the cloth leaves room above and below
        room = 2 * min(c[1] - Y0 - 3, Y0 + H - 3 - c[1]) / (y1 - y0)
        sy = min(s ** 0.5, max(1.0, room)) if s > 1 else s ** 0.5
        sx = sy / s
        if (x1 - x0) * sx > 0.56 * W and code not in ONE_PIECE or all(_is_box(p) for k in ks for p in parts[k][1]):
            continue
        for k in ks:
            pts = [[(c[0] + (x - c[0]) * sx, c[1] + (y - c[1]) * sy) for x, y in p] for p in parts[k][1]]
            moved[k] = emblem.rigid_pts(pts, c)
    out = []
    for i, it in enumerate(layers):
        polys = [p for k, (j, ps, _) in enumerate(parts) if j == i for p in moved.get(k, ps)]
        if len(polys) == 1:
            out.append((polys[0],) + tuple(it[1:]))
        else:
            out.append((polys, it[1], it[2], "m", it[4] if len(it) > 4 else "nonzero"))
    return out


# ================================================================ runner
def title_codes(stem):
    return " ".join("U+" + p.upper() for p in stem.split("-"))


def stem_of(code):
    return "-".join(["1f3f4"] + [f"{0xE0000 + ord(c):x}" for c in code] + ["e007f"])


def build_one(code, name):
    stem = stem_of(code)
    _CK.clear()
    _CK.update(RAMPS.get(code, {}))
    L, bk = traced_layers(code)
    aspect = TRACED[code][0]["aspect"]
    L = settle(code, L, W / H if aspect > 3 else aspect)
    L, bk = light_edges(L, bk)
    if code not in DRAWN_EDGE:
        L, bk = rim_cuts(L, bk)
    title = f"Flag: {name} ({title_codes(stem)})".replace("&", "and")
    desc = f"Sillymoji flag of {name} subdivision tag sequence: a softly waving stylised cloth in the regional colours, with soft wave shading and periwinkle hem.".replace("&", "and")
    used = []
    for it in L:
        for k in (it[1], it[2][0] if it[2] else None):
            if k and k not in used:
                used.append(k)
    if bk != "pearl" and bk not in used:
        used.append(bk)
    flaglib.build(stem, title, desc, L, used, base=bk, hem_opacity=0.55 if code in PLUM_HEM else 0.24)
    return stem


def main(filters):
    os.makedirs(flaglib.OUT, exist_ok=True)
    n = 0
    for code, name in REG:
        if filters and not any(f.lower() in code or f.lower() in name.lower() for f in filters):
            continue
        build_one(code, name)
        n += 1
    print("wrote", n, "of", len(REG), "subdivision flags")


if __name__ == "__main__":
    main(sys.argv[1:])
