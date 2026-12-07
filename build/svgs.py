# Original schematic drawings (not to scale) used on the Characters page.
def st(w=2, c="#3b2a1f"):
    return f'stroke="{c}" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-linejoin="round"'
S = st()
LEAF = 'fill="#9bbf7a" stroke="#3b2a1f" stroke-width="1.5"'

def wrap(w, h, body, label):
    return (f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{label}" xmlns="http://www.w3.org/2000/svg">'
            f'<style>text{{font:13px system-ui,sans-serif;fill:#3b2a1f}}</style>{body}</svg>')

def leafshape(cx, cy, rx, ry, rot=0, fill=LEAF):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" transform="rotate({rot} {cx} {cy})" {fill}/>'

def palm(x, y, scale, side):
    """small palmate leaf: petiole from (x,y) out to one side, then 5 leaflets"""
    px = x + side * 34 * scale; py = y - 8 * scale
    g = f'<line x1="{x}" y1="{y}" x2="{px}" y2="{py}" {st(1.5)}/>'
    for a in (-60, -30, 0, 30, 60):
        rot = a + (90 if side > 0 else -90) - side * 20
        g += f'<g transform="rotate({rot} {px} {py})"><ellipse cx="{px}" cy="{py-14*scale}" rx="{4.5*scale}" ry="{14*scale}" {LEAF}/></g>'
    return g

def growth():
    m = f'<line x1="90" y1="235" x2="90" y2="30" {st(5)}/>'
    for y, sc in [(45, .8), (95, 1.0), (150, 1.1)]:
        m += palm(90, y, sc, -1) + palm(90, y + 12, sc, 1)
    m += '<text x="90" y="258" text-anchor="middle">monopodial</text><text x="150" y="20" style="font-size:11px">single leader</text>'
    p = f'<line x1="270" y1="235" x2="270" y2="130" {st(5)}/>'
    for dx in (-70, -35, 35, 70):
        p += f'<path d="M270 130 Q{270+dx*0.6} 110 {270+dx} 120" {st(3)}/>'
        p += leafshape(270 + dx, 128, 6, 14, 90 if dx > 0 else -90)
    p += f'<path d="M272 175 Q292 140 288 60" {st(3)} stroke-dasharray="5 4"/>'
    p += '<circle cx="270" cy="130" r="5" fill="#c0702a"/><text x="232" y="160" text-anchor="end" style="font-size:11px">jorquette</text>'
    p += '<text x="296" y="70" style="font-size:11px">new chupon</text>'
    p += '<text x="270" y="258" text-anchor="middle">sympodial</text>'
    return wrap(380, 265, m + p, "Monopodial versus sympodial growth")

def leaf_division():
    simple = (f'<line x1="70" y1="230" x2="70" y2="200" {S}/>'
              f'<path d="M70 200 C20 160 30 70 70 30 C110 70 120 160 70 200Z" {LEAF}/>'
              f'<line x1="70" y1="200" x2="70" y2="35" {st(1)}/>'
              '<text x="35" y="255">simple</text>')
    comp = f'<line x1="250" y1="235" x2="250" y2="150" {S}/>'
    for a in (-70, -35, 0, 35, 70):
        comp += f'<g transform="rotate({a} 250 150)"><path d="M250 150 C228 120 232 70 250 45 C268 70 272 120 250 150Z" {LEAF}/></g>'
    comp += '<text x="185" y="255">palmately compound</text><text x="258" y="215">petiole</text>'
    return wrap(360, 265, simple + comp, "Simple versus palmately compound leaves")

def pulvinus():
    b = (f'<path d="M30 60 C120 20 260 20 340 60 C260 100 120 100 30 60Z" {LEAF}/>'
         f'<line x1="30" y1="60" x2="30" y2="60" {S}/>'
         f'<rect x="-40" y="54" width="70" height="12" rx="3" fill="#c9b18f" stroke="#3b2a1f"/>')
    b = (f'<path d="M150 70 C220 30 330 30 380 70 C330 110 220 110 150 70Z" {LEAF}/>'
         f'<line x1="40" y1="70" x2="150" y2="70" {st(4)}/>'
         '<ellipse cx="135" cy="70" rx="14" ry="8" fill="#c0702a" stroke="#3b2a1f"/>'
         '<ellipse cx="52" cy="70" rx="12" ry="7" fill="#c0702a" stroke="#3b2a1f"/>'
         '<text x="105" y="105">pulvinus</text><text x="30" y="105">pulvinus</text>'
         '<text x="160" y="135">swollen petiole ends (e.g. T. cacao)</text>')
    return wrap(400, 145, b, "Pulvinate leaf")

def venation():
    out = ''
    for i, (name, kind) in enumerate([("brochidodromous", "b"), ("eucamptodromous", "e"), ("craspedodromous", "c")]):
        x = 20 + i * 130
        lp = f'M{x+55} 20 C{x+5} 70 {x+5} 160 {x+55} 210 C{x+105} 160 {x+105} 70 {x+55} 20Z'
        out += f'<clipPath id="v{i}"><path d="{lp}"/></clipPath><path d="{lp}" {LEAF}/><g clip-path="url(#v{i})">'
        out += f'<line x1="{x+55}" y1="22" x2="{x+55}" y2="208" {st(1.5)}/>'
        for j, y in enumerate((70, 110, 150, 185)):
            for sgn in (-1, 1):
                if kind == "c":
                    ex = x + 55 + sgn * (40 if y < 180 else 25)
                    out += f'<path d="M{x+55} {y} L{ex} {y-25}" {st(1.2)}/>'
                elif kind == "e":
                    out += f'<path d="M{x+55} {y} Q{x+55+sgn*30} {y-10} {x+55+sgn*30} {y-35}" {st(1.2)}/>'
                else:
                    out += f'<path d="M{x+55} {y} Q{x+55+sgn*34} {y-4} {x+55+sgn*30} {y-28} Q{x+55+sgn*26} {y-44} {x+55+sgn*6} {y-36}" {st(1.2)}/>'
        out += f'</g><text x="{x+55}" y="232" text-anchor="middle">{name}</text>'
    return wrap(400, 262, out, "Leaf venation types")

def leaflet_margin():
    out = ''
    labels = ["entire margin", "toothed; apicules &gt; 2 mm", "apicules &lt; 2 mm"]
    for i, lab in enumerate(labels):
        x = 15 + i * 130
        out += f'<path d="M{x+55} 20 C{x+15} 70 {x+15} 150 {x+55} 210 C{x+95} 150 {x+95} 70 {x+55} 20Z" {LEAF}/>'
        out += f'<line x1="{x+55}" y1="22" x2="{x+55}" y2="208" {st(1.2)}/>'
        if i > 0:
            ln = 16 if i == 1 else 5
            for y in (60, 95, 130, 165):
                for sgn in (-1, 1):
                    ex = x + 55 + sgn * 37
                    out += f'<line x1="{x+55}" y1="{y+20}" x2="{ex}" y2="{y}" {st(1)}/>'
                    out += f'<line x1="{ex}" y1="{y}" x2="{ex+sgn*ln}" y2="{y-ln*0.6}" stroke="#c0702a" stroke-width="2.5"/>'
        out += f'<text x="{x+55}" y="232" text-anchor="middle" style="font-size:12px">{lab}</text>'
    return wrap(400, 245, out, "Leaflet margins and apicules")

def petal():
    def one(x, lig_len, lig_w, lab):
        g = (f'<line x1="{x}" y1="230" x2="{x}" y2="185" {st(4)}/>'
             f'<path d="M{x-22} 185 C{x-26} 150 {x+26} 150 {x+22} 185 Z" fill="#e6b8a8" stroke="#3b2a1f"/>')
        if lig_w < 6:
            g += f'<path d="M{x} 158 C{x+10} {158-lig_len*0.4} {x-12} {158-lig_len*0.7} {x+4} {158-lig_len}" stroke="#a3253c" stroke-width="{lig_w}" fill="none"/>'
        else:
            g += f'<path d="M{x} 160 C{x-lig_w} {160-lig_len*0.3} {x-lig_w} {160-lig_len} {x} {160-lig_len} C{x+lig_w} {160-lig_len} {x+lig_w} {160-lig_len*0.3} {x} 160Z" fill="#a3253c" stroke="#3b2a1f"/>'
        g += f'<text x="{x-45}" y="252">{lab}</text>'
        return g
    body = one(70, 140, 3, "filiform, long") + one(200, 70, 26, "widened, ≈ claw") + one(320, 22, 18, "short")
    body += ('<text x="82" y="215" style="font-size:11px">claw</text>'
             '<text x="95" y="175" style="font-size:11px">hood</text>'
             '<text x="80" y="60" style="font-size:11px">ligule</text>')
    return wrap(400, 262, body, "Petal parts: claw, hood and ligule")

def staminodes():
    out = ''
    shapes = [("petaloid, elliptic-ovate", 22), ("lanceolate", 9), ("filiform", 2)]
    for i, (lab, w) in enumerate(shapes):
        x = 70 + i * 130
        if w > 3:
            out += f'<path d="M{x} 200 C{x-w} 150 {x-w} 70 {x} 40 C{x+w} 70 {x+w} 150 {x} 200Z" fill="#a3253c" stroke="#3b2a1f"/>'
        else:
            out += f'<path d="M{x} 200 L{x} 40" stroke="#a3253c" stroke-width="3"/>'
        out += f'<text x="{x}" y="228" text-anchor="middle">{lab}</text>'
    return wrap(400, 240, out, "Staminode shapes")

def fruit_surface():
    out = ''
    items = [("smooth", 0, False), ("5-ridged", 5, False), ("10-ridged", 10, False), ("tuberculate", 10, True)]
    for i, (lab, ridges, tub) in enumerate(items):
        cx = 50 + i * 100
        out += f'<ellipse cx="{cx}" cy="110" rx="36" ry="75" fill="#d9b44a" stroke="#3b2a1f" stroke-width="1.5"/>'
        for k in range(1, ridges // 2 + 1 if ridges else 0):
            off = 36 * k / (ridges // 2 + 1)
            for sgn in (-1, 1):
                out += f'<path d="M{cx} 36 Q{cx+sgn*off*1.6} 110 {cx} 184" stroke="#3b2a1f" stroke-width="1" fill="none"/>'
        if tub:
            for (dx, dy) in [(-15, 70), (12, 90), (-8, 120), (18, 140), (-20, 150), (4, 60), (0, 105), (-22, 100), (20, 115)]:
                out += f'<circle cx="{cx+dx}" cy="{dy}" r="4.5" fill="#b0892e" stroke="#3b2a1f" stroke-width=".8"/>'
        out += f'<text x="{cx-35}" y="210">{lab}</text>'
    return wrap(400, 220, out, "Fruit surface types")

def inflorescence():
    def tree(x, caul):
        g = f'<line x1="{x}" y1="230" x2="{x}" y2="70" {st(8)}/>'
        for dx, y in [(-60, 80), (60, 70), (-45, 110)]:
            g += f'<line x1="{x}" y1="{y+20}" x2="{x+dx}" y2="{y}" {st(3)}/>'
            if not caul:
                for t in (0.6, 0.85):
                    g += f'<circle cx="{x+dx*t}" cy="{y+20-20*t+4}" r="4" fill="#a3253c"/>'
        if caul:
            for y in (140, 165, 190, 210):
                g += f'<circle cx="{x-7}" cy="{y}" r="4" fill="#a3253c"/><circle cx="{x+7}" cy="{y+8}" r="4" fill="#a3253c"/>'
        return g
    body = tree(100, True) + tree(290, False)
    body += '<text x="40" y="252">cauliflorous (trunk)</text><text x="220" y="252">ramiflorous (branches)</text>'
    return wrap(400, 262, body, "Cauliflorous versus ramiflorous inflorescences")

def leaf_base():
    a = (f'<path d="M100 60 C40 40 15 80 30 130 C50 190 90 215 100 230 C110 215 150 190 170 130 C185 80 160 40 100 60Z" {LEAF}/>'
         f'<line x1="100" y1="25" x2="100" y2="60" {S}/>'
         f'<path d="M100 60 L100 225 M100 60 L45 150 M100 60 L155 150" {st(1.2)}/>'
         '<text x="40" y="252">cordate, 3-nerved</text>')
    b = (f'<path d="M290 55 C240 55 235 110 245 150 C258 200 285 222 290 232 C295 222 322 200 335 150 C345 110 340 55 290 55Z" {LEAF}/>'
         f'<line x1="290" y1="25" x2="290" y2="55" {S}/>'
         f'<line x1="290" y1="55" x2="290" y2="228" {st(1.2)}/>'
         '<text x="235" y="252">rounded base</text>')
    return wrap(400, 262, a + b, "Leaf base shapes")

def germination():
    soil = '<rect x="0" y="150" width="400" height="80" fill="#c9b18f"/>'
    hyp = (f'<ellipse cx="100" cy="175" rx="22" ry="14" fill="#7a4b2a" stroke="#3b2a1f"/>'
           f'<line x1="100" y1="165" x2="100" y2="60" {st(3,"#3e7a2e")}/>'
           + leafshape(85, 55, 6, 16, -50) + leafshape(115, 55, 6, 16, 50) +
           f'<path d="M100 185 L100 225" {S}/>'
           '<text x="100" y="252" text-anchor="middle">hypogeal</text><text x="128" y="180" style="font-size:11px">cotyledons stay in the seed, below ground</text>')
    epi = (f'<line x1="300" y1="150" x2="300" y2="70" {st(3,"#3e7a2e")}/>'
           '<ellipse cx="282" cy="80" rx="16" ry="9" fill="#d9b44a" stroke="#3b2a1f"/>'
           '<ellipse cx="318" cy="80" rx="16" ry="9" fill="#d9b44a" stroke="#3b2a1f"/>'
           + leafshape(300, 45, 6, 16, 0) +
           f'<path d="M300 150 L300 225" {S}/>'
           '<text x="300" y="252" text-anchor="middle">epigeal</text><text x="338" y="84" style="font-size:11px">cotyledons</text>')
    return wrap(400, 262, soil + hyp + epi, "Hypogeal versus epigeal germination")

def acumen():
    b = (f'<path d="M30 70 C100 20 250 25 300 65 L380 70 L300 76 C250 115 100 120 30 70Z" {LEAF}/>'
         f'<line x1="30" y1="70" x2="380" y2="70" {st(1)}/>'
         '<path d="M300 92 L380 92" stroke="#c0702a" stroke-width="2"/><text x="315" y="110">acumen</text>'
         '<path d="M30 130 L300 130" stroke="#3b2a1f" stroke-width="1" stroke-dasharray="4 3"/><text x="120" y="148">blade</text>')
    return wrap(400, 160, b, "Leaf acumen")

DRAW = {
 "growth": growth, "leaf-division": leaf_division, "pulvinus": pulvinus, "venation": venation,
 "leaflet-margin": leaflet_margin, "ligule": petal, "staminodes": staminodes, "fruit-surface": fruit_surface,
 "inflorescence-position": inflorescence, "leaf-base": leaf_base, "germination": germination, "acumen": acumen,
}
