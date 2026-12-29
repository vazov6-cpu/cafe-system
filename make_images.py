"""Генерує SVG-ілюстрації страв у static/img (запуск: python make_images.py)."""
import math, os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "static", "img")
W = 400

def svg(bg, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} 300">'
            f'<rect width="{W}" height="300" fill="{bg}"/>'
            f'<ellipse cx="200" cy="262" rx="150" ry="14" fill="#0000001f"/>{body}</svg>')

def circ(cx, cy, r, fill, extra=""):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" {extra}/>'

def bowl(fill_in, rim="#fff"):
    return (circ(200, 150, 112, "#e8e1d8") + circ(200, 150, 104, rim) + circ(200, 150, 82, fill_in)
            + circ(200, 150, 82, "none", 'stroke="#00000014" stroke-width="3"'))

def scatter(n, cx, cy, r, fn, seed=1):
    out = []
    for i in range(n):
        a = i * 2.399 + seed
        d = r * math.sqrt((i + .5) / n)
        out.append(fn(cx + d * math.cos(a), cy + d * math.sin(a), i))
    return "".join(out)

def steam(x):
    return f'<path d="M{x} 70 q-10 -18 0 -34 q10 -16 0 -30" fill="none" stroke="#ffffffaa" stroke-width="5" stroke-linecap="round"/>'

images = {}

# борщ
body = bowl("#b3202a") + circ(200, 150, 60, "#c92d38", 'opacity=".7"')
body += scatter(9, 200, 150, 62, lambda x, y, i: f'<rect x="{x-6:.0f}" y="{y-4:.0f}" width="12" height="8" rx="3" fill="#8e1420" transform="rotate({i*40} {x:.0f} {y:.0f})"/>')
body += '<path d="M150 150 q50 -26 100 0" fill="none" stroke="#fff" stroke-width="9" stroke-linecap="round" opacity=".95"/>'
body += circ(200, 144, 14, "#fff") + circ(200, 144, 7, "#f2e6a8")
body += scatter(5, 200, 150, 50, lambda x, y, i: f'<path d="M{x:.0f} {y:.0f} l6 -10 l4 10z" fill="#3f8a3a"/>', 3)
body += steam(170) + steam(230)
images["borsch"] = svg("#ffd9d2", body)

# бульйон
body = bowl("#f1b84b") + circ(200, 150, 70, "#f6c968", 'opacity=".8"')
body += scatter(8, 200, 150, 58, lambda x, y, i: f'<circle cx="{x:.0f}" cy="{y:.0f}" r="5" fill="none" stroke="#e29a1e" stroke-width="2.5"/>')
body += scatter(6, 200, 150, 52, lambda x, y, i: f'<rect x="{x-8:.0f}" y="{y-3:.0f}" width="16" height="6" rx="3" fill="#f7e3b0" transform="rotate({i*55} {x:.0f} {y:.0f})"/>', 2)
body += circ(228, 128, 11, "#fff") + circ(228, 128, 5, "#f2d05a")
body += scatter(4, 190, 160, 40, lambda x, y, i: f'<circle cx="{x:.0f}" cy="{y:.0f}" r="3" fill="#3f8a3a"/>', 5)
body += steam(170) + steam(230)
images["broth"] = svg("#fff0c2", body)

# вареники
body = circ(200, 150, 120, "#e8e1d8") + circ(200, 150, 112, "#fff")
def vareник(x, y, rot):
    return (f'<g transform="rotate({rot} {x} {y})"><path d="M{x-34} {y} a34 28 0 0 1 68 0 q-34 8 -68 0z" fill="#f7e4b8" stroke="#d9b877" stroke-width="2.5"/>'
            f'<path d="M{x-30} {y+1} q30 9 60 0" fill="none" stroke="#d9b877" stroke-width="2" stroke-dasharray="3 3"/></g>')
for x, y, r in [(155, 120, -15), (232, 112, 12), (190, 168, 4), (262, 170, -20), (130, 178, 18)]:
    body += vareник(x, y, r)
body += circ(205, 120, 13, "#fff") + circ(205, 120, 6, "#f2e6a8")
body += scatter(7, 200, 150, 70, lambda x, y, i: f'<rect x="{x:.0f}" y="{y:.0f}" width="9" height="4" rx="2" fill="#4e9a3d" transform="rotate({i*50} {x:.0f} {y:.0f})"/>', 7)
body += scatter(6, 200, 165, 70, lambda x, y, i: f'<rect x="{x:.0f}" y="{y:.0f}" width="8" height="4" rx="2" fill="#a05a2c" transform="rotate({i*70} {x:.0f} {y:.0f})"/>', 9)
images["vareniki"] = svg("#e3efd1", body)

# котлета по-київськи + картопля
body = circ(200, 150, 120, "#e8e1d8") + circ(200, 150, 112, "#fff")
body += '<path d="M120 160 q-6 -58 70 -62 q74 -2 76 52 q-4 52 -74 52 q-66 0 -72 -42z" fill="#d98a2b"/>'
body += '<path d="M132 156 q-2 -42 58 -46 q56 0 60 38" fill="none" stroke="#f1b867" stroke-width="10" stroke-linecap="round" opacity=".7"/>'
body += scatter(10, 195, 150, 52, lambda x, y, i: f'<circle cx="{x:.0f}" cy="{y:.0f}" r="3" fill="#a85f14" opacity=".6"/>', 4)
body += circ(262, 214, 22, "#f8e9a9") + circ(236, 224, 18, "#f6dd8c") + circ(285, 200, 14, "#f8e9a9")
body += scatter(5, 262, 212, 22, lambda x, y, i: f'<circle cx="{x:.0f}" cy="{y:.0f}" r="2.5" fill="#3f8a3a"/>', 1)
body += '<path d="M105 226 l30 -10 l8 16 l-30 10z" fill="#4e9a3d"/><path d="M118 232 l12 -18" stroke="#fff" stroke-width="2"/>'
images["kotleta"] = svg("#ffe2c2", body)

# грецький салат
body = circ(200, 150, 120, "#e8e1d8") + circ(200, 150, 112, "#fff") + circ(200, 150, 90, "#a8d27a", 'opacity=".55"')
for x, y, r in [(150, 120, 20), (200, 105, 20), (250, 125, 20), (170, 170, 20), (235, 175, 20), (200, 140, 22)]:
    body += circ(x, y, r, "#e5473d") + circ(x, y, r - 8, "#ef6a5f")
body += scatter(7, 200, 150, 70, lambda x, y, i: f'<rect x="{x-9:.0f}" y="{y-9:.0f}" width="18" height="18" rx="3" fill="#fff" stroke="#e3dccb" stroke-width="2" transform="rotate({i*30} {x:.0f} {y:.0f})"/>', 2)
body += scatter(7, 200, 150, 72, lambda x, y, i: f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="7" ry="5" fill="#3b2a3d"/>', 8)
body += scatter(9, 200, 150, 76, lambda x, y, i: f'<path d="M{x-10:.0f} {y:.0f} a10 10 0 0 1 20 0" fill="none" stroke="#7fb24d" stroke-width="4"/>', 5)
images["salat"] = svg("#d9f0cf", body)

# сирники
body = circ(200, 150, 120, "#e8e1d8") + circ(200, 150, 112, "#fff")
for x, y in [(160, 175), (240, 170), (200, 135)]:
    body += circ(x, y + 6, 46, "#b9742a") + circ(x, y, 46, "#e0a24e") + circ(x, y, 34, "#ebb766")
body += scatter(8, 200, 150, 70, lambda x, y, i: f'<circle cx="{x:.0f}" cy="{y:.0f}" r="2.5" fill="#fff" opacity=".9"/>', 2)
body += '<path d="M185 118 q15 -10 30 0 q8 14 -4 24 q-14 8 -26 -4z" fill="#fff" opacity=".95"/>'
body += circ(200, 125, 9, "#c92d38") + circ(197, 122, 3, "#ffffff90")
body += circ(262, 120, 9, "#7a2a6e") + circ(278, 128, 8, "#7a2a6e") + circ(270, 112, 7, "#9b3a8e")
images["syrnyky"] = svg("#ffe9f0", body)

# узвар
body = '<path d="M130 70 h140 l-12 170 q-2 16 -18 16 h-80 q-16 0 -18 -16z" fill="#ffffffaa" stroke="#ffffff" stroke-width="5"/>'
body += '<path d="M138 100 h124 l-10 136 q-2 10 -12 10 h-80 q-10 0 -12 -10z" fill="#b8501f"/><path d="M138 100 h124 l-3 36 h-118z" fill="#cf6a2e"/>'
body += circ(165, 150, 14, "#6e2e12") + circ(205, 190, 15, "#e8a53c") + circ(235, 140, 13, "#8b3a1a") + circ(180, 215, 11, "#e8a53c") + circ(228, 220, 12, "#6e2e12")
body += '<path d="M150 80 l100 0" stroke="#fff" stroke-width="5" opacity=".6"/>'
body += '<rect x="240" y="40" width="9" height="150" rx="4" fill="#d9c9a3" transform="rotate(14 244 40)"/>'
images["uzvar"] = svg("#ffe5cc", body)

# кава
body = circ(200, 160, 112, "#e8e1d8") + circ(200, 160, 104, "#fff") + circ(200, 160, 62, "#5b3b2b")
body += circ(200, 160, 62, "none", 'stroke="#f4efe7" stroke-width="10"') + circ(200, 160, 50, "#3b2418")
body += circ(200, 160, 44, "#4a2f20") + '<path d="M170 150 q30 -20 60 0 q-30 -4 -60 0z" fill="#c99564" opacity=".8"/>'
body += '<path d="M262 160 q42 -2 42 26 q0 28 -42 26" fill="none" stroke="#e8e1d8" stroke-width="14" stroke-linecap="round"/>'
body += scatter(5, 120, 230, 30, lambda x, y, i: f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="9" ry="6" fill="#5b3b2b" transform="rotate({i*40} {x:.0f} {y:.0f})"/><path d="M{x-6:.0f} {y:.0f} q6 -3 12 0" stroke="#3b2418" fill="none" stroke-width="1.5" transform="rotate({i*40} {x:.0f} {y:.0f})"/>', 1)
body += steam(185) + steam(215)
images["coffee"] = svg("#e9dcc9", body)


def plate():
    return circ(200, 150, 120, "#e8e1d8") + circ(200, 150, 112, "#fff")

# грибний крем-суп
body = bowl("#c9a77c") + circ(200, 150, 68, "#d8b98f", 'opacity=".9"')
body += '<path d="M150 150 q25 -22 50 0 q25 22 50 0" fill="none" stroke="#f6ecd9" stroke-width="9" stroke-linecap="round"/>'
body += scatter(7, 200, 150, 52, lambda x, y, i: f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="9" ry="5" fill="#8a5a36" transform="rotate({i*35} {x:.0f} {y:.0f})"/>', 3)
body += scatter(6, 200, 150, 58, lambda x, y, i: f'<circle cx="{x:.0f}" cy="{y:.0f}" r="2.5" fill="#4e9a3d"/>', 8)
body += steam(170) + steam(230)
images["gribnyi"] = svg("#efe3d3", body)

# брускета
body = plate()
for x, y, r in [(150, 135, -12), (232, 128, 10), (190, 190, 4)]:
    body += f'<g transform="rotate({r} {x} {y})"><rect x="{x-48}" y="{y-30}" width="96" height="60" rx="14" fill="#d9a85f"/><rect x="{x-42}" y="{y-24}" width="84" height="48" rx="10" fill="#efc884"/></g>'
    body += scatter(9, x, y, 30, lambda a, b, i: f'<rect x="{a-5:.0f}" y="{b-4:.0f}" width="10" height="8" rx="2" fill="#d63a2f"/>', x)
    body += f'<path d="M{x-8} {y-4} q10 -16 20 0 q-10 8 -20 0z" fill="#3f8a3a"/>'
images["bruschetta"] = svg("#f9dfcf", body)

# деруни
body = plate()
for x, y in [(150, 130), (240, 125), (160, 195), (245, 195)]:
    body += circ(x, y + 5, 42, "#a9701f") + circ(x, y, 42, "#d9a043") + circ(x, y, 32, "#e6b55c")
    body += scatter(10, x, y, 30, lambda a, b, i: f'<circle cx="{a:.0f}" cy="{b:.0f}" r="2.4" fill="#a9701f" opacity=".7"/>', x)
body += circ(200, 160, 22, "#fff") + circ(200, 160, 12, "#f7f1e1")
body += scatter(5, 200, 160, 16, lambda x, y, i: f'<path d="M{x:.0f} {y:.0f} l5 -9 l3 9z" fill="#3f8a3a"/>', 2)
images["deruny"] = svg("#fff0d2", body)

# голубці
body = plate()
for x, y, r in [(150, 135, -10), (240, 130, 8), (195, 192, 0)]:
    body += f'<g transform="rotate({r} {x} {y})"><ellipse cx="{x}" cy="{y}" rx="55" ry="32" fill="#c5d08c"/><ellipse cx="{x}" cy="{y-6}" rx="46" ry="22" fill="#d6e0a0"/>'
    body += f'<path d="M{x-44} {y-4} q44 -26 88 0 q-44 20 -88 0z" fill="#cf4a2c" opacity=".9"/><path d="M{x-30} {y} q30 -10 60 0" stroke="#e8705a" stroke-width="3" fill="none"/></g>'
body += scatter(7, 200, 160, 80, lambda x, y, i: f'<path d="M{x:.0f} {y:.0f} l5 -9 l3 9z" fill="#3f8a3a"/>', 6)
images["holubtsi"] = svg("#fbe0d4", body)

# лосось зі спаржею
body = plate()
body += '<path d="M105 150 q10 -50 90 -48 q80 4 95 52 q-10 44 -92 44 q-86 0 -93 -48z" fill="#f08a5d"/>'
body += '<path d="M120 150 q10 -34 74 -34 q64 2 78 38" fill="none" stroke="#f7b093" stroke-width="10" stroke-linecap="round"/>'
for k in range(5):
    body += f'<path d="M{135+k*28} 128 q14 22 -4 50" fill="none" stroke="#fde3d3" stroke-width="3" opacity=".85"/>'
body += '<path d="M255 205 a30 30 0 0 1 50 -14 l-20 30z" fill="#f4d23c"/><path d="M262 205 a22 22 0 0 1 36 -10" stroke="#fff6bf" stroke-width="3" fill="none"/>'
for k in range(4):
    body += f'<rect x="{110+k*14}" y="228" width="8" height="46" rx="4" fill="#5aa23f" transform="rotate(-62 {114+k*14} 250)"/>'
images["salmon"] = svg("#dcefee", body)

# карбонара
body = plate() + circ(200, 150, 92, "#f1e3c3")
for r, w in [(72, 9), (58, 9), (44, 9), (30, 9), (16, 9)]:
    body += circ(200, 150, r, "none", f'stroke="#e9c872" stroke-width="{w}"')
    body += circ(200, 150, r, "none", f'stroke="#f6dc94" stroke-width="3" stroke-dasharray="14 10"')
body += scatter(12, 200, 150, 70, lambda x, y, i: f'<rect x="{x-6:.0f}" y="{y-3:.0f}" width="12" height="6" rx="2" fill="#a2473a" transform="rotate({i*50} {x:.0f} {y:.0f})"/>', 4)
body += circ(200, 150, 16, "#fff3c7") + circ(200, 150, 9, "#f2a81d")
body += scatter(14, 200, 150, 78, lambda x, y, i: f'<circle cx="{x:.0f}" cy="{y:.0f}" r="1.8" fill="#2b2118"/>', 9)
images["carbonara"] = svg("#f7ead2", body)

# піца маргарита
body = circ(200, 155, 118, "#c58a4a") + circ(200, 155, 108, "#e3a857") + circ(200, 155, 94, "#f4d36b")
for x, y in [(155, 120), (235, 118), (258, 180), (200, 200), (140, 185), (200, 150)]:
    body += circ(x, y, 22, "#d63a2f", 'opacity=".9"') + circ(x - 4, y - 4, 9, "#ec6a55", 'opacity=".7"')
for x, y in [(185, 105), (275, 150), (170, 160), (225, 175), (205, 125)]:
    body += circ(x, y, 14, "#fffbe9")
for x, y, r in [(150, 150, 0), (240, 150, 70), (200, 215, 30), (205, 95, -30)]:
    body += f'<path d="M{x-10} {y} q10 -16 20 0 q-10 14 -20 0z" fill="#3f8a3a" transform="rotate({r} {x} {y})"/>'
body += '<path d="M200 55 V255 M98 155 H302 M128 85 L272 225 M272 85 L128 225" stroke="#00000016" stroke-width="2"/>'
images["pizza"] = svg("#ead9bf", body)

# бургер
body = '<ellipse cx="200" cy="228" rx="118" ry="16" fill="#00000012"/>'
body += '<path d="M100 120 q0 -62 100 -62 q100 0 100 62z" fill="#d98e3b"/><path d="M112 114 q10 -44 88 -46" fill="none" stroke="#efb764" stroke-width="9" stroke-linecap="round"/>'
body += scatter(9, 200, 98, 62, lambda x, y, i: f'<ellipse cx="{x:.0f}" cy="{min(y,114):.0f}" rx="5" ry="2.8" fill="#fbe9c3" transform="rotate({i*30} {x:.0f} {min(y,114):.0f})"/>', 2)
body += '<path d="M92 124 q20 14 36 0 q20 14 36 0 q20 14 36 0 q20 14 36 0 q20 14 36 0 v14 h-180z" fill="#5aa23f"/>'
body += '<rect x="100" y="134" width="200" height="16" rx="8" fill="#d63a2f"/>'
body += '<path d="M100 150 h200 l-26 24 l-26 -24 l-26 24 l-26 -24 l-26 24 l-26 -24z" fill="#f4c430"/>'
body += '<rect x="96" y="150" width="208" height="34" rx="17" fill="#6a3a24"/><rect x="104" y="156" width="192" height="8" rx="4" fill="#84513a" opacity=".7"/>'
body += '<path d="M104 188 h192 q0 36 -96 36 q-96 0 -96 -36z" fill="#d98e3b"/>'
images["burger"] = svg("#f3e0c8", body)

# цезар
body = plate() + circ(200, 150, 92, "#9fcf6b", 'opacity=".6"')
for x, y, r in [(150, 135, -20), (210, 105, 10), (250, 150, 40), (180, 190, 0), (235, 195, 25)]:
    body += f'<ellipse cx="{x}" cy="{y}" rx="38" ry="20" fill="#78b84a" transform="rotate({r} {x} {y})"/><path d="M{x-30} {y} h60" stroke="#b6dd8a" stroke-width="3" transform="rotate({r} {x} {y})"/>'
body += scatter(8, 200, 150, 66, lambda x, y, i: f'<rect x="{x-8:.0f}" y="{y-8:.0f}" width="16" height="16" rx="3" fill="#e2b266" stroke="#c28a3c" stroke-width="2" transform="rotate({i*25} {x:.0f} {y:.0f})"/>', 5)
body += scatter(6, 200, 150, 70, lambda x, y, i: f'<path d="M{x-12:.0f} {y:.0f} q12 -10 24 0 q-12 6 -24 0z" fill="#fff6d6" stroke="#e9d9a0" stroke-width="1.5"/>', 11)
body += scatter(4, 200, 150, 52, lambda x, y, i: f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="14" ry="9" fill="#f3d9a8" stroke="#c9a566" stroke-width="2"/>', 14)
images["caesar"] = svg("#e4efd5", body)

# тірамісу
body = plate()
body += '<rect x="110" y="104" width="180" height="22" rx="6" fill="#4a2e22"/>'
body += '<rect x="110" y="126" width="180" height="24" fill="#f6ecd6"/><rect x="110" y="150" width="180" height="24" fill="#b88a5a"/>'
body += '<rect x="110" y="174" width="180" height="24" fill="#f6ecd6"/><rect x="110" y="198" width="180" height="20" rx="6" fill="#b88a5a"/>'
body += scatter(14, 200, 112, 80, lambda x, y, i: f'<circle cx="{x:.0f}" cy="{min(max(y,108),122):.0f}" r="2" fill="#6b4331"/>', 3)
body += circ(262, 96, 10, "#7a2a6e") + circ(276, 104, 9, "#9b3a8e") + '<path d="M255 84 q6 -12 14 -4" stroke="#3f8a3a" stroke-width="3" fill="none"/>'
images["tiramisu"] = svg("#efe2d6", body)

# капучино
body = circ(200, 165, 112, "#e8e1d8") + circ(200, 165, 104, "#fff") + circ(200, 165, 66, "#c89a6b")
body += circ(200, 165, 60, "#f2e3cf") + '<path d="M200 192 q-30 -22 -22 -38 q10 -14 22 2 q12 -16 22 -2 q8 16 -22 38z" fill="#b6845a"/>'
body += '<path d="M268 165 q42 -2 42 26 q0 28 -42 26" fill="none" stroke="#e8e1d8" stroke-width="14" stroke-linecap="round"/>'
body += steam(185) + steam(215)
images["cappuccino"] = svg("#eadfd0", body)

# лимонад
body = '<path d="M135 70 h130 l-12 170 q-2 16 -18 16 h-70 q-16 0 -18 -16z" fill="#ffffffaa" stroke="#fff" stroke-width="5"/>'
body += '<path d="M143 98 h114 l-10 138 q-2 10 -12 10 h-70 q-10 0 -12 -10z" fill="#f6e27a"/><path d="M143 98 h114 l-3 30 h-108z" fill="#faeea0"/>'
for x, y, r in [(170, 150, 10), (222, 175, 20), (186, 210, 30), (232, 135, -15)]:
    body += f'<rect x="{x-17}" y="{y-17}" width="34" height="34" rx="7" fill="#ffffffa0" stroke="#fff" stroke-width="2" transform="rotate({r} {x} {y})"/>'
body += circ(264, 84, 36, "#f4d23c") + circ(264, 84, 30, "#fbe98a", 'stroke="#f4d23c" stroke-width="2"')
for k in range(8):
    body += f'<path d="M264 84 L{264+30*math.cos(k*math.pi/4):.0f} {84+30*math.sin(k*math.pi/4):.0f}" stroke="#f4d23c" stroke-width="2"/>'
body += '<path d="M150 80 q10 -26 30 -18 q-4 22 -30 18z" fill="#3f8a3a"/><path d="M168 70 q10 -26 30 -18 q-4 22 -30 18z" fill="#4e9a3d"/>'
body += '<rect x="232" y="30" width="9" height="150" rx="4" fill="#e4572e" transform="rotate(14 236 30)"/>'
images["lemonade"] = svg("#f7f3c8", body)

for name, content in images.items():
    open(os.path.join(OUT, name + ".svg"), "w", encoding="utf-8").write(content)
print("OK:", len(images))
