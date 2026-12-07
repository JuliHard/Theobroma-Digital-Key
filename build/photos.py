# Openly licensed iNaturalist photos (research-grade observations), hotlinked from
# inaturalist-open-data. Each row: (species_key, photo_path, author, license, observation_id, place, what_it_shows)
BASE = "https://inaturalist-open-data.s3.amazonaws.com/photos/"

ROWS = [
 ("cacao","456623441/medium.jpg","grinnin","cc-by-nc","254872286","San José, Costa Rica","ripe fruit"),
 ("cacao","456623547/medium.jpg","grinnin","cc-by-nc","254872286","San José, Costa Rica","ripe fruit"),
 ("cacao","347229985/medium.jpeg","Mabelin","cc-by-nc","197185119","Panamá","flowers on a branch"),
 ("cacao","347229996/medium.jpeg","Mabelin","cc-by-nc","197185119","Panamá","flowers on the trunk"),
 ("gileri","103840806/medium.jpeg","Aracely Zambrano","cc-by-nc","64577594","Pichincha, Ecuador","fruit on the trunk"),
 ("gileri","389754667/medium.jpeg","Nadia","cc-by-nc","220158129","Ecuador","ridged fruit"),
 ("gileri","389754663/medium.jpeg","Nadia","cc-by-nc","220158129","Ecuador","ridged fruit"),
 ("gileri","355873519/medium.jpeg","Fernando Useros López","cc-by-nc","201590737","Esmeraldas, Ecuador","fruit on a branch"),
 ("gileri","355873521/medium.jpeg","Fernando Useros López","cc-by-nc","201590737","Esmeraldas, Ecuador","foliage"),
 ("bicolor","170466055/medium.jpg","anonymous iNaturalist user","cc0","102022419","Loreto, Peru","tuberculate, ridged fruit"),
 ("bicolor","170466031/medium.jpg","anonymous iNaturalist user","cc0","102022419","Loreto, Peru","fruit cut open"),
 ("bicolor","298998413/medium.jpg","hbailey3","cc-by-nc","172251286","Yasuní, Ecuador","fruits"),
 ("bicolor","90192126/medium.jpeg","Ricardo Aarón Hernández Miranda","cc-by-nc","56589958","Veracruz, México","broad leaves"),
 ("bernoullii","337683609/medium.jpg","cristinavaldiviesod","cc-by-nc","192370130","Cundinamarca, Colombia","leaves"),
 ("bernoullii","337683677/medium.jpg","cristinavaldiviesod","cc-by-nc","192370130","Cundinamarca, Colombia","leaves"),
 ("bernoullii","337683740/medium.jpg","cristinavaldiviesod","cc-by-nc","192370130","Cundinamarca, Colombia","leaf, abaxial surface"),
 ("glaucum","157937672/medium.jpeg","Apipa","cc-by-nc","95155366","Meta, Colombia","flowers"),
 ("glaucum","157937810/medium.jpeg","Apipa","cc-by-nc","95155366","Meta, Colombia","flowers"),
 ("glaucum","157938015/medium.jpeg","Apipa","cc-by-nc","95155366","Meta, Colombia","flowers on the trunk"),
 ("speciosum","103757304/medium.jpeg","Vincent A. Vos","cc-by","64528884","Vaca Diez, Bolivia","many-flowered inflorescence"),
 ("speciosum","13357080/medium.jpeg","Nelson Wisnik","cc-by-nc","9755286","Pará, Brazil","trunk with fruit"),
 ("speciosum","13357125/medium.jpeg","Nelson Wisnik","cc-by-nc","9755286","Pará, Brazil","cauliflorous fruit"),
 ("speciosum","170384538/medium.jpeg","flavioubaid","cc-by-nc","101979664","Maranhão, Brazil","flowers on the trunk"),
 ("sylvestre","197088091/medium.jpeg","Enrique Salazar","cc-by","116741562","Amazonas, Brazil","fruit cut open"),
 ("sylvestre","197088141/medium.jpeg","Enrique Salazar","cc-by","116741562","Amazonas, Brazil","fruit on the trunk"),
 ("sylvestre","261382934/medium.jpg","Amber M. King","cc-by","151484534","Amazonas, Brazil","fruit on the trunk"),
 ("velutinum","160158028/medium.jpeg","Sébastien SANT","cc-by-nc","96407461","Saül, French Guiana","flowers on the trunk"),
 ("velutinum","160159499/medium.jpeg","Sébastien SANT","cc-by-nc","96407461","Saül, French Guiana","flowers"),
 ("velutinum","226157359/medium.jpeg","Hervé GALLIFFET","cc-by-nc","132827642","Kourou, French Guiana","flowers, close-up"),
 ("velutinum","226157427/medium.jpeg","Hervé GALLIFFET","cc-by-nc","132827642","Kourou, French Guiana","flowers on the trunk"),
 ("angustifolium","200895783/medium.jpeg","Alexis López Hernández","cc-by","118874799","Chiapas, México","fruit"),
 ("angustifolium","200896034/medium.jpeg","Alexis López Hernández","cc-by","118874799","Chiapas, México","leaves"),
 ("angustifolium","200896038/medium.jpeg","Alexis López Hernández","cc-by","118874799","Chiapas, México","leaves"),
 ("angustifolium","441794087/medium.jpeg","Yaleskia Denise","cc-by-nc","247369514","Veraguas, Panamá","fruit"),
 ("flaviflorum","651565608/medium.jpg","Leonardo Álvarez-Alcázar","cc-by-nc","357255665","Osa, Costa Rica","leaves"),
 ("flaviflorum","651565598/medium.jpg","Leonardo Álvarez-Alcázar","cc-by-nc","357255665","Osa, Costa Rica","leaves"),
 ("flaviflorum","74181280/medium.jpeg","Leonardo Álvarez-Alcázar","cc-by-nc","46774688","Golfito, Costa Rica","habit"),
 ("grandiflorum","138619681/medium.jpg","Lilian Tomazelli","cc-by-nc","84347067","Mato Grosso, Brazil","flowers"),
 ("grandiflorum","275722827/medium.jpg","hannagbriele","cc-by-nc","159580367","Amapá, Brazil","fruit in cross-section"),
 ("grandiflorum","505151141/medium.jpg","Mari","cc-by-nc","281216507","Amazonas, Brazil","fruit opened, pulp"),
 ("grandiflorum","262527414/medium.jpg","dc-murayari","cc-by-nc","152099466","Loreto, Peru","smooth fruit"),
 ("mammosum","173298201/medium.jpeg","Leonardo Álvarez-Alcázar","cc-by-nc","103530861","Turrialba, Costa Rica","flowers"),
 ("obovatum","330399077/medium.jpg","Ymber Flores B","cc-by-nc","188725999","Padre Abad, Peru","fruit"),
 ("obovatum","608161283/medium.jpg","Fernanda Mylena S França","cc-by-nc","334842273","Amazonas, Brazil","leaves"),
 ("simiarum","173803795/medium.jpg","Eduardo Chacón Madrigal","cc-by","103794605","Puntarenas, Costa Rica","flowers on the trunk"),
 ("simiarum","173803806/medium.jpg","Eduardo Chacón Madrigal","cc-by","103794605","Puntarenas, Costa Rica","fruit"),
 ("simiarum","173803815/medium.jpg","Eduardo Chacón Madrigal","cc-by","103794605","Puntarenas, Costa Rica","flowers"),
 ("simiarum","4305983/medium.jpeg","Lena Struwe","cc-by-sa","3707685","Sarapiquí, Costa Rica","cauliflorous trunk"),
 ("simiarum","327723916/medium.jpg","Bryan Ramírez","cc-by-nc","187367592","Alajuela, Costa Rica","flowers and young fruit"),
 ("subincanum","182664184/medium.jpg","fern Wildtruth","cc-by","108486668","Loreto, Peru","fruit"),
 ("subincanum","182664202/medium.jpg","fern Wildtruth","cc-by","108486668","Loreto, Peru","fruit opened"),
 ("subincanum","249983151/medium.jpeg","Sébastien SANT","cc-by-nc","145525823","Régina, French Guiana","fruit on a branch"),
 ("subincanum","249986278/medium.jpeg","Sébastien SANT","cc-by-nc","145525823","Régina, French Guiana","leaves"),
 ("asperum","211298055/medium.jpeg","Riley Fortier","cc-by-nc","124652351","Puerto Inca, Peru","flower with filiform ligules"),
 ("asperum","211298119/medium.jpeg","Riley Fortier","cc-by-nc","124652351","Puerto Inca, Peru","palmately compound leaves"),
 ("asperum","211298115/medium.jpeg","Riley Fortier","cc-by-nc","124652351","Puerto Inca, Peru","palmately compound leaves"),
 ("asperum","79755226/medium.jpeg","Juan E. Yèpez C","cc-by-nc","50227349","Sucumbíos, Ecuador","flower"),
 ("asperum","62122805/medium.jpg","Andrew Franceschini","cc-by-nc","39178269","Yasuní, Ecuador","inflorescences on the trunk"),
 ("cuatrecasasianum","284572559/medium.jpeg","Andrés Urvina","cc-by-nc","164469855","Napo, Ecuador","fruit"),
 ("cuatrecasasianum","284572640/medium.jpeg","Andrés Urvina","cc-by-nc","164469855","Napo, Ecuador","fruit opened"),
 ("cuatrecasasianum","284572686/medium.jpeg","Andrés Urvina","cc-by-nc","164469855","Napo, Ecuador","ridged fruit"),
 ("cuatrecasasianum","206461858/medium.jpeg","Ignacio Moreno","cc-by-nc","121972718","Tiputini, Ecuador","palmately compound leaf"),
 ("cuatrecasasianum","206461802/medium.jpeg","Ignacio Moreno","cc-by-nc","121972718","Tiputini, Ecuador","palmately compound leaf"),
 ("kanukuense","727238858/medium.jpg","Sébastien SANT","cc-by-nc","396555569","Saül, French Guiana","flowers on the trunk"),
 ("kanukuense","727239228/medium.jpg","Sébastien SANT","cc-by-nc","396555569","Saül, French Guiana","flowers on the trunk"),
 ("kanukuense","564778921/medium.jpg","Sébastien SANT","cc-by-nc","312788238","Maripasoula, French Guiana","flowers with long ligules"),
 ("kanukuense","564779519/medium.jpg","Sébastien SANT","cc-by-nc","312788238","Maripasoula, French Guiana","flowers with long ligules"),
 ("mariae","1949537/medium.jpg","Morten Ross","cc-by","1577179","Yasuní, Ecuador","flowers with long ligules"),
 ("mariae","1949540/medium.jpg","Morten Ross","cc-by","1577179","Yasuní, Ecuador","10-ridged fruit"),
 ("mariae","102251295/medium.jpeg","gillbsydney","cc-by-nc","63684571","Loreto, Peru","flower"),
 ("mariae","574866132/medium.jpg","helen_m","cc-by-nc","318097592","Pastaza, Ecuador","flowers"),
 ("albiflorum","596801444/medium.jpg","davduf","cc-by-nc","329262304","Boyacá, Colombia","flowers on the trunk"),
 ("albiflorum","596801450/medium.jpg","davduf","cc-by-nc","329262304","Boyacá, Colombia","flower buds"),
 ("albiflorum","6954497/medium.jpg","Mateo Hernandez Schmidt","cc-by-nc-sa","5624625","Antioquia, Colombia","flowers, close-up"),
 ("balaense","46110660/medium.jpg","Jason Crespo","cc-by-nc-sa","29542166","Ecuador","flowers"),
 ("balaense","574899276/medium.jpg","sam_moreta","cc-by-nc","318113924","Santo Domingo, Ecuador","flowers"),
 ("balaense","574899318/medium.jpg","sam_moreta","cc-by-nc","318113924","Santo Domingo, Ecuador","flowers"),
 ("balaense","56049248/medium.jpg","gmena","cc-by-nc","35529396","Ecuador","flowers"),
 ("camargoanum","595226511/medium.jpg","André L. R. Cardoso","cc-by-nc","328474152","Roraima, Brazil","palmately compound leaves"),
 ("camargoanum","595226509/medium.jpg","André L. R. Cardoso","cc-by-nc","328474152","Roraima, Brazil","fruit"),
 ("pulcherrimum","30743441/medium.jpg","daviesdb","cc-by-nc","19928750","Loreto, Peru","plant in flower"),
 ("purpureum","81870319/medium.jpg","Hubert Szczygieł","cc-by-nc","51530111","Colón, Panamá","10-ridged fruit"),
 ("purpureum","274895497/medium.jpg","Rino","cc-by-nc","159111868","Quepos, Costa Rica","inflorescences"),
 ("purpureum","495513930/medium.jpeg","Fabián A. Sibaja Araya","cc-by-nc","275839372","Sarapiquí, Costa Rica","10-ridged fruit"),
 ("purpureum","495514291/medium.jpeg","Fabián A. Sibaja Araya","cc-by-nc","275839372","Sarapiquí, Costa Rica","palmately compound leaves"),
]

INAT_TAXON = {
 "cacao":64340,"gileri":1139411,"microcarpum":None,"bicolor":286418,"bernoullii":911218,"glaucum":1282233,
 "speciosum":563926,"sylvestre":908131,"velutinum":1284561,"angustifolium":286417,"flaviflorum":1558055,
 "grandiflorum":332439,"mammosum":278653,"obovatum":1434884,"simiarum":286419,"subincanum":563928,
 "asperum":563927,"cuatrecasasianum":1366371,"kanukuense":1096802,"mariae":465410,"albiflorum":186527,
 "balaense":186529,"camargoanum":911222,"pulcherrimum":849887,"purpureum":286412,
}

def photos_for(key):
    out = []
    for r in ROWS:
        if r[0] == key:
            out.append(dict(src=BASE + r[1], author=r[2], lic=r[3], obs=r[4], place=r[5], shows=r[6]))
    return out

def photo(key, shows_contains=None, n=0):
    ps = photos_for(key)
    if shows_contains:
        ps = [p for p in ps if shows_contains in p["shows"]] or ps
    return ps[n] if len(ps) > n else None
