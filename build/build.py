#!/usr/bin/env python3
"""Builds the static Theobroma key site into ../docs (GitHub Pages can serve from /docs or root).
Edit data.py / photos.py / svgs.py, then run:  python3 build.py
"""
import json, os, html, shutil
from data import *
from photos import photos_for, INAT_TAXON
from svgs import DRAW

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "docs")
E = html.escape
SPEC = {s[0]: dict(key=s[0], name=s[1], auth=s[2], pub=s[3], group=s[4], alt=s[5]) for s in SPECIES}
LIC = {"cc0": "CC0", "cc-by": "CC BY", "cc-by-sa": "CC BY-SA", "cc-by-nc": "CC BY-NC", "cc-by-nc-sa": "CC BY-NC-SA"}
LIC_URL = {"cc0": "https://creativecommons.org/publicdomain/zero/1.0/", "cc-by": "https://creativecommons.org/licenses/by/4.0/",
           "cc-by-sa": "https://creativecommons.org/licenses/by-sa/4.0/", "cc-by-nc": "https://creativecommons.org/licenses/by-nc/4.0/",
           "cc-by-nc-sa": "https://creativecommons.org/licenses/by-nc-sa/4.0/"}

GLOSS = {
 "growth": ("Growth form", "Monopodial trees grow from a single continuous leader, with leaves in tiers along it. Sympodial trees (like cacao) grow a vertical stem that ends in a <em>jorquette</em>, a whorl of 3–5 fan branches; height is gained when a new upright shoot (chupon) grows from below the jorquette."),
 "leaf-division": ("Leaf division", "Simple leaves have one undivided blade. Palmately compound leaves have several leaflets attached at one point at the tip of a long petiole, like fingers on a hand. In this key, compound leaves = sect. <em>Herrania</em>."),
 "petiole": ("Petiole length", "Length of the leaf stalk. More than 3 cm in sect. <em>Herrania</em>; under 3 cm in simple-leaved species."),
 "stipules": ("Stipule length", "Stipules are the paired appendages at the base of the petiole. Longer than 1.5 cm in sect. <em>Herrania</em>; shorter in simple-leaved species."),
 "pulvinus": ("Pulvinus", "A swollen joint at one or both ends of the petiole that lets the leaf move. Leaves of <em>T. cacao</em> have pulvini; those of other simple-leaved groups do not."),
 "indument": ("Indumentum", "Hairiness of a surface. <em>Glabrous</em> = hairless; <em>pubescent</em> = hairy. Check the lower (abaxial) leaf surface, the corolla and the fruit skin (epicarp) with a hand lens."),
 "venation": ("Venation", "The path of the secondary veins. <em>Brochidodromous</em>: they loop and join each other inside the margin. <em>Eucamptodromous</em>: they curve towards the apex and fade before the margin. <em>Craspedodromous</em>: they run straight to the margin."),
 "leaf-base": ("Leaf base", "<em>Cordate</em>: heart-shaped, with two lobes either side of the petiole, here with 3 main veins from the base (<em>T. bicolor</em>). <em>Rounded</em>: an even curve (sect. <em>Oreanthes</em>)."),
 "acumen": ("Acumen", "The drawn-out tip of the leaf. The key compares its length with the blade; the wording “up to 10×” / “>10×” is reproduced as published."),
 "leaflet-margin": ("Leaflet margin & apicules", "In compound-leaved species the secondary veins may run out beyond the leaflet edge as small points (apicules). Measure them: longer than 2 mm and on a toothed margin → subsect. <em>Subcymbicalyx</em>; shorter than 2 mm on an untoothed margin → subsect. <em>Herrania</em>; veins not reaching beyond an entire margin → subsect. <em>Dugandia</em>."),
 "inflorescence-position": ("Inflorescence position", "<em>Cauliflorous</em>: flowers borne on the trunk; <em>ramiflorous</em>: flowers borne on the branches."),
 "flower-number": ("Flowers per inflorescence", "<em>Few-flowered</em> (about 1–3) versus <em>many-flowered</em> (10 or more) clusters."),
 "calyx": ("Calyx", "The outer whorl of the flower (sepals). Note how many sepals (3 in sect. <em>Herrania</em>, 3–5 elsewhere) and their outer colour."),
 "corolla-indument": ("Corolla indumentum", "Whether the petals are hairy (pubescent) or hairless (glabrous)."),
 "ligule": ("Petal: claw, hood and ligule", "Each petal has a narrow basal <em>claw</em>, a concave <em>hood</em>, and a terminal blade, the <em>ligule</em>. The key uses the ligule's shape (filiform = thread-like, or widened) and its length relative to the claw."),
 "petal-veins": ("Petal veins", "Count the veins running along the petal (or its claw) with a hand lens: 1–3, 4–6, or 7 or more."),
 "staminodes": ("Staminodes", "Sterile, stamen-like structures alternating with the fertile stamens. <em>Petaloid, elliptic-ovate</em> (broad, petal-like), <em>lanceolate</em> (lance-shaped) or <em>filiform</em> (thread-like)."),
 "fruit-surface": ("Fruit surface", "The fruit skin (epicarp) can be smooth or rugose (wrinkled), shallowly 5-ridged, 10-ridged, or covered in warty bumps (tuberculate)."),
 "germination": ("Germination", "<em>Hypogeal</em>: the cotyledons stay below ground in the seed. <em>Epigeal</em>: the cotyledons are lifted above the soil."),
}
MATRIX_ANCHOR = {"ligule-shape": "ligule", "fruit-indument": "indument"}

def rel(depth):
    return "../" * depth

def page(title, body, depth=0, active=""):
    r = rel(depth)
    nav = [("index.html", "Home"), ("key.html", "Dichotomous key"), ("multi.html", "Multi-access key"),
           ("characters.html", "Characters"), ("species.html", "All species"), ("about.html", "Sources & credits")]
    navh = "".join(f'<a href="{r}{h}"{" aria-current=page" if h == active else ""}>{t}</a>' for h, t in nav)
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)} · Theobroma key</title>
<link rel="stylesheet" href="{r}assets/style.css">
</head><body>
<header class="site"><a class="brand" href="{r}index.html"><span class="pod" aria-hidden="true"></span><span><i>Theobroma</i> key</span></a>
<nav>{navh}</nav></header>
<main>{body}</main>
<footer>Key, diagnoses and citations from Colli-Silva et al. (2024), <i>Brittonia</i>, <a href="{DOI}">doi:10.1007/s12228-024-09783-1</a> (CC BY 4.0). Photos from iNaturalist contributors under the licences shown. <a href="{r}about.html">Sources &amp; credits</a>.</footer>
</body></html>"""

def fig(p, depth, cls="ph"):
    lic = LIC.get(p["lic"], p["lic"])
    return (f'<figure class="{cls}"><a href="https://www.inaturalist.org/observations/{p["obs"]}"><img loading="lazy" src="{p["src"]}" alt="{E(p["shows"])}"></a>'
            f'<figcaption><b>{E(p["shows"].capitalize())}</b> · {E(p["place"])}<br>© {E(p["author"])}, <a href="{LIC_URL[p["lic"]]}">{lic}</a> · <a href="https://www.inaturalist.org/observations/{p["obs"]}">iNaturalist</a></figcaption></figure>')

def sp_link(k, depth, italic=True):
    s = SPEC[k]
    return f'<a href="{rel(depth)}species/{k}.html"><i>{E(s["name"])}</i></a>'

def gname(g):
    n = GROUPS[g]["name"]
    return n.replace("T. sect. ", "<i>T.</i> sect. <i>").replace("T. subsect. ", "<i>T.</i> subsect. <i>") + "</i>"

def lead_dest(lead, depth):
    kind, v = lead["to"]
    if kind == "c":
        via = f'<span class="via">You are in {gname(lead["via"])} · </span>' if lead.get("via") else ""
        return f'{via}<a class="go" href="{rel(depth)}key.html#c{v}">Go to couplet {v} →</a>'
    return f'<a class="go end" href="{rel(depth)}groups/{v}.html">{gname(v)} →</a>'

def path_to(group):
    n, l = GROUPS[group]["couplet"]
    path = [(n, l)]
    while n in PARENT:
        n, l = PARENT[n]
        path.append((n, l))
    return list(reversed(path))

def group_species(g):
    if g == "herrania-sect":
        return [s for s in SPEC if SPEC[s]["group"] in GROUPS[g]["children"]]
    return [s for s in SPEC if SPEC[s]["group"] == g]

def path_html(group, depth):
    items = ""
    for n, l in path_to(group):
        items += f'<li><a href="{rel(depth)}key.html#c{n}">{n}{l}</a> {E(KEY[n][l]["text"])}</li>'
    return f'<ol class="path">{items}</ol>'

# ---------------------------------------------------------------- pages
def build_index():
    cards = "".join(
        f'<a class="tile" href="groups/{g}.html"><span>{gname(g)}</span><small>{len(group_species(g))} sp.</small></a>'
        for g in ["theobroma", "telmatocarpus", "rhytidocarpus", "oreanthes", "glossopetalum", "herrania-sect"])
    hero = photos_for("purpureum")[1]
    body = f"""
<section class="hero">
 <div><h1>Identify <i>Theobroma</i></h1>
 <p class="lede">An illustrated, interactive version of the key to the sections and subsections of <i>Theobroma</i> sensu lato (including <i>Herrania</i>) from Colli-Silva et al. (2024), with a page for each of the 40 accepted species.</p>
 <p><a class="btn" href="key.html#c1">Start the key</a> <a class="btn ghost" href="multi.html">Filter by characters</a></p></div>
 <img src="{photos_for('cacao')[3]['src']}" alt="Cacao flowers on the trunk">
</section>
<section class="grid2">
 <div class="note"><h2>How far does this key go?</h2>
 <p>The published key takes you to <b>section or subsection</b>. Three groups contain a single species (<i>T. cacao</i>, <i>T. bicolor</i>, <i>T. dugandii</i>), so for those the key reaches species. For the other groups, each group page shows all its species side by side with photographs, so you can compare; species-level keys are in the monographs of Cuatrecasas (1964; simple-leaved species) and Schultes (1958; <i>Herrania</i>).</p></div>
 <div class="note"><h2>Two ways to key</h2>
 <p><b>Dichotomous key</b>: the published couplets, verbatim, one at a time, with drawings and photos of each character.<br>
 <b>Multi-access key</b>: tick only the characters you can see (e.g. a sterile herbarium specimen or a fruit on the ground) and the groups that don't fit drop out.</p></div>
</section>
<h2>The groups</h2><div class="tiles">{cards}</div>
<figure class="wide"><img src="{FIG1}" alt="Figure 1 of Colli-Silva et al. 2024: phylogeny and distribution map of the sections of Theobroma">
<figcaption>Fig. 1 from Colli-Silva et al. (2024): the new infrageneric classification of <i>Theobroma</i> (including <i>Herrania</i>), based on the phylogeny of Bossa-Castro et al. (2024), with approximate distributions. CC BY 4.0.</figcaption></figure>
"""
    return page("Home", body, 0, "index.html")

def build_key():
    out = ['<h1>Dichotomous key</h1><p class="lede">Key to the sections and subsections of <i>Theobroma</i> sensu lato, reproduced verbatim from Colli-Silva et al. (2024). Read both leads, choose the one that fits your plant. The tags under each lead open drawings and definitions on the <a href="characters.html">Characters</a> page.</p>',
           '<p class="toolbar"><button id="mode" type="button">Show the whole key</button> <a href="key.html#c1" id="restart">Restart at couplet 1</a></p>']
    for n, c in KEY.items():
        back = ""
        if n in PARENT:
            pn, pl = PARENT[n]
            back = f'<a class="back" href="#c{pn}">← back to couplet {pn}</a>'
        leads = ""
        for l in "ab":
            ld = c[l]
            chips = " ".join(f'<a class="chip" href="characters.html#{ch}">{E(GLOSS[ch][0])}</a>' for ch in ld["chars"] if ch in GLOSS)
            pics = ""
            for k, i in ld["pics"]:
                ps = photos_for(k)
                if i < len(ps):
                    p = ps[i]
                    pics += f'<figure class="mini"><img loading="lazy" src="{p["src"]}" alt="{E(p["shows"])}"><figcaption><i>{E(SPEC[k]["name"])}</i>: {E(p["shows"])} · © {E(p["author"])} ({LIC[p["lic"]]})</figcaption></figure>'
            if not pics:
                pics = '<p class="nopic">No openly licensed photos found; see the drawings on the <a href="characters.html">Characters</a> page.</p>'
            leads += f'''<div class="lead"><div class="lt"><span class="num">{n}{l}.</span> {E(ld["text"])}</div>
<div class="minis">{pics}</div><div class="chips">{chips}</div><div class="dest">{lead_dest(ld, 0)}</div></div>'''
        out.append(f'<section class="couplet" id="c{n}"><h2>Couplet {n} {back}</h2><div class="leads">{leads}</div></section>')
    out.append('<script src="assets/key.js"></script>')
    return page("Dichotomous key", "\n".join(out), 0, "key.html")

def build_group(g):
    G = GROUPS[g]
    d = 1
    sp = group_species(g)
    parent = f'<p>Part of <a href="{G["parent"]}.html">{gname(G["parent"])}</a>.</p>' if G.get("parent") else ""
    kids = ""
    if G.get("children"):
        kids = "<h2>Subsections</h2><p>Continue at <a href='../key.html#c2'>couplet 2</a> to place your plant in a subsection:</p><ul>" + "".join(
            f'<li><a href="{c}.html">{gname(c)}</a> ({len(group_species(c))} sp.)</li>' for c in G["children"]) + "</ul>"
    n, l = G["couplet"]
    cards = ""
    for k in sp:
        ps = photos_for(k)
        img = f'<img loading="lazy" src="{ps[0]["src"]}" alt="">' if ps else '<div class="noimg">no open photo</div>'
        sub = f'<small>{gname(SPEC[k]["group"])}</small>' if g == "herrania-sect" else ""
        cards += f'<a class="spcard" href="../species/{k}.html">{img}<span><i>{E(SPEC[k]["name"])}</i> {E(SPEC[k]["auth"])}</span>{sub}</a>'
    mono = ""
    if len(sp) == 1:
        mono = f'<p class="result">Only one species in this group: {sp_link(sp[0], d)}.</p>'
    body = f"""<p class="crumbs"><a href="../key.html#c{n}">← Back to couplet {n}</a> · <a href="../key.html#c1">Restart key</a></p>
<h1>{gname(g)}</h1>{parent}{mono}
<div class="grid2"><div><h2>Diagnosis</h2><p>{E(G["diag"])}</p><p class="small">{E(G["syn"])}</p></div>
<div><h2>Path through the key</h2>{path_html(g, d)}</div></div>
{kids}
<h2>Species ({len(sp)})</h2>
<p class="small">The published key stops here. Compare the photographs, then check the species descriptions in Cuatrecasas (1964) or Schultes (1958) and herbarium material.</p>
<div class="spgrid">{cards}</div>"""
    return page(G["name"], body, d)

def build_species(k):
    s = SPEC[k]; g = s["group"]; G = GROUPS[g]; d = 1
    n, l = G["couplet"]
    ps = photos_for(k)
    gallery = "".join(fig(p, d) for p in ps) if ps else (
        '<p class="nopic">No research-grade iNaturalist photos with an open licence were found for this species. '
        f'See herbarium specimens on <a href="https://www.gbif.org/occurrence/gallery?q={s["name"].replace(" ", "%20")}">GBIF</a>.</p>')
    sect = gname(G["parent"]) + " › " + gname(g) if G.get("parent") else gname(g)
    common = f'<p class="common">Common name: {E(COMMON[k])}</p>' if k in COMMON else ""
    alt = f'<p><b>Also known as / basionym:</b> <i>{E(s["alt"])}</i></p>' if s["alt"] else ""
    tax = INAT_TAXON.get(k)
    q = s["name"].replace(" ", "+")
    links = [f'<a href="https://powo.science.kew.org/results?q={q}">POWO</a>',
             f'<a href="https://www.gbif.org/species/search?q={q}">GBIF</a>',
             f'<a href="https://www.tropicos.org/name/Search?name={q}">Tropicos</a>']
    if tax:
        links.insert(0, f'<a href="https://www.inaturalist.org/taxa/{tax}">iNaturalist</a>')
    sibs = [x for x in SPEC if SPEC[x]["group"] == g and x != k]
    sibh = ", ".join(sp_link(x, d) for x in sibs) if sibs else "none (monotypic group)"
    body = f"""<p class="crumbs"><a href="../key.html#c{n}">← Back to the key (couplet {n})</a> · <a href="../groups/{g}.html">{gname(g)}</a> · <a href="../species.html">All species</a></p>
<h1><i>{E(s["name"])}</i> <span class="auth">{E(s["auth"])}</span></h1>
<p class="small">{E(s["pub"])}</p>{common}
<p><b>Classification:</b> {sect}</p>{alt}
<div class="gallery">{gallery}</div>
<div class="grid2"><div><h2>Group diagnosis</h2><p>{E(G["diag"])}</p>
<p class="small">Colli-Silva et al. (2024) give diagnoses at section and subsection level; this text applies to every species in the group.</p></div>
<div><h2>How the key gets here</h2>{path_html(g, d)}</div></div>
<h2>Other species in this group</h2><p>{sibh}</p>
<h2>More information</h2><p>{" · ".join(links)}</p>
<p><a class="btn" href="../key.html#c1">Key another plant</a></p>"""
    return page(s["name"], body, d)

def build_species_index():
    order = ["theobroma", "telmatocarpus", "rhytidocarpus", "oreanthes", "glossopetalum", "dugandia", "subcymbicalyx", "herrania-subsect"]
    out = '<h1>All 40 species</h1><p class="lede">Arranged by the classification of Colli-Silva et al. (2024).</p>'
    for g in order:
        out += f'<h2><a href="groups/{g}.html">{gname(g)}</a></h2><ul class="cols">' + "".join(
            f'<li>{sp_link(k, 0)} <span class="auth">{E(SPEC[k]["auth"])}</span>{" · <span class=small>" + E(COMMON[k]) + "</span>" if k in COMMON else ""}</li>'
            for k in group_species(g)) + "</ul>"
    return page("All species", out, 0, "species.html")

CHAR_PICS = {
 "growth": [], "leaf-division": [("asperum", 1), ("angustifolium", 1)], "pulvinus": [],
 "indument": [("bernoullii", 2)], "venation": [("subincanum", 3)], "leaf-base": [("bicolor", 3)],
 "leaflet-margin": [("cuatrecasasianum", 3), ("purpureum", 3)],
 "inflorescence-position": [("velutinum", 0), ("simiarum", 3)], "flower-number": [("speciosum", 0), ("mammosum", 0)],
 "calyx": [("albiflorum", 1)], "ligule": [("asperum", 0), ("kanukuense", 2), ("grandiflorum", 0)],
 "petal-veins": [("glaucum", 1)], "staminodes": [("velutinum", 2)],
 "fruit-surface": [("grandiflorum", 3), ("gileri", 1), ("mariae", 1), ("bicolor", 0)], "germination": [], "acumen": [],
 "corolla-indument": [("balaense", 0)], "petiole": [("camargoanum", 0)], "stipules": [],
}

def build_characters():
    out = '<h1>Characters &amp; states</h1><p class="lede">Every character used in the key, with schematic drawings (not to scale) and examples from photographs. Use a hand lens for hairs, petal veins and apicules.</p><nav class="toc">' + \
          " ".join(f'<a href="#{k}">{E(v[0])}</a>' for k, v in GLOSS.items()) + "</nav>"
    for k, (t, txt) in GLOSS.items():
        svg = DRAW[k]() if k in DRAW else ""
        pics = ""
        for sk, i in CHAR_PICS.get(k, []):
            ps = photos_for(sk)
            if i < len(ps):
                p = ps[i]
                pics += f'<figure class="mini"><img loading="lazy" src="{p["src"]}" alt="{E(p["shows"])}"><figcaption><a href="species/{sk}.html"><i>{E(SPEC[sk]["name"])}</i></a>: {E(p["shows"])} · © {E(p["author"])} ({LIC[p["lic"]]})</figcaption></figure>'
        used = [f'<a href="key.html#c{n}">{n}</a>' for n, c in KEY.items() if any(k in c[l]["chars"] for l in "ab")]
        out += f'''<section class="char" id="{k}"><h2>{E(t)}</h2><div class="charbody"><div><p>{txt}</p>
<p class="small">Used in couplet{"s" if len(used) > 1 else ""}: {", ".join(used) or "—"}</p></div>
<div class="draw">{svg}</div></div><div class="minis">{pics}</div></section>'''
    return page("Characters", out, 0, "characters.html")

def build_multi():
    data = {"chars": [{"id": c, "name": n, "states": s, "anchor": MATRIX_ANCHOR.get(c, c)} for c, n, s in CHARS],
            "groups": {g: {"name": gname(g), "n": len(group_species(g)),
                           "species": [[k, SPEC[k]["name"]] for k in group_species(g)],
                           "states": {c: MATRIX[g].get(c) for c, _, _ in CHARS}} for g in MATRIX}}
    body = f"""<h1>Multi-access key</h1>
<p class="lede">Select the states you can see, in any order. Groups whose published description contradicts a selection are dropped. Characters not stated for a group in the key never exclude it. The matrix is derived from the leads of the published key; the <a href="key.html#c1">dichotomous key</a> is the authoritative version.</p>
<div class="multi"><form id="mform"></form>
<aside><div id="result"></div><button type="button" id="reset">Clear all</button></aside></div>
<script>window.MATRIX={json.dumps(data, ensure_ascii=False)};</script><script src="assets/multi.js"></script>"""
    return page("Multi-access key", body, 0, "multi.html")

def build_about():
    rows = ""
    from photos import ROWS
    for r in ROWS:
        rows += f'<tr><td><a href="species/{r[0]}.html"><i>{E(SPEC[r[0]]["name"])}</i></a></td><td>{E(r[6])}</td><td>{E(r[2])}</td><td><a href="{LIC_URL[r[3]]}">{LIC[r[3]]}</a></td><td><a href="https://www.inaturalist.org/observations/{r[4]}">{r[4]}</a></td></tr>'
    body = f"""<h1>Sources &amp; credits</h1>
<h2>Key and taxonomy</h2><p>{E(CITATION)} <a href="{DOI}">{DOI}</a>. Published open access under <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>. The key text, group diagnoses, nomenclatural citations and Fig. 1 are reproduced from that article. Changes made here: the key is split into interactive steps, linked to illustrations, and re-expressed as a character matrix for the multi-access key.</p>
<h2>Further reading for species-level identification</h2>
<ul><li>Cuatrecasas, J. 1964. Cacao and its allies: a taxonomic revision of the genus <i>Theobroma</i>. Contributions from the United States National Herbarium 35(6): 379–614.</li>
<li>Schultes, R.E. 1958. A synopsis of the genus <i>Herrania</i>. Journal of the Arnold Arboretum 39: 216–295.</li>
<li>Bossa-Castro, A.M. et al. 2024. The phylogeny of <i>Theobroma</i> and <i>Herrania</i> (cited in Colli-Silva et al. 2024 as the basis for the classification).</li></ul>
<h2>Drawings</h2><p>The schematic drawings on the Characters page were made for this site and are not to scale.</p>
<h2>Photographs</h2><p>Photos are shown from research-grade iNaturalist observations whose authors chose an open licence. Most are <b>CC BY-NC</b> (non-commercial use only). Identifications are the community's and have not been checked against specimens. Click any photo to open the observation.</p>
<table class="credits"><thead><tr><th>Species</th><th>Shows</th><th>Photographer</th><th>Licence</th><th>Observation</th></tr></thead><tbody>{rows}</tbody></table>"""
    return page("Sources & credits", body, 0, "about.html")

def write(path, text):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(text)

def main():
    if os.path.isdir(ROOT):
        shutil.rmtree(ROOT)
    here = os.path.dirname(os.path.abspath(__file__))
    shutil.copytree(os.path.join(here, "assets"), os.path.join(ROOT, "assets"))
    write("index.html", build_index())
    write("key.html", build_key())
    write("multi.html", build_multi())
    write("characters.html", build_characters())
    write("species.html", build_species_index())
    write("about.html", build_about())
    for g in GROUPS:
        write(f"groups/{g}.html", build_group(g))
    for k in SPEC:
        write(f"species/{k}.html", build_species(k))
    write(".nojekyll", "")
    print("built", len(SPEC), "species,", len(GROUPS), "groups ->", os.path.normpath(ROOT))

if __name__ == "__main__":
    main()
