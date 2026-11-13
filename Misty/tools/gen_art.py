"""
Genera imágenes de REFERENCIA (provisionales) para el prototipo de Misty:
  - map.png            1920x1080  mapa ilustrado de Arequipa
  - bg_<lugar>.png     3840x1080  panorámicas
Estilo: ilustración plana, paleta diurna (el tinte de tarde/noche lo aplica Ren'Py).
SVG -> PNG con Chromium (Playwright).
"""
import math, os, random, sys

OUT = sys.argv[1] if len(sys.argv) > 1 else "out"
os.makedirs(OUT, exist_ok=True)
W, H = 3840, 1080

# Paleta
SKY_T, SKY_B = "#7aa6d6", "#e4edf2"
SILLAR, SILLAR_S, SILLAR_D = "#efe8dc", "#d9cfbf", "#bfb3a0"
VOLC, VOLC_D, SNOW = "#8d8189", "#6f6670", "#f5f4f2"
GREEN, GREEN_D, GREEN_L = "#7c9a52", "#5f7d3d", "#a3b86c"
WOOD, WOOD_D = "#9a6a44", "#6f4a2e"


def svg(w, h, body, defs=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
            f'<defs>{defs}'
            f'<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{SKY_T}"/>'
            f'<stop offset="1" stop-color="{SKY_B}"/></linearGradient>'
            f'<linearGradient id="haze" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff" stop-opacity="0"/>'
            f'<stop offset="1" stop-color="#ffffff" stop-opacity="0.55"/></linearGradient>'
            f'</defs>{body}</svg>')


def rect(x, y, w, h, fill, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" {extra}/>'


def sky(w=W, h=H):
    return rect(0, 0, w, h, "url(#sky)")


def watermark(w=W, h=H):
    return (f'<text x="{w-40}" y="{h-30}" text-anchor="end" font-family="sans-serif" font-size="26" '
            f'fill="#000" fill-opacity="0.25" letter-spacing="3">IMAGEN DE REFERENCIA · PROVISIONAL</text>')


# ------------------------------------------------------------------ volcanes

def misti(cx, base, width, height, color=VOLC, snow=SNOW, fumarole=True):
    top = base - height
    hw = width / 2
    tw = width * 0.06
    p = (f'M{cx-hw},{base} C{cx-hw*0.55},{base-height*0.25} {cx-tw*2.2},{top+height*0.12} {cx-tw},{top} '
         f'L{cx+tw},{top} C{cx+tw*2.2},{top+height*0.12} {cx+hw*0.55},{base-height*0.25} {cx+hw},{base} Z')
    s = f'<path d="{p}" fill="{color}"/>'
    # ladera en sombra
    p2 = (f'M{cx},{top} L{cx+tw},{top} C{cx+tw*2.2},{top+height*0.12} {cx+hw*0.55},{base-height*0.25} {cx+hw},{base} '
          f'L{cx+hw*0.15},{base} Z')
    s += f'<path d="{p2}" fill="#000" fill-opacity="0.12"/>'
    # nieve
    sh = height * 0.22
    p3 = (f'M{cx-tw},{top} L{cx+tw},{top} C{cx+tw*1.8},{top+sh*0.5} {cx+tw*2.6},{top+sh*0.8} {cx+tw*3.2},{top+sh} '
          f'L{cx+tw*2.0},{top+sh*0.8} L{cx+tw*1.2},{top+sh*1.05} L{cx},{top+sh*0.75} L{cx-tw*1.3},{top+sh*1.1} '
          f'L{cx-tw*2.2},{top+sh*0.8} L{cx-tw*3.2},{top+sh} C{cx-tw*2.6},{top+sh*0.8} {cx-tw*1.8},{top+sh*0.5} {cx-tw},{top} Z')
    s += f'<path d="{p3}" fill="{snow}"/>'
    if fumarole:
        s += (f'<path d="M{cx+tw*0.3},{top} q{-30},{-40} {10},{-80} t{30},{-90}" stroke="#ffffff" '
              f'stroke-opacity="0.55" stroke-width="{max(6, width*0.008)}" fill="none" stroke-linecap="round"/>')
    return s


def chachani(x0, base, width, height, color="#9a8f92"):
    pts = [(0, 0), (0.12, 0.45), (0.22, 0.62), (0.3, 0.58), (0.4, 0.9), (0.48, 0.82), (0.56, 1.0),
           (0.66, 0.84), (0.74, 0.88), (0.86, 0.5), (1, 0)]
    d = "M" + " L".join(f"{x0+px*width},{base-py*height}" for px, py in pts) + " Z"
    s = f'<path d="{d}" fill="{color}"/>'
    snow = [(0.36, 0.78), (0.4, 0.9), (0.48, 0.82), (0.56, 1.0), (0.66, 0.84), (0.72, 0.82), (0.64, 0.76),
            (0.56, 0.86), (0.5, 0.74), (0.43, 0.8)]
    d2 = "M" + " L".join(f"{x0+px*width},{base-py*height}" for px, py in snow) + " Z"
    return s + f'<path d="{d2}" fill="{SNOW}" fill-opacity="0.9"/>'


def pichu(x0, base, width, height, color="#94898c"):
    pts = [(0, 0), (0.1, 0.5), (0.16, 0.62), (0.22, 0.55), (0.3, 0.85), (0.36, 0.72), (0.42, 0.95), (0.48, 0.7),
           (0.56, 1.0), (0.62, 0.74), (0.7, 0.86), (0.78, 0.6), (0.9, 0.42), (1, 0)]
    d = "M" + " L".join(f"{x0+px*width},{base-py*height}" for px, py in pts) + " Z"
    return f'<path d="{d}" fill="{color}"/>'


def ridge(y, color, amp=40, seed=1, w=W, step=120):
    rnd = random.Random(seed)
    pts = [(0, y)]
    x = 0
    while x <= w:
        pts.append((x, y - rnd.uniform(0, amp)))
        x += step
    d = "M0," + str(H) + " L" + " L".join(f"{px},{py}" for px, py in pts) + f" L{w},{H} Z"
    return f'<path d="{d}" fill="{color}"/>'


# ------------------------------------------------------------------ arquitectura

def arches(x, y, w, h, n, fill="#5b5048", opacity=0.55):
    s = ""
    aw = w / n
    for i in range(n):
        ax = x + i * aw + aw * 0.15
        iw = aw * 0.7
        r = iw / 2
        s += (f'<path d="M{ax},{y+h} L{ax},{y+r} A{r},{r} 0 0 1 {ax+iw},{y+r} L{ax+iw},{y+h} Z" '
              f'fill="{fill}" fill-opacity="{opacity}"/>')
    return s


def building(x, y, w, h, color=SILLAR, n_arch=0, arch_h=None, cornice=True):
    s = rect(x, y, w, h, color)
    s += rect(x, y, w, 14, SILLAR_S)
    if cornice:
        s += rect(x - 8, y - 10, w + 16, 14, SILLAR_D)
    if n_arch:
        ah = arch_h or h * 0.55
        s += arches(x + 10, y + h - ah, w - 20, ah, n_arch)
    return s


def palm(x, base, scale=1.0):
    h = 300 * scale
    s = (f'<path d="M{x},{base} Q{x+20*scale},{base-h*0.5} {x+6*scale},{base-h}" stroke="#7a5a3a" '
         f'stroke-width="{16*scale}" fill="none"/>')
    cx, cy = x + 6 * scale, base - h
    for a in range(0, 360, 40):
        r = math.radians(a)
        ex, ey = cx + math.cos(r) * 120 * scale, cy + math.sin(r) * 50 * scale + 30 * scale
        s += (f'<path d="M{cx},{cy} Q{(cx+ex)/2},{cy-40*scale} {ex},{ey}" stroke="{GREEN_D}" '
              f'stroke-width="{18*scale}" fill="none" stroke-linecap="round"/>')
    return s


def tree(x, base, r=90, color=GREEN, trunk="#6b5034"):
    return (rect(x - r * 0.12, base - r * 1.4, r * 0.24, r * 1.4, trunk)
            + f'<circle cx="{x}" cy="{base-r*1.6}" r="{r}" fill="{color}"/>'
            + f'<circle cx="{x+r*0.45}" cy="{base-r*1.3}" r="{r*0.7}" fill="{color}"/>'
            + f'<circle cx="{x-r*0.5}" cy="{base-r*1.35}" r="{r*0.65}" fill="{GREEN_D}" fill-opacity="0.6"/>')


def willow(x, base, r=130):
    s = rect(x - 14, base - r * 1.6, 28, r * 1.6, "#6b5034")
    for i in range(-5, 6):
        sx = x + i * r * 0.18
        s += (f'<path d="M{x},{base-r*1.7} Q{sx},{base-r*1.9} {sx+i*6},{base-r*0.4}" stroke="{GREEN_L}" '
              f'stroke-width="22" fill="none" stroke-linecap="round" stroke-opacity="0.9"/>')
    return s


def pot(x, base, flower="#d14a4a"):
    return (f'<path d="M{x-28},{base-50} L{x+28},{base-50} L{x+20},{base} L{x-20},{base} Z" fill="#b5643c"/>'
            f'<circle cx="{x-12}" cy="{base-62}" r="16" fill="{GREEN_D}"/><circle cx="{x+12}" cy="{base-64}" r="16" fill="{GREEN_D}"/>'
            f'<circle cx="{x}" cy="{base-76}" r="12" fill="{flower}"/><circle cx="{x-18}" cy="{base-70}" r="9" fill="{flower}"/>'
            f'<circle cx="{x+18}" cy="{base-72}" r="9" fill="{flower}"/>')


def floor(y, c1, c2, w=W, lines=True):
    s = (f'<linearGradient id="fl{y}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/>'
         f'<stop offset="1" stop-color="{c2}"/></linearGradient>')
    body = rect(0, y, w, H - y, f"url(#fl{y})")
    if lines:
        for i in range(1, 6):
            yy = y + (H - y) * (i / 6) ** 1.6
            body += f'<line x1="0" y1="{yy}" x2="{w}" y2="{yy}" stroke="#000" stroke-opacity="0.06" stroke-width="3"/>'
    return s, body


def stripes_awning(x, y, w, h, c1, c2, n=10):
    s = ""
    sw = w / n
    for i in range(n):
        s += rect(x + i * sw, y, sw, h, c1 if i % 2 == 0 else c2)
    for i in range(n):
        cx = x + i * sw + sw / 2
        s += f'<path d="M{x+i*sw},{y+h} A{sw/2},{sw/3} 0 0 0 {x+(i+1)*sw},{y+h} Z" fill="{c1 if i % 2 == 0 else c2}"/>'
    return s


# ================================================================== escenas

def scene_plaza():
    defs, fl = floor(860, "#e3d4b8", "#cbb894")
    b = sky()
    b += chachani(150, 760, 1500, 330)
    b += misti(2500, 780, 1500, 560)
    b += pichu(3150, 760, 900, 250)
    b += rect(0, 600, W, 260, "url(#haze)")
    # portales izquierda y derecha (dos pisos)
    b += building(-20, 470, 1060, 390, SILLAR, 0)
    b += arches(0, 520, 1020, 150, 7, opacity=0.45)
    b += arches(0, 690, 1020, 170, 7)
    b += building(2960, 470, 900, 390, SILLAR, 0)
    b += arches(2980, 520, 860, 150, 6, opacity=0.45)
    b += arches(2980, 690, 860, 170, 6)
    # catedral
    b += rect(1150, 420, 1700, 440, SILLAR)
    b += rect(1150, 420, 1700, 18, SILLAR_S)
    b += arches(1180, 600, 1640, 260, 9, opacity=0.5)
    for tx in (1170, 2690):
        b += rect(tx, 230, 160, 630, SILLAR) + rect(tx, 230, 160, 14, SILLAR_D)
        b += arches(tx + 25, 280, 110, 120, 1, opacity=0.6)
        b += f'<path d="M{tx-6},{230} L{tx+80},{150} L{tx+166},{230} Z" fill="{SILLAR_S}"/>'
        b += f'<circle cx="{tx+80}" cy="{140}" r="14" fill="{SILLAR_D}"/>'
    b += f'<path d="M1880,420 Q2000,300 2120,420 Z" fill="{SILLAR_S}"/>'
    b += rect(1930, 640, 140, 220, "#4d443d", 'fill-opacity="0.65" rx="70"')
    b += fl
    # fuente
    b += f'<ellipse cx="1950" cy="960" rx="230" ry="46" fill="{SILLAR_S}"/>'
    b += f'<ellipse cx="1950" cy="950" rx="200" ry="34" fill="#8fbcd4"/>'
    b += rect(1930, 830, 40, 120, SILLAR_D) + f'<ellipse cx="1950" cy="830" rx="80" ry="18" fill="{SILLAR_S}"/>'
    b += rect(1942, 760, 16, 70, SILLAR_D)
    # palmeras y bancas
    for px, sc in ((1080, 1.0), (2870, 1.0), (1460, 0.8), (2470, 0.8)):
        b += palm(px, 900, sc)
    for bx in (700, 3200):
        b += rect(bx, 930, 220, 18, WOOD) + rect(bx + 10, 948, 14, 40, WOOD_D) + rect(bx + 196, 948, 14, 40, WOOD_D)
    return svg(W, H, b + watermark(), defs)


def scene_casa():
    defs, fl = floor(820, "#a0714a", "#7e5537", lines=False)
    b = rect(0, 0, W, 820, "#e9dcc6")
    b += rect(0, 0, W, 60, "#d6c4a6")
    for x in range(0, W, 320):
        b += rect(x, 0, 30, 60, WOOD_D)  # vigas
    b += fl
    for x in range(0, W, 240):
        b += f'<line x1="{x}" y1="820" x2="{x-120}" y2="{H}" stroke="#000" stroke-opacity="0.08" stroke-width="3"/>'
    # puerta en arco
    b += f'<path d="M260,820 L260,420 A170,170 0 0 1 600,420 L600,820 Z" fill="{WOOD}"/>'
    b += f'<path d="M290,820 L290,430 A140,140 0 0 1 570,430 L570,820 Z" fill="{WOOD_D}" fill-opacity="0.5"/>'
    # escalera a la azotea
    for i in range(9):
        b += rect(760 + i * 55, 780 - i * 62, 260, 22, SILLAR_S)
        b += rect(760 + i * 55, 802 - i * 62, 260, 40, SILLAR_D, 'fill-opacity="0.5"')
    b += f'<text x="1050" y="210" font-family="sans-serif" font-size="30" fill="#8a7a66">↑ azotea</text>'
    # estantería
    b += rect(1300, 300, 300, 420, WOOD_D)
    for i in range(4):
        b += rect(1320, 330 + i * 100, 260, 10, WOOD)
        for k in range(8):
            c = ["#b55", "#5a7", "#57a", "#ca5", "#a6a"][k % 5]
            b += rect(1330 + k * 30, 270 + i * 100 + 40 + (k % 3) * 6, 22, 60 - (k % 3) * 6, c)
    # mesa y sillas
    b += rect(1600, 700, 640, 30, WOOD) + rect(1630, 730, 24, 120, WOOD_D) + rect(2186, 730, 24, 120, WOOD_D)
    b += f'<ellipse cx="1800" cy="690" rx="50" ry="12" fill="#fff" fill-opacity="0.8"/>'
    b += rect(1880, 640, 120, 60, "#f3eee2") + rect(1890, 650, 100, 6, "#999")
    for cx in (1560, 2250):
        b += rect(cx, 640, 30, 220, WOOD_D) + rect(cx - 40 if cx < 2000 else cx, 760, 70, 20, WOOD)
    # ventana grande con el Misti
    wx, wy, ww, wh = 2600, 170, 900, 540
    b += (f'<clipPath id="win"><rect x="{wx}" y="{wy}" width="{ww}" height="{wh}"/></clipPath>'
          f'<g clip-path="url(#win)">{rect(wx, wy, ww, wh, "url(#sky)")}'
          f'{misti(wx+ww*0.55, wy+wh+40, 900, 470)}{rect(wx, wy+wh-120, ww, 120, SILLAR_S)}'
          f'{arches(wx, wy+wh-120, ww, 80, 8, opacity=0.3)}</g>')
    b += f'<rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" fill="none" stroke="{WOOD}" stroke-width="28"/>'
    b += rect(wx + ww / 2 - 8, wy, 16, wh, WOOD) + rect(wx, wy + wh / 2 - 8, ww, 16, WOOD)
    b += rect(wx - 30, wy + wh, ww + 60, 30, SILLAR_D)
    for px in (3650, 2470, 120):
        b += pot(px, 830, "#e0a83a" if px > 3000 else "#d14a4a")
    return svg(W, H, b + watermark(), defs)


def scene_santa_catalina():
    defs, fl = floor(880, "#cfb894", "#b99f78")
    b = sky()
    b += misti(3200, 520, 900, 300)
    segs = [(0, 700, "#b4493b"), (700, 500, "#3f63a3"), (1200, 520, "#b4493b"),
            (2600, 520, "#3f63a3"), (3120, 720, "#b4493b")]
    for x, w, c in segs:
        b += rect(x, 300, w, 580, c)
        b += rect(x, 300, w, 16, "#000", 'fill-opacity="0.12"')
        b += rect(x + w * 0.3, 620, w * 0.4, 260, "#2e2622", 'fill-opacity="0.55" rx="10"')  # puerta
        b += rect(x + w * 0.15, 420, w * 0.18, 120, "#fff", 'fill-opacity="0.18"')
        b += rect(x + w * 0.67, 420, w * 0.18, 120, "#fff", 'fill-opacity="0.18"')
    # arco central al patio
    b += rect(1720, 260, 880, 620, SILLAR)
    b += f'<path d="M1880,880 L1880,560 A280,280 0 0 1 2440,560 L2440,880 Z" fill="#f7efe0"/>'
    b += f'<path d="M1880,880 L1880,560 A280,280 0 0 1 2440,560 L2440,880 Z" fill="none" stroke="{SILLAR_D}" stroke-width="18"/>'
    # patio interior: fuente y naranjo
    b += f'<ellipse cx="2160" cy="840" rx="150" ry="28" fill="{SILLAR_D}"/>'
    b += rect(2145, 760, 30, 80, SILLAR_D) + f'<ellipse cx="2160" cy="760" rx="60" ry="14" fill="{SILLAR_S}"/>'
    b += tree(2330, 860, 70, "#6f9645")
    b += fl
    for px in range(120, W, 330):
        b += pot(px, 900, ["#d14a4a", "#e07ab0", "#e0a83a"][(px // 330) % 3])
    # cartel
    b += rect(880, 560, 220, 150, "#3a302a") + rect(890, 570, 200, 130, "#efe6d4")
    for i in range(5):
        b += rect(905, 590 + i * 22, 170 - (i % 2) * 40, 8, "#8a7a66")
    b += rect(980, 710, 20, 170, "#3a302a")
    return svg(W, H, b + watermark(), defs)


def scene_sachaca():
    b = sky()
    b += chachani(150, 640, 1500, 300)
    b += misti(2250, 650, 1200, 420)
    b += pichu(2950, 640, 900, 230)
    b += rect(0, 500, W, 200, "url(#haze)")
    # ciudad lejana
    rnd = random.Random(3)
    for i in range(140):
        x = rnd.uniform(1200, 3500)
        hh = rnd.uniform(10, 34)
        b += rect(x, 650 - hh, rnd.uniform(18, 40), hh, rnd.choice([SILLAR, SILLAR_S, "#e2d6c3"]))
    # andenes de campiña
    for i, c in enumerate([GREEN_L, GREEN, "#8fa85c", GREEN_D, "#70903f"]):
        b += ridge(660 + i * 55, c, amp=25, seed=10 + i)
    for x in range(100, W, 260):
        b += tree(x + (x * 7) % 90, 770 + (x % 3) * 25, 34, GREEN_D)
    # torre de sillar
    tx = 820
    b += rect(tx, 210, 480, 690, SILLAR) + rect(tx, 210, 480, 16, SILLAR_D)
    for lvl in range(3):
        b += arches(tx + 30, 250 + lvl * 210, 420, 170, 3, opacity=0.5)
        b += rect(tx - 14, 430 + lvl * 210, 508, 16, SILLAR_D)
    b += f'<path d="M{tx-20},210 L{tx+240},120 L{tx+500},210 Z" fill="{SILLAR_S}"/>'
    # mirador: baranda en primer plano
    b += rect(0, 900, W, 180, "#cdbb98")
    b += rect(0, 880, W, 26, SILLAR_D)
    for x in range(0, W, 90):
        b += rect(x, 905, 20, 120, SILLAR_S)
    b += rect(0, 1020, W, 60, "#b8a582")
    # panel informativo
    b += rect(2080, 720, 280, 160, "#3a302a") + rect(2090, 730, 260, 140, "#efe6d4")
    b += chachani(2100, 820, 80, 40, "#9a8f92") + misti(2200, 820, 90, 60, fumarole=False) + pichu(2250, 820, 90, 30)
    b += rect(2210, 880, 20, 40, "#3a302a")
    return svg(W, H, b + watermark())


def scene_tienda():
    defs, fl = floor(860, "#bfb19a", "#a39478")
    b = rect(0, 0, W, 860, "#d8c9ad")
    b += rect(0, 0, W, 90, "#b9a88a")
    for x in range(120, W, 480):
        b += rect(x, 110, 260, 160, "#f4efe4", 'fill-opacity="0.8"')
        b += rect(x + 125, 110, 10, 160, "#b9a88a")
    b += fl
    # puesto de frutas
    b += stripes_awning(250, 330, 1150, 90, "#c8443c", "#f2ece0")
    b += rect(300, 420, 16, 440, WOOD_D) + rect(1334, 420, 16, 440, WOOD_D)
    b += rect(320, 700, 1010, 160, WOOD)
    rnd = random.Random(5)
    for k in range(5):
        cx = 380 + k * 195
        b += rect(cx, 640, 170, 70, WOOD_D)
        col = ["#e0a030", "#d24c3c", "#7aa840", "#f0c040", "#b04a8a"][k]
        for i in range(9):
            b += f'<circle cx="{cx+20+(i%5)*33}" cy="{640-(i//5)*24}" r="17" fill="{col}"/>'
    # puesto de ropa de abrigo
    b += stripes_awning(1520, 300, 1100, 90, "#3f63a3", "#f2ece0")
    b += rect(1560, 390, 16, 470, WOOD_D) + rect(2560, 390, 16, 470, WOOD_D)
    b += rect(1600, 430, 940, 10, "#555")
    for i in range(8):
        x = 1630 + i * 112
        c = ["#7a3b3b", "#3b5a7a", "#5a7a3b", "#c08a3a", "#555c66", "#8a4a6a", "#3b6a6a", "#a05a3a"][i]
        b += f'<path d="M{x},440 L{x+90},440 L{x+100},620 L{x+70},640 L{x+20},640 L{x-10},620 Z" fill="{c}"/>'
    for i in range(5):
        b += f'<ellipse cx="{1700+i*170}" cy="760" rx="60" ry="40" fill="{["#d24c3c","#e0a030","#3f63a3","#7aa840","#8a4a6a"][i]}"/>'
    b += rect(1600, 790, 940, 70, WOOD)
    # quiosco de revistas y mapas
    b += rect(2780, 380, 760, 480, "#2f5a4a") + rect(2780, 340, 760, 50, "#244638")
    b += f'<text x="3160" y="377" text-anchor="middle" font-family="sans-serif" font-size="34" fill="#f2ece0" letter-spacing="6">QUIOSCO</text>'
    for r in range(3):
        for c in range(6):
            col = ["#e8d06a", "#d8e0e8", "#e89a6a", "#9ac0e0", "#c0e09a", "#f0f0f0"][(r + c) % 6]
            b += rect(2810 + c * 118, 410 + r * 130, 100, 115, col)
            b += rect(2820 + c * 118, 430 + r * 130, 80, 6, "#00000040")
    return svg(W, H, b + watermark(), defs)


def scene_sabandia():
    b = sky()
    b += misti(700, 640, 900, 330)
    b += pichu(2300, 650, 1500, 380)
    b += rect(0, 480, W, 220, "url(#haze)")
    for i, c in enumerate([GREEN_L, "#93ad5e", GREEN, "#6f8f42", GREEN_D]):
        b += ridge(640 + i * 60, c, amp=30, seed=20 + i, step=160)
        b += f'<line x1="0" y1="{640+i*60+10}" x2="{W}" y2="{640+i*60+5}" stroke="#4d5f2f" stroke-opacity="0.35" stroke-width="6"/>'
    # molino de piedra
    mx = 1500
    b += rect(mx, 380, 900, 480, "#a89a88")
    rnd = random.Random(8)
    for r in range(12):
        for c in range(14):
            b += rect(mx + c * 64 + (r % 2) * 32 - 10, 390 + r * 39, 60, 35, rnd.choice(["#9a8b78", "#b3a592", "#8f826f", "#a1937f"]), 'rx="6"')
    b += f'<path d="M{mx-40},390 L{mx+450},270 L{mx+940},390 Z" fill="#a8553a"/>'
    b += arches(mx + 80, 620, 740, 240, 3, opacity=0.65)
    b += rect(mx + 380, 300, 140, 90, "#8f826f")
    # acequia
    b += rect(0, 950, W, 70, "#6aa0c0")
    b += rect(0, 940, W, 14, "#7d7060") + rect(0, 1016, W, 14, "#7d7060")
    for x in range(40, W, 140):
        b += f'<path d="M{x},980 q35,-14 70,0" stroke="#e8f4fa" stroke-width="5" fill="none" stroke-opacity="0.8"/>'
    b += rect(0, 1030, W, 50, GREEN_D)
    for x in (500, 3100, 3650):
        b += willow(x, 940, 120)
    return svg(W, H, b + watermark())


def scene_picanteria():
    defs, fl = floor(830, "#8a6a4a", "#6c5038", lines=False)
    b = rect(0, 0, W, 830, "#c98f5e")
    b += rect(0, 0, W, 120, "#6f4a2e")
    for x in range(0, W, 260):
        b += rect(x, 0, 40, 130, "#4f331f")
    for x in range(200, W, 900):
        b += rect(x, 260, 320, 200, "#f2e2c4", 'fill-opacity="0.35" rx="20"')
    b += fl
    # pizarra
    b += rect(560, 200, 520, 260, "#2b2b2b") + rect(560, 200, 520, 260, "none", f'stroke="{WOOD}" stroke-width="16"')
    b += f'<text x="820" y="270" text-anchor="middle" font-family="serif" font-size="48" fill="#f2ece0">Picantería</text>'
    for i, t in enumerate(["Rocoto relleno", "Chupe de camarones", "Adobo (domingo)"]):
        b += f'<text x="600" y="{330+i*44}" font-family="sans-serif" font-size="30" fill="#e0d8c8">· {t}</text>'
    # cocina a leña
    b += rect(1720, 360, 520, 470, "#8a5a3a") + f'<path d="M1720,360 L1980,250 L2240,360 Z" fill="#6f4a2e"/>'
    b += f'<path d="M1820,830 L1820,620 A160,120 0 0 1 2140,620 L2140,830 Z" fill="#2a1a10"/>'
    for i, c in enumerate(["#f0a030", "#e06020", "#f8d060"]):
        b += f'<path d="M{1900+i*40},800 q30,-{90+i*20} 20,-{150+i*10} q30,60 40,150 Z" fill="{c}" fill-opacity="0.9"/>'
    for i in range(3):
        b += f'<ellipse cx="{1820+i*160}" cy="350" rx="60" ry="46" fill="#a0583a"/>'
    # mesas largas
    for x0, x1 in ((240, 1560), (2420, 3700)):
        b += rect(x0, 720, x1 - x0, 34, WOOD) + rect(x0 + 30, 754, 24, 120, WOOD_D) + rect(x1 - 54, 754, 24, 120, WOOD_D)
        b += rect(x0 - 20, 820, x1 - x0 + 40, 20, WOOD_D)
        for k in range(int((x1 - x0) / 220)):
            px = x0 + 80 + k * 220
            b += f'<ellipse cx="{px}" cy="712" rx="56" ry="14" fill="#f2ece0"/><ellipse cx="{px}" cy="706" rx="38" ry="8" fill="#c86a3a"/>'
    for x in range(380, W, 700):
        b += f'<ellipse cx="{x}" cy="640" rx="40" ry="50" fill="#a0583a"/>' if x > 2300 else ""
    return svg(W, H, b + watermark(), defs)


def scene_misti():
    b = sky()
    b += misti(2500, 900, 2600, 860)
    b += rect(0, 500, W, 400, "url(#haze)")
    b += f'<path d="M0,820 Q900,700 1800,760 T3840,720 L3840,{H} L0,{H} Z" fill="#a79787"/>'
    b += f'<path d="M0,900 Q1100,820 2200,880 T3840,860 L3840,{H} L0,{H} Z" fill="#8f7f70"/>'
    rnd = random.Random(11)
    for i in range(60):
        x = rnd.uniform(0, W)
        y = rnd.uniform(890, 1060)
        r = rnd.uniform(14, 46)
        b += f'<ellipse cx="{x}" cy="{y}" rx="{r*1.4}" ry="{r}" fill="{rnd.choice(["#6f6258", "#7d6f64", "#5f544c"])}"/>'
    for i in range(40):
        x = rnd.uniform(0, W)
        b += f'<path d="M{x},{960+rnd.uniform(-40,60)} l10,-30 l10,30 l10,-24 l8,24" stroke="#b6a34a" stroke-width="5" fill="none"/>'
    # ciudad muy abajo a la izquierda
    for i in range(80):
        x = rnd.uniform(60, 1100)
        b += rect(x, 770 + rnd.uniform(-10, 10), rnd.uniform(6, 16), rnd.uniform(4, 10), "#efe8dc", 'fill-opacity="0.8"')
    return svg(W, H, b + watermark())


def scene_map():
    w, h = 1920, 1080
    b = rect(0, 0, w, h, "#e7dcc6")
    # volcanes al norte (vista oblicua)
    b += f'<linearGradient id="mapsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a9c3dc"/><stop offset="1" stop-color="#e7dcc6"/></linearGradient>'
    b += rect(0, 0, w, 330, "url(#mapsky)")
    b += chachani(40, 330, 720, 210)
    b += misti(1240, 340, 760, 300)
    b += pichu(1520, 330, 420, 150)
    b += f'<text x="1240" y="372" text-anchor="middle" font-family="serif" font-size="30" fill="#5d5258" letter-spacing="6">MISTI</text>'
    b += f'<text x="360" y="362" text-anchor="middle" font-family="serif" font-size="24" fill="#6d6268" letter-spacing="5">CHACHANI</text>'
    b += f'<text x="1740" y="358" text-anchor="middle" font-family="serif" font-size="22" fill="#6d6268" letter-spacing="5">PICHU PICHU</text>'
    # campiña
    rnd = random.Random(4)
    for i in range(70):
        x, y = rnd.uniform(0, w), rnd.uniform(380, h)
        if 600 < x < 1250 and 420 < y < 720:
            continue
        b += f'<rect x="{x}" y="{y}" width="{rnd.uniform(60,160)}" height="{rnd.uniform(30,90)}" fill="{rnd.choice([GREEN_L, "#b6c784", "#9fb26a"])}" fill-opacity="0.6" transform="rotate({rnd.uniform(-15,15)} {x} {y})" rx="8"/>'
    # ciudad
    b += f'<path d="M560,420 Q900,370 1280,430 Q1360,600 1240,760 Q900,820 600,740 Q480,600 560,420 Z" fill="#f2ebdd"/>'
    for i in range(16):
        y = 430 + i * 22
        b += f'<line x1="560" y1="{y}" x2="1300" y2="{y-30}" stroke="#d8ccb6" stroke-width="3"/>'
    for i in range(20):
        x = 580 + i * 36
        b += f'<line x1="{x}" y1="400" x2="{x+40}" y2="800" stroke="#d8ccb6" stroke-width="3"/>'
    # río Chili
    b += f'<path d="M420,330 C560,480 640,560 700,700 S820,940 760,1080" stroke="#7fb0cf" stroke-width="26" fill="none" stroke-linecap="round"/>'
    b += f'<text x="640" y="900" font-family="serif" font-style="italic" font-size="24" fill="#5f8fae" transform="rotate(70 640 900)">río Chili</text>'
    # caminos a las afueras
    b += f'<path d="M880,560 C760,640 640,700 560,770" stroke="#c9b48e" stroke-width="10" fill="none" stroke-dasharray="18 12"/>'
    b += f'<path d="M1000,600 C1150,680 1300,760 1420,820" stroke="#c9b48e" stroke-width="10" fill="none" stroke-dasharray="18 12"/>'
    b += f'<path d="M1060,500 C1150,420 1220,380 1240,350" stroke="#c9b48e" stroke-width="8" fill="none" stroke-dasharray="10 12"/>'
    # rosa de los vientos
    cx, cy = 1780, 960
    b += f'<circle cx="{cx}" cy="{cy}" r="60" fill="none" stroke="#8a7a66" stroke-width="3"/>'
    b += f'<path d="M{cx},{cy-70} L{cx+14},{cy} L{cx},{cy+70} L{cx-14},{cy} Z" fill="#8a7a66"/>'
    b += f'<text x="{cx}" y="{cy-80}" text-anchor="middle" font-family="serif" font-size="26" fill="#6d5e4a">N</text>'
    b += f'<text x="{w-40}" y="{h-20}" text-anchor="end" font-family="sans-serif" font-size="18" fill="#000" fill-opacity="0.25" letter-spacing="3">MAPA DE REFERENCIA · NO A ESCALA</text>'
    return svg(w, h, b)


SCENES = {
    "map": scene_map, "bg_plaza": scene_plaza, "bg_casa": scene_casa,
    "bg_santa_catalina": scene_santa_catalina, "bg_sachaca": scene_sachaca, "bg_tienda": scene_tienda,
    "bg_sabandia": scene_sabandia, "bg_picanteria": scene_picanteria, "bg_misti": scene_misti,
}

if __name__ == "__main__":
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        br = p.chromium.launch()
        for name, fn in SCENES.items():
            s = fn()
            w = 1920 if name == "map" else W
            open(os.path.join(OUT, name + ".svg"), "w").write(s)
            page = br.new_page(viewport={"width": w, "height": H})
            page.set_content(f'<html><body style="margin:0">{s}</body></html>')
            page.screenshot(path=os.path.join(OUT, name + ".png"), full_page=False)
            page.close()
            print("ok", name)
        br.close()
