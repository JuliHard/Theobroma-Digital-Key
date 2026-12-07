# Key text, group diagnoses and species citations are reproduced from:
# Colli-Silva, M., J.E. Richardson, A.M. Bossa-Castro et al. (2024). Phylogenetic evidence reshapes
# the taxonomy of Cacao and its allies (Theobroma and Herrania; Malvaceae, Byttnerioideae).
# Brittonia. https://doi.org/10.1007/s12228-024-09783-1  — licensed CC BY 4.0.

CITATION = ("Colli-Silva, M., J.E. Richardson, A.M. Bossa-Castro et al. 2024. Phylogenetic evidence "
            "reshapes the taxonomy of Cacao and its allies (Theobroma and Herrania; Malvaceae, "
            "Byttnerioideae). Brittonia.")
DOI = "https://doi.org/10.1007/s12228-024-09783-1"
ARTICLE = "https://link.springer.com/article/10.1007/s12228-024-09783-1"
FIG1 = "https://media.springernature.com/lw685/springer-static/image/art%3A10.1007%2Fs12228-024-09783-1/MediaObjects/12228_2024_9783_Fig1_HTML.png"

# ---- The dichotomous key (verbatim). Each lead: text, destination ("c", n) couplet or ("g", group),
#      "via": a group the lead also places you in (1a -> sect. Herrania, then couplet 2),
#      "chars": glossary anchors illustrated by this lead,
#      "pics": (species_key, photo-index) examples.
KEY = {
 1: {
  "a": dict(text="Trees with monopodial growth; leaves palmately-compound; petioles >3 cm long; stipules >1.5 cm long; inflorescences cauliflorous, usually 5–10–many-flowered; calyx 3-merous, crimson to purplish, exceptionally ochraceous or ferruginous or cream; petal ligules filiform, at least 2× longer than the claw; fruit epicarp irregularly 10-ridged, usually yellowish-green when ripe.",
            to=("c", 2), via="herrania-sect",
            chars=["growth","leaf-division","petiole","stipules","inflorescence-position","calyx","ligule","fruit-surface"],
            pics=[("asperum",1),("asperum",0),("purpureum",0)]),
  "b": dict(text="Trees with sympodial growth; leaves simple; petioles <3 cm long; stipules <1.5 cm long; inflorescences cauliflorous or ramiflorous, few- or 10–many-flowered; calyx 3–5-merous, ochraceous to ferruginous, occasionally crimson to purplish; petal ligules widened and expanded, up to 2× longer than the claw; fruit epicarp smooth or 5-ridged, usually ochraceous to ferruginous when ripe.",
            to=("c", 4),
            chars=["growth","leaf-division","petiole","stipules","inflorescence-position","calyx","ligule","fruit-surface"],
            pics=[("angustifolium",1),("grandiflorum",0),("grandiflorum",3)]),
 },
 2: {
  "a": dict(text="Leaflets ovate, leaflet base convex, margin entire; petals with 7 veins; staminodes lanceolate.",
            to=("g", "dugandia"), chars=["leaflet-margin","petal-veins","staminodes"], pics=[]),
  "b": dict(text="Leaflets elliptic-oblong, obovate or lobate, exceptionally ovate, leaflet base decurrent, straight or cuneate, usually with the secondary veins protruding beyond the leaf margin; petals with 4–6-veins, rarely 7-veined.",
            to=("c", 3), chars=["leaflet-margin","petal-veins"], pics=[("cuatrecasasianum",3),("camargoanum",0)]),
 },
 3: {
  "a": dict(text="Leaflet margin usually partially to entirely toothed, veins protruding beyond the leaf margin, forming conspicuous apicules >2 mm long; inflorescences 10–many-flowered; corolla usually glabrous to sparsely pubescent; petal ligules >10× longer than the petal claw. Mostly from the Amazon Basin.",
            to=("g", "subcymbicalyx"), chars=["leaflet-margin","ligule","corolla-indument"],
            pics=[("asperum",2),("mariae",0),("kanukuense",2)]),
  "b": dict(text="Leaflet margin untoothed, exceptionally toothed at the apex, veins protruding beyond the leaf margin, but forming apicules <2 mm long; inflorescences 4–10- or many-flowered; corolla sparsely pubescent, rarely glabrous; petal ligules <10× longer than the petal claw. Mostly from the Pacific Dominion (sensu Morrone, 2014), northern South America to Panama.",
            to=("g", "herrania-subsect"), chars=["leaflet-margin","ligule","corolla-indument"],
            pics=[("purpureum",3),("balaense",0),("albiflorum",2)]),
 },
 4: {
  "a": dict(text="Leaves pulvinate, glabrous abaxially, brochidodromous; calyx yellowish green externally; petals purplish, pink to light red, yellow or crimson; corolla glabrous; fruit epicarp glabrous, variously shaped.",
            to=("g", "theobroma"), chars=["pulvinus","indument","venation","calyx","corolla-indument"],
            pics=[("cacao",3),("cacao",0)]),
  "b": dict(text="Leaves not pulvinate, pubescent abaxially, eucamptodromous to craspedodromous; calyx purplish or ochraceous to ferruginous externally; corolla pubescent, exceptionally glabrous; fruit epicarp smooth or deeply ridged, pubescent.",
            to=("c", 5), chars=["pulvinus","indument","venation","calyx","corolla-indument"],
            pics=[("bernoullii",2),("subincanum",0)]),
 },
 5: {
  "a": dict(text="Petals crimson, orange to yellow, 7–more-veined, petal ligules almost equal to or longer than the petal claws; staminodes petaloid, elliptic-ovate; fruit epicarp smooth, rugose, not ridged.",
            to=("g", "glossopetalum"), chars=["petal-veins","ligule","staminodes","fruit-surface"],
            pics=[("grandiflorum",0),("mammosum",0),("grandiflorum",3)]),
  "b": dict(text="Petals crimson to purplish, 3–6-veined; petal ligules shorter than petal claws in length; staminodes filiform to lanceolate; fruit 5–10-ridged.",
            to=("c", 6), chars=["petal-veins","ligule","staminodes","fruit-surface"],
            pics=[("velutinum",2),("gileri",1)]),
 },
 6: {
  "a": dict(text="Leaf acumen up to 10× longer than leaf blade length; inflorescences few-flowered; petals orbicular, 4–6-veined, <7 cm diam; fruit orbicular, shortly 5–10-ridged; germination hypogeal.",
            to=("g", "telmatocarpus"), chars=["acumen","flower-number","fruit-surface","germination"],
            pics=[("gileri",2),("gileri",0)]),
  "b": dict(text="Leaf acumen always >10× longer than leaf blade length. Inflorescences many-flowered; petals 1–3-veined; fruit sub-orbicular to cylindrical, 5–10-ridged, epicarp smooth or tuberculate, usually >7 cm diam; germination epigeal.",
            to=("c", 7), chars=["acumen","flower-number","petal-veins","fruit-surface","germination"],
            pics=[("speciosum",0),("bicolor",0)]),
 },
 7: {
  "a": dict(text="Leaves widely ovate, base cordate, 3-nerved. Inflorescences ramiflorous, 4–10-flowered; petals crimson to purplish, petal claws 1–2-nerved; fruit markedly tuberculate, 10-ridged, glabrous, yellowish-green when ripe.",
            to=("g", "rhytidocarpus"), chars=["leaf-base","inflorescence-position","fruit-surface"],
            pics=[("bicolor",0),("bicolor",3)]),
  "b": dict(text="Leaves elliptic-ovate to elliptic-oblong, base rounded, 1–2-nerved; inflorescences cauliflorous, 1–3-flowered or 10–more-flowered; petals pinkish to crimson; petal claws 3–more-nerved; fruit smooth to slightly 5-ridged, not tuberculate, densely pubescent, ochraceous to ferruginous when ripe.",
            to=("g", "oreanthes"), chars=["leaf-base","inflorescence-position","fruit-surface"],
            pics=[("speciosum",3),("sylvestre",2),("glaucum",0)]),
 },
}

# Where each couplet is reached from (for "back" links)
PARENT = {2: (1, "a"), 3: (2, "b"), 4: (1, "b"), 5: (4, "b"), 6: (5, "b"), 7: (6, "b")}

# ---- Groups (sections / subsections), with verbatim diagnostic comments
GROUPS = {
 "theobroma": dict(name="T. sect. Theobroma", rank="section", n=1, couplet=(4,"a"),
   diag="Leaves simple, pulvinate, glabrous abaxially, brochidodromous; calyx yellowish-green externally, petals purplish, pink to light red, yellow, or crimson; corolla glabrous; fruit variously shaped, slightly ridged depending on the cultivar, epicarp glabrous.",
   syn="Theobroma sect. Cacao (Mill.) Bernoulli (1869), nom. illeg.; Theobroma subsect. Cacao (Mill.) Pittier (1930); Theobroma sect. Eutheobroma K.Schum. (1886), nom. inval."),
 "telmatocarpus": dict(name="T. sect. Telmatocarpus", rank="section", n=2, couplet=(6,"a"),
   diag="Leaves simple, acumen less than 10× longer than the leaf-blade length; inflorescences few-flowered; petals with 4 or more veins, petal ligules almost lacking; germination hypogeal.",
   syn="Theobroma subsect. Telmatocarpus (Bernoulli) Pittier (1930). TYPE: Theobroma microcarpum Mart."),
 "rhytidocarpus": dict(name="T. sect. Rhytidocarpus", rank="section", n=1, couplet=(7,"a"),
   diag="Leaves simple, cordate at the base, less than 10× longer than leaf-blade length; petals and staminodes pink to light red, petals with 1–2 veins; fruit epicarp irregularly and prominently tuberculate.",
   syn="Theobroma subsect. Rhytidocarpus (Bernoulli) Pittier (1930). TYPE: Theobroma bicolor Bonpl."),
 "oreanthes": dict(name="T. sect. Oreanthes", rank="section", n=5, couplet=(7,"b"),
   diag="Leaves simple, acumen more than 10× longer than leaf-blade length; inflorescences many-flowered; petals with 1–3 veins, petal ligules sessile and large; germination epigeal.",
   syn="Theobroma subsect. Oreanthes (Bernoulli) Pittier (1930). TYPE: Theobroma speciosum Willd. ex Spreng."),
 "glossopetalum": dict(name="T. sect. Glossopetalum", rank="section", n=14, couplet=(5,"a"),
   diag="Leaves simple; inflorescences 1–3–10-flowered, exceptionally 11–many-flowered; petals crimson, with 7–many veins, petal ligules almost equal to or longer than the petal claw; staminodes elliptic or ovate; fruit smooth or rugose, exceptionally tuberculate.",
   syn="Theobroma sect. Bubroma K.Schum. (1890); Theobroma sect. Andropetalum Cuatrec. (1964), syn. nov. TYPE: Theobroma angustifolium DC. (designated by Colli-Silva et al. 2024)."),
 "herrania-sect": dict(name="T. sect. Herrania", rank="section", n=17, couplet=(1,"a"),
   diag="Trees with monopodial growth; leaves palmately-compound, petioles more than 3 cm long; stipules more than 1.5 cm long; inflorescences cauliflorous, usually 5–10–more-flowered; calyx 3-merous, crimson to purplish, exceptionally ochraceous or ferruginous, or cream; petal ligules filiform, at least 2× longer than the petal claw; fruit epicarp deeply 10-ridged, usually yellowish-green when ripe.",
   syn="Herrania Goudot (1844), treated as a section of Theobroma. TYPE: Herrania albiflora Goudot [= Theobroma albiflorum].",
   children=["dugandia","subcymbicalyx","herrania-subsect"]),
 "dugandia": dict(name="T. subsect. Dugandia", rank="subsection", parent="herrania-sect", n=1, couplet=(2,"a"),
   diag="Leaflets ovate, base shape convex, veins touching but not extending beyond the leaf margin; petals with 7 veins; staminodes lanceolate.",
   syn="Subsect. nov. (Colli-Silva 2024). TYPE: Theobroma dugandii."),
 "subcymbicalyx": dict(name="T. subsect. Subcymbicalyx", rank="subsection", parent="herrania-sect", n=6, couplet=(3,"a"),
   diag="Leaflet margin usually toothed (throughout or only at the apex), veins extending beyond the leaf margin, forming apicules >2 mm long; inflorescences 10-many-flowered; corolla usually glabrous to sparsely pubescent; petal ligules more than 10× longer than the petal claw.",
   syn="Herrania sect. Subcymbicalyx R.E.Schult. (1958). TYPE: Herrania nitida [= Theobroma asperum]."),
 "herrania-subsect": dict(name="T. subsect. Herrania", rank="subsection", parent="herrania-sect", n=10, couplet=(3,"b"),
   diag="Leaflet margin untoothed, exceptionally partially toothed, veins extending beyond the leaf margin, forming small apicules, <2 mm long; corolla sparsely pubescent, seldom glabrous; petal ligules less than 10× longer than the petal claw.",
   syn="Herrania Goudot (1844), at subsection rank. TYPE: Herrania albiflora Goudot [= Theobroma albiflorum]."),
}

# ---- Species (citations verbatim from the paper); "basionym" for transfers from Herrania
SPECIES = [
 ("cacao","Theobroma cacao","L.","Sp. Pl. 782 (1753).","theobroma",None),
 ("gileri","Theobroma gileri","Cuatrec.","Rev. Int. Bot. Appl. Agr. Trop. 33(373–374): 562, t. 1 (1953).","telmatocarpus",None),
 ("microcarpum","Theobroma microcarpum","Mart.","in Buchner, Repert. Pharm. 35: 24 (1830) (“microcarpa”).","telmatocarpus",None),
 ("bicolor","Theobroma bicolor","Bonpl.","Pl. Aequinoct. 1(4): 104, t. 30 (1806 [1808]).","rhytidocarpus",None),
 ("bernoullii","Theobroma bernoullii","Pittier","Repert. Spec. Nov. Regni Veg. 13: 319 (1914) (“Bernouillii”).","oreanthes",None),
 ("glaucum","Theobroma glaucum","H.Karst.","Linnaea 28(4): 447 (1857 [1856]).","oreanthes",None),
 ("speciosum","Theobroma speciosum","Willd. ex Spreng.","Syst. Veg. 3: 332 (1826).","oreanthes",None),
 ("sylvestre","Theobroma sylvestre","(Aubl.) Mart.","in Buchner, Repert. Pharm. 35: 24 (1830).","oreanthes",None),
 ("velutinum","Theobroma velutinum","Benoist","Bull. Mus. Hist. Nat. Paris 27: 113 (1921).","oreanthes",None),
 ("angustifolium","Theobroma angustifolium","DC.","Prodr. 1: 484 (1924).","glossopetalum",None),
 ("canumanense","Theobroma canumanense","J.M.Pires & R.L.Fróes ex Cuatrec.","Contr. U.S. Natl. Herb. 35(6): 577, fig. 43 (1964).","glossopetalum",None),
 ("chocoense","Theobroma chocoense","Cuatrec.","Contr. U.S. Natl. Herb. 35(6): 543 (1964).","glossopetalum",None),
 ("cirmolinae","Theobroma cirmolinae","Cuatrec.","Notas Fl. Colombiana 6: 5, Figs. 1–5 (1944).","glossopetalum",None),
 ("flaviflorum","Theobroma flaviflorum","Aguilar & D.Santam.","Syst. Bot. 48(2): 315, Figs. 1, 2, 3A, 4R, 7T (2023).","glossopetalum",None),
 ("grandiflorum","Theobroma grandiflorum","(Willd. ex Spreng.) K.Schum.","in Martius, Fl. Bras. 12(3): 76, t. 17 (1886).","glossopetalum",None),
 ("hylaeum","Theobroma hylaeum","Cuatrec.","Contr. U.S. Natl. Herb. 35(6): 570, Figs. 25F, 39D (1964).","glossopetalum",None),
 ("mammosum","Theobroma mammosum","Cuatrec. & J.León","Bol. Técn. Inst. Interamer. Ci. Agric. 2: 1, Figs. 1–7 (1949).","glossopetalum",None),
 ("nemorale","Theobroma nemorale","Cuatrec.","Revista Acad. Colomb. Ci. Exact. 8(32): 487, Fig. 4 (1952).","glossopetalum",None),
 ("obovatum","Theobroma obovatum","Klotzsch ex Bernoulli","Uebersicht Theobroma 14, t. 7, Fig. 3 (1869).","glossopetalum",None),
 ("simiarum","Theobroma simiarum","Donn.Sm.","Bot. Gaz. 25(3): 145 (1898).","glossopetalum",None),
 ("sinuosum","Theobroma sinuosum","Pav. ex Huber","Bull. Herb. Boissier, sér. 2, 6: 274 (1906).","glossopetalum",None),
 ("stipulatum","Theobroma stipulatum","Cuatrec.","Fieldiana, Bot. 27(1): 84, Fig. 7 (1950).","glossopetalum",None),
 ("subincanum","Theobroma subincanum","Mart.","in Buchner, Repert. Pharm. 35: 23 (1830).","glossopetalum",None),
 ("dugandii","Theobroma dugandii","(García-Barr.) Colli-Silva","comb. nov. (2024).","dugandia","Herrania dugandii García-Barr., Caldasia 1(2): 59, Fig. 3 (1941)"),
 ("asperum","Theobroma asperum","(H.Karst. & Triana) K.Schum. ex C.J.J.Hall.","Cacao, ed. 2, 49 (1932) (“aspera”).","subcymbicalyx","Long treated as Herrania nitida (Poepp.) R.E.Schult.; see the nomenclatural note in Colli-Silva et al. (2024)"),
 ("cuatrecasasianum","Theobroma cuatrecasasianum","(García-Barr.) Colli-Silva","comb. nov. (2024).","subcymbicalyx","Herrania cuatrecasasiana García-Barr., Caldasia 1(2): 57, t. 2 (1941)"),
 ("kanukuense","Theobroma kanukuense","(R.E.Schult.) Colli-Silva","comb. nov. (2024).","subcymbicalyx","Herrania kanukuensis R.E.Schult., Caldasia 2(6): 11 (1943)"),
 ("mariae","Theobroma mariae","(Mart.) K.Schum.","in Martius, Fl. Bras. 12(3): 71 (1886).","subcymbicalyx","Herrania mariae"),
 ("nycterodendron","Theobroma nycterodendron","(R.E.Schult.) Colli-Silva","comb. nov. (2024).","subcymbicalyx","Herrania nycterodendron R.E.Schult., Caldasia 2(6): 21 (1943)"),
 ("tomentellum","Theobroma tomentellum","(R.E.Schult.) Colli-Silva","comb. nov. (2024).","subcymbicalyx","Herrania tomentella R.E.Schult., Bot. Mus. Leafl. 16(8): 213, t. 32 (1954)"),
 ("albiflorum","Theobroma albiflorum","(Goudot) De Wild.","Pl. Trop. Gr. Cult. 90 (1902).","herrania-subsect","Herrania albiflora Goudot (type of Herrania)"),
 ("balaense","Theobroma balaense","(P.Preuss) De Wild.","Pl. Trop. Gr. Cult. 89 (1902).","herrania-subsect","Herrania balaensis"),
 ("breviligulatum","Theobroma breviligulatum","(R.E.Schult.) Colli-Silva","comb. nov. (2024).","herrania-subsect","Herrania breviligulata R.E.Schult., Caldasia 1(4): 20 (1942)"),
 ("camargoanum","Theobroma camargoanum","(R.E.Schult.) Ducke","Bol. Técn. Inst. Agron. N. 28: 15, tt. 29, 32 (1954).","herrania-subsect","Herrania camargoana"),
 ("kofanorum","Theobroma kofanorum","(R.E.Schult.) Colli-Silva","comb. nov. (2024).","herrania-subsect","Herrania kofanorum R.E.Schult., Bot. Mus. Leafl. 14(5): 126, tt. 28, 34 (1950)"),
 ("laciniifolium","Theobroma laciniifolium","(Goudot ex Triana & Planch.) De Wild.","Pl. Trop. Gr. Cult. 90 (“lacinifolium”) (1902).","herrania-subsect","Herrania laciniifolia"),
 ("lemniscatum","Theobroma lemniscatum","(R.H.Schomb.) Colli-Silva","comb. nov. (2024).","herrania-subsect","Lightia lemniscata R.H.Schomb. (1845); Herrania lemniscata (R.H.Schomb.) R.E.Schult. (1943)"),
 ("pulcherrimum","Theobroma pulcherrimum","(Goudot) De Wild.","Pl. Trop. Gr. Cult. 89 (1902).","herrania-subsect","Herrania pulcherrima"),
 ("purpureum","Theobroma purpureum","Pittier","Repert. Spec. Nov. Regni Veg. 13: 319 (1914).","herrania-subsect","Herrania purpurea"),
 ("umbraticum","Theobroma umbraticum","(R.E.Schult.) Colli-Silva","comb. nov. (2024).","herrania-subsect","Herrania umbratica R.E.Schult., Caldasia 2(8): 261 (1943)"),
]

# Common names given only where widely used
COMMON = {
 "cacao": "cacao, cocoa",
 "grandiflorum": "cupuaçu",
 "bicolor": "macambo, pataxte",
 "speciosum": "cacauí",
 "subincanum": "cupuí",
}

# ---- Multi-access matrix, derived from the leads of the key above (not a separate source).
# None = not stated in the key for that group (never excludes).
CHARS = [
 ("growth","Growth form",["monopodial","sympodial"]),
 ("leaf-division","Leaves",["palmately compound","simple"]),
 ("petiole","Petiole length",["> 3 cm","< 3 cm"]),
 ("stipules","Stipule length",["> 1.5 cm","< 1.5 cm"]),
 ("pulvinus","Leaf pulvinate",["yes","no"]),
 ("indument","Leaf, abaxial surface",["glabrous","pubescent"]),
 ("venation","Venation",["brochidodromous","eucamptodromous to craspedodromous"]),
 ("leaf-base","Leaf base (simple leaves)",["cordate, 3-nerved","rounded, 1–2-nerved"]),
 ("leaflet-margin","Leaflet margin (compound leaves)",["entire, veins not beyond margin","toothed, apicules > 2 mm","untoothed, apicules < 2 mm"]),
 ("inflorescence-position","Inflorescence position",["cauliflorous (on trunk)","ramiflorous (on branches)"]),
 ("calyx","Calyx, external colour",["yellowish-green","crimson to purplish","ochraceous to ferruginous"]),
 ("corolla-indument","Corolla",["glabrous","pubescent"]),
 ("ligule-shape","Petal ligule shape",["filiform","widened, expanded"]),
 ("ligule","Ligule length relative to claw",["> 10× claw","2–10× claw","about equal or longer","shorter than claw"]),
 ("petal-veins","Petal veins",["1–3","4–6","7 or more"]),
 ("staminodes","Staminodes",["petaloid, elliptic-ovate","lanceolate","filiform"]),
 ("fruit-surface","Fruit surface",["smooth / rugose, not ridged","slightly 5-ridged","5–10-ridged","deeply 10-ridged","tuberculate"]),
 ("fruit-indument","Fruit epicarp",["glabrous","pubescent"]),
 ("germination","Germination",["hypogeal","epigeal"]),
]

HERR = {"growth":["monopodial"],"leaf-division":["palmately compound"],"petiole":["> 3 cm"],"stipules":["> 1.5 cm"],
        "pulvinus":None,"indument":None,"venation":None,"leaf-base":None,
        "inflorescence-position":["cauliflorous (on trunk)"],"calyx":["crimson to purplish","ochraceous to ferruginous"],
        "ligule-shape":["filiform"],"fruit-surface":["deeply 10-ridged"],"fruit-indument":None,"germination":None}
SYMP = {"growth":["sympodial"],"leaf-division":["simple"],"petiole":["< 3 cm"],"stipules":["< 1.5 cm"],"leaflet-margin":None,
        "ligule-shape":["widened, expanded"]}
SYMP4b = dict(SYMP, **{"pulvinus":["no"],"indument":["pubescent"],"venation":["eucamptodromous to craspedodromous"],
        "calyx":["crimson to purplish","ochraceous to ferruginous"],"corolla-indument":["pubescent","glabrous"],"fruit-indument":["pubescent"]})

MATRIX = {
 "dugandia": dict(HERR, **{"leaflet-margin":["entire, veins not beyond margin"],"petal-veins":["7 or more"],"staminodes":["lanceolate"],
                           "ligule":["> 10× claw","2–10× claw"],"corolla-indument":None}),
 "subcymbicalyx": dict(HERR, **{"leaflet-margin":["toothed, apicules > 2 mm"],"petal-veins":["4–6","7 or more"],"staminodes":None,
                           "ligule":["> 10× claw"],"corolla-indument":["glabrous","pubescent"]}),
 "herrania-subsect": dict(HERR, **{"leaflet-margin":["untoothed, apicules < 2 mm"],"petal-veins":["4–6","7 or more"],"staminodes":None,
                           "ligule":["2–10× claw"],"corolla-indument":["pubescent","glabrous"]}),
 "theobroma": dict(SYMP, **{"pulvinus":["yes"],"indument":["glabrous"],"venation":["brochidodromous"],"leaf-base":None,
                           "inflorescence-position":None,"calyx":["yellowish-green"],"corolla-indument":["glabrous"],
                           "ligule":["shorter than claw","about equal or longer"],"petal-veins":None,"staminodes":None,
                           "fruit-surface":None,"fruit-indument":["glabrous"],"germination":None}),
 "glossopetalum": dict(SYMP4b, **{"leaf-base":None,"inflorescence-position":None,"ligule":["about equal or longer"],
                           "petal-veins":["7 or more"],"staminodes":["petaloid, elliptic-ovate"],
                           "fruit-surface":["smooth / rugose, not ridged"],"germination":None}),
 "telmatocarpus": dict(SYMP4b, **{"leaf-base":None,"inflorescence-position":None,"ligule":["shorter than claw"],
                           "petal-veins":["4–6"],"staminodes":["filiform","lanceolate"],
                           "fruit-surface":["5–10-ridged"],"germination":["hypogeal"]}),
 "rhytidocarpus": dict(SYMP4b, **{"leaf-base":["cordate, 3-nerved"],"inflorescence-position":["ramiflorous (on branches)"],
                           "ligule":["shorter than claw"],"petal-veins":["1–3"],"staminodes":["filiform","lanceolate"],
                           "fruit-surface":["tuberculate","5–10-ridged"],"fruit-indument":["glabrous"],"germination":["epigeal"]}),
 "oreanthes": dict(SYMP4b, **{"leaf-base":["rounded, 1–2-nerved"],"inflorescence-position":["cauliflorous (on trunk)"],
                           "ligule":["shorter than claw"],"petal-veins":["1–3"],"staminodes":["filiform","lanceolate"],
                           "fruit-surface":["smooth / rugose, not ridged","slightly 5-ridged"],"fruit-indument":["pubescent"],"germination":["epigeal"]}),
}
