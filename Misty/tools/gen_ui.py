"""
Recursos de interfaz de REFERENCIA para Misty (fondo transparente):
  images/ui/*.png      papel, letrero, calendario, mochila, libro, cintas, caja de diálogo
  images/icons/*.png   objetos, periodos, categorías, utilidades (128x128)
Estilo: ilustración plana cálida, contorno marrón. SVG -> PNG con Chromium.
"""
import os, sys, math

OUT = sys.argv[1] if len(sys.argv) > 1 else "ui_out"
INK = "#4a3526"
PAPER, PAPER_D, PAPER_L = "#f3e9d2", "#e2d2b0", "#fbf5e6"


def svg(w, h, body, defs=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
            f'<defs>{defs}<filter id="sh" x="-20%" y="-20%" width="140%" height="140%">'
            f'<feDropShadow dx="0" dy="6" stdDeviation="7" flood-color="#3a2a1a" flood-opacity="0.35"/></filter>'
            f'<filter id="shs" x="-20%" y="-20%" width="140%" height="140%">'
            f'<feDropShadow dx="0" dy="3" stdDeviation="3" flood-color="#3a2a1a" flood-opacity="0.35"/></filter>'
            f'<pattern id="grain" width="6" height="6" patternUnits="userSpaceOnUse">'
            f'<circle cx="1" cy="1" r="0.6" fill="#8a6a40" fill-opacity="0.10"/>'
            f'<circle cx="4" cy="3" r="0.5" fill="#8a6a40" fill-opacity="0.08"/></pattern>'
            f'</defs>{body}</svg>')


def wobbly_rect(x, y, w, h, amp=3, step=40, seed=1):
    import random
    r = random.Random(seed)
    pts = []
    for i in range(int(w / step) + 1):
        pts.append((x + min(i * step, w), y + r.uniform(-amp, amp)))
    for i in range(int(h / step) + 1):
        pts.append((x + w + r.uniform(-amp, amp), y + min(i * step, h)))
    for i in range(int(w / step) + 1):
        pts.append((x + w - min(i * step, w), y + h + r.uniform(-amp, amp)))
    for i in range(int(h / step) + 1):
        pts.append((x + r.uniform(-amp, amp), y + h - min(i * step, h)))
    return "M" + " L".join(f"{a:.1f},{b:.1f}" for a, b in pts) + " Z"


FILES = {}


def add(name, w, h, body, defs=""):
    FILES[name] = (w, h, svg(w, h, body, defs))


# ============================================================ papel y marcos

def paper(name, w, h, fill=PAPER, seed=1, edge=PAPER_D):
    p = wobbly_rect(16, 14, w - 32, h - 34, amp=2.5, step=30, seed=seed)
    add(name, w, h, f'<path d="{p}" fill="{fill}" filter="url(#sh)"/>'
        f'<path d="{p}" fill="url(#grain)"/>'
        f'<path d="{p}" fill="none" stroke="{edge}" stroke-width="3"/>')


paper("ui/paper_card", 640, 420, seed=3)
paper("ui/paper_tag", 420, 110, fill=PAPER_L, seed=5)
paper("ui/paper_tag_hover", 420, 110, fill="#fff3c8", seed=5, edge="#d9b660")
paper("ui/paper_tag_locked", 420, 110, fill="#e4dccb", seed=5, edge="#c8bba0")
paper("ui/paper_note", 520, 200, fill="#fff8dc", seed=9)

# letrero de madera para el nombre del lugar
add("ui/sign_wood", 760, 170,
    '<rect x="370" y="0" width="20" height="40" fill="#6a4a2e"/>'
    '<path d="M30,40 L730,40 L745,90 L730,140 L30,140 L15,90 Z" fill="#9a6a44" filter="url(#sh)"/>'
    '<path d="M30,40 L730,40 L745,90 L730,140 L30,140 L15,90 Z" fill="none" stroke="#5e4028" stroke-width="5"/>'
    + "".join(f'<path d="M40,{60+i*20} Q380,{56+i*20} 720,{62+i*20}" stroke="#7d5536" stroke-width="2" fill="none" opacity="0.5"/>' for i in range(4))
    + '<circle cx="50" cy="90" r="7" fill="#5e4028"/><circle cx="710" cy="90" r="7" fill="#5e4028"/>')

# hoja de calendario (taco)
add("ui/calendar_page", 240, 270,
    '<rect x="20" y="30" width="200" height="220" rx="10" fill="#fbf5e6" filter="url(#sh)"/>'
    '<rect x="20" y="30" width="200" height="62" rx="10" fill="#c8503c"/>'
    '<rect x="20" y="70" width="200" height="22" fill="#c8503c"/>'
    '<rect x="20" y="30" width="200" height="220" rx="10" fill="none" stroke="#8a3a2a" stroke-width="3"/>'
    + "".join(f'<rect x="{52+i*44}" y="16" width="14" height="34" rx="7" fill="#7a6a5a"/>' for i in range(4))
    + '<line x1="40" y1="230" x2="200" y2="230" stroke="#e2d2b0" stroke-width="3"/>')

# caja de diálogo de pergamino y cinta para el nombre
add("ui/textbox_paper", 1700, 300,
    f'<path d="{wobbly_rect(30, 30, 1640, 240, amp=3, step=50, seed=11)}" fill="{PAPER}" fill-opacity="0.97" filter="url(#sh)"/>'
    f'<path d="{wobbly_rect(30, 30, 1640, 240, amp=3, step=50, seed=11)}" fill="url(#grain)"/>'
    f'<path d="{wobbly_rect(44, 44, 1612, 212, amp=2, step=50, seed=12)}" fill="none" stroke="{PAPER_D}" stroke-width="3"/>')
add("ui/namebox_ribbon", 420, 96,
    '<path d="M10,14 L410,14 L390,48 L410,82 L10,82 L30,48 Z" fill="#c8503c" filter="url(#shs)"/>'
    '<path d="M10,14 L410,14 L390,48 L410,82 L10,82 L30,48 Z" fill="none" stroke="#8a3a2a" stroke-width="3"/>')

# aviso
add("ui/toast_tag", 560, 120,
    f'<path d="M50,16 L540,16 L540,104 L50,104 L14,60 Z" fill="{PAPER_L}" filter="url(#sh)"/>'
    f'<path d="M50,16 L540,16 L540,104 L50,104 L14,60 Z" fill="none" stroke="{PAPER_D}" stroke-width="3"/>'
    '<circle cx="46" cy="60" r="8" fill="#c8b48a"/>')

# polaroid para recuerdos
add("ui/polaroid", 300, 340,
    '<rect x="20" y="16" width="260" height="300" fill="#fdfbf5" filter="url(#sh)"/>'
    '<rect x="38" y="34" width="224" height="200" fill="#c9d6de"/>'
    '<path d="M38,234 L110,150 L160,200 L200,160 L262,234 Z" fill="#8d8189"/>'
    '<path d="M132,170 L150,150 L168,170 Z" fill="#f5f4f2"/>'
    '<circle cx="225" cy="70" r="18" fill="#f2d27a"/>'
    '<rect x="120" y="4" width="60" height="26" fill="#e8d9a8" fill-opacity="0.85" transform="rotate(-4 150 17)"/>')

# ============================================================ mochila abierta
add("ui/backpack_open", 980, 900,
    # correas
    '<path d="M300,160 C240,60 740,60 680,160" stroke="#6a4a2e" stroke-width="40" fill="none"/>'
    # cuerpo
    '<path d="M150,230 Q150,170 230,170 L750,170 Q830,170 830,230 L860,800 Q860,860 790,860 L190,860 Q120,860 120,800 Z" fill="#b0623a" filter="url(#sh)"/>'
    '<path d="M150,230 Q150,170 230,170 L750,170 Q830,170 830,230 L860,800 Q860,860 790,860 L190,860 Q120,860 120,800 Z" fill="none" stroke="#6a3a22" stroke-width="6"/>'
    # interior visible (forro)
    '<path d="M190,250 L790,250 L810,790 L170,790 Z" fill="#e9d6b4"/>'
    '<path d="M190,250 L790,250 L810,790 L170,790 Z" fill="url(#grain)"/>'
    '<path d="M190,250 L790,250 L810,790 L170,790 Z" fill="none" stroke="#a0784e" stroke-width="4" stroke-dasharray="14 10"/>'
    # solapa abierta
    '<path d="M170,190 Q490,40 810,190 L790,250 L190,250 Z" fill="#c4744a"/>'
    '<path d="M170,190 Q490,40 810,190" fill="none" stroke="#6a3a22" stroke-width="6"/>'
    '<rect x="455" y="150" width="70" height="44" rx="8" fill="#d8b04a" stroke="#6a3a22" stroke-width="4"/>'
    # bolsillos laterales
    '<rect x="80" y="520" width="80" height="230" rx="30" fill="#9a5432" stroke="#6a3a22" stroke-width="5"/>'
    '<rect x="820" y="520" width="80" height="230" rx="30" fill="#9a5432" stroke="#6a3a22" stroke-width="5"/>')

# ============================================================ libro abierto
add("ui/book_open", 1560, 940,
    # tapas
    '<rect x="20" y="40" width="1520" height="860" rx="26" fill="#6e3b2a" filter="url(#sh)"/>'
    '<rect x="20" y="40" width="1520" height="860" rx="26" fill="none" stroke="#4a2418" stroke-width="6"/>'
    # páginas (dos hojas con curvatura)
    f'<path d="M70,80 Q420,60 772,96 L772,872 Q420,840 70,864 Z" fill="{PAPER_L}"/>'
    f'<path d="M788,96 Q1140,60 1490,80 L1490,864 Q1140,840 788,872 Z" fill="{PAPER_L}"/>'
    '<path d="M70,80 Q420,60 772,96 L772,872 Q420,840 70,864 Z" fill="url(#grain)"/>'
    '<path d="M788,96 Q1140,60 1490,80 L1490,864 Q1140,840 788,872 Z" fill="url(#grain)"/>'
    # sombra del lomo
    '<linearGradient id="spine" x1="0" x2="1"><stop offset="0" stop-color="#000" stop-opacity="0"/>'
    '<stop offset="0.5" stop-color="#000" stop-opacity="0.22"/><stop offset="1" stop-color="#000" stop-opacity="0"/></linearGradient>'
    '<rect x="700" y="90" width="160" height="790" fill="url(#spine)"/>'
    # canto de hojas
    + "".join(f'<path d="M{70-i*4},{864+i*3} Q420,{840+i*3} 772,{872+i*3}" stroke="#d8c8a6" stroke-width="2" fill="none"/>' for i in range(1, 5))
    + "".join(f'<path d="M788,{872+i*3} Q1140,{840+i*3} {1490+i*4},{864+i*3}" stroke="#d8c8a6" stroke-width="2" fill="none"/>' for i in range(1, 5))
    # líneas de escritura suaves
    + "".join(f'<line x1="130" y1="{230+i*56}" x2="720" y2="{230+i*56}" stroke="#c9b48e" stroke-opacity="0.35" stroke-width="2"/>' for i in range(11))
    + "".join(f'<line x1="840" y1="{230+i*56}" x2="1430" y2="{230+i*56}" stroke="#c9b48e" stroke-opacity="0.35" stroke-width="2"/>' for i in range(11)))

for i, col in enumerate(["#c8503c", "#3f6aa8", "#5a8a3a", "#d8a030", "#8a4a8a"]):
    add(f"ui/ribbon_{i}", 90, 200,
        f'<path d="M10,0 L80,0 L80,180 L45,150 L10,180 Z" fill="{col}" filter="url(#shs)"/>'
        f'<path d="M10,0 L80,0 L80,180 L45,150 L10,180 Z" fill="none" stroke="#00000040" stroke-width="3"/>')

# ============================================================ iconos 128x128

def icon(name, body):
    add("icons/" + name, 128, 128, f'<g filter="url(#shs)">{body}</g>')


S = f'stroke="{INK}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"'

icon("item_agua", f'<rect x="46" y="20" width="36" height="16" rx="4" fill="#3f6aa8" {S}/>'
     f'<path d="M40,36 L88,36 L92,52 L92,108 Q92,116 84,116 L44,116 Q36,116 36,108 L36,52 Z" fill="#9fd0ea" {S}/>'
     f'<path d="M38,70 L90,70 L90,108 Q90,114 84,114 L44,114 Q38,114 38,108 Z" fill="#5aa0d0"/>')
icon("item_comida", f'<ellipse cx="64" cy="84" rx="48" ry="26" fill="#d8a050" {S}/>'
     f'<path d="M30,76 Q64,40 98,76" fill="#e8b868" {S}/>'
     f'<circle cx="92" cy="44" r="16" fill="#d24c3c" {S}/><path d="M92,28 q4,-10 12,-12" {S} fill="none"/>')
icon("item_abrigo", f'<path d="M40,24 L88,24 L112,48 L104,64 L92,56 L92,112 L36,112 L36,56 L24,64 L16,48 Z" fill="#3b6a8a" {S}/>'
     f'<line x1="64" y1="30" x2="64" y2="110" {S}/><circle cx="56" cy="60" r="3" fill="{INK}"/><circle cx="56" cy="80" r="3" fill="{INK}"/>')
icon("item_gorro", f'<path d="M24,86 Q24,30 64,30 Q104,30 104,86 Z" fill="#c8503c" {S}/>'
     f'<rect x="18" y="80" width="92" height="24" rx="10" fill="#e8d6b0" {S}/><circle cx="64" cy="24" r="12" fill="#f2ece0" {S}/>')
icon("item_camara", f'<rect x="16" y="40" width="96" height="66" rx="10" fill="#5a5a62" {S}/>'
     f'<rect x="40" y="28" width="30" height="14" rx="3" fill="#5a5a62" {S}/>'
     f'<circle cx="64" cy="73" r="22" fill="#9ab8d0" {S}/><circle cx="64" cy="73" r="10" fill="#2a3a4a"/>'
     f'<circle cx="96" cy="52" r="5" fill="#f2d27a"/>')
icon("item_mapa", f'<path d="M14,30 L46,20 L82,32 L114,22 L114,100 L82,110 L46,98 L14,108 Z" fill="#f3e9d2" {S}/>'
     f'<line x1="46" y1="20" x2="46" y2="98" {S}/><line x1="82" y1="32" x2="82" y2="110" {S}/>'
     f'<path d="M24,80 Q50,50 70,70 T104,44" stroke="#c8503c" stroke-width="4" fill="none" stroke-dasharray="6 6"/>')
icon("item_brujula", f'<circle cx="64" cy="66" r="46" fill="#d8b04a" {S}/><circle cx="64" cy="66" r="36" fill="#fbf5e6" {S}/>'
     f'<path d="M64,36 L74,66 L64,96 L54,66 Z" fill="#c8503c" {S}/><path d="M64,66 L74,66 L64,96 L54,66 Z" fill="#5a5a62"/>'
     f'<rect x="56" y="12" width="16" height="12" rx="4" fill="#d8b04a" {S}/>')

icon("period_morning", f'<circle cx="64" cy="64" r="26" fill="#f2c94c" {S}/>'
     + "".join(f'<line x1="{64+math.cos(a)*36:.1f}" y1="{64+math.sin(a)*36:.1f}" x2="{64+math.cos(a)*52:.1f}" y2="{64+math.sin(a)*52:.1f}" {S}/>'
               for a in [i * math.pi / 4 for i in range(8)]))
icon("period_afternoon", f'<path d="M22,84 A42,42 0 0 1 106,84 Z" fill="#f08a3c" {S}/>'
     f'<line x1="10" y1="88" x2="118" y2="88" {S}/><line x1="30" y1="104" x2="98" y2="104" {S} stroke-opacity="0.6"/>'
     + "".join(f'<line x1="{64+math.cos(a)*50:.1f}" y1="{84+math.sin(a)*50:.1f}" x2="{64+math.cos(a)*62:.1f}" y2="{84+math.sin(a)*62:.1f}" {S}/>'
               for a in [math.pi + i * math.pi / 5 for i in range(1, 5)]))
icon("period_evening", f'<path d="M84,20 A46,46 0 1 0 108,92 A36,36 0 1 1 84,20 Z" fill="#e8e0b0" {S}/>'
     f'<circle cx="34" cy="30" r="4" fill="#f2e8b0"/><circle cx="104" cy="40" r="3" fill="#f2e8b0"/><circle cx="20" cy="70" r="3" fill="#f2e8b0"/>')

icon("cat_character", f'<path d="M16,24 L112,24 Q118,24 118,30 L118,80 Q118,86 112,86 L56,86 L32,108 L36,86 L16,86 Q10,86 10,80 L10,30 Q10,24 16,24 Z" fill="#fbf5e6" {S}/>'
     f'<circle cx="42" cy="56" r="6" fill="{INK}"/><circle cx="64" cy="56" r="6" fill="{INK}"/><circle cx="86" cy="56" r="6" fill="{INK}"/>')
icon("cat_educational", f'<path d="M14,30 Q40,20 64,32 Q88,20 114,30 L114,104 Q88,94 64,106 Q40,94 14,104 Z" fill="#fbf5e6" {S}/>'
     f'<line x1="64" y1="32" x2="64" y2="106" {S}/>'
     f'<path d="M78,82 L92,52 L106,82 Z" fill="#8d8189" stroke="{INK}" stroke-width="3"/><path d="M88,60 L92,52 L96,60 Z" fill="#fff"/>')
icon("cat_exploration", f'<path d="M8,64 Q64,8 120,64 Q64,120 8,64 Z" fill="#fbf5e6" {S}/>'
     f'<circle cx="64" cy="64" r="22" fill="#6aa0c0" {S}/><circle cx="64" cy="64" r="9" fill="{INK}"/><circle cx="58" cy="58" r="4" fill="#fff"/>')
icon("cat_optional", f'<path d="M30,44 L98,44 L108,112 L20,112 Z" fill="#d8a050" {S}/>'
     f'<path d="M46,44 Q46,16 64,16 Q82,16 82,44" fill="none" {S}/>')
icon("lock", f'<rect x="28" y="56" width="72" height="56" rx="10" fill="#d8b04a" {S}/>'
     f'<path d="M42,56 L42,40 Q42,18 64,18 Q86,18 86,40 L86,56" fill="none" {S}/><circle cx="64" cy="82" r="8" fill="{INK}"/>')
icon("clock", f'<circle cx="64" cy="64" r="48" fill="#fbf5e6" {S}/><line x1="64" y1="64" x2="64" y2="34" {S}/>'
     f'<line x1="64" y1="64" x2="86" y2="74" {S}/><circle cx="64" cy="64" r="5" fill="{INK}"/>')
icon("free", f'<circle cx="64" cy="64" r="48" fill="#cfe6c0" {S}/><path d="M40,66 L58,84 L90,46" fill="none" {S}/>')
icon("hourglass", f'<rect x="26" y="12" width="76" height="14" rx="5" fill="#9a6a44" {S}/><rect x="26" y="102" width="76" height="14" rx="5" fill="#9a6a44" {S}/>'
     f'<path d="M36,26 L92,26 Q92,58 64,64 Q92,70 92,102 L36,102 Q36,70 64,64 Q36,58 36,26 Z" fill="#e8f2f6" {S}/>'
     f'<path d="M46,96 Q64,74 82,96 Z" fill="#e0b860"/><path d="M50,40 L78,40 Q72,56 64,60 Q56,56 50,40 Z" fill="#e0b860"/>')
icon("backpack", f'<path d="M44,30 Q44,12 64,12 Q84,12 84,30" fill="none" {S}/>'
     f'<path d="M24,46 Q24,26 44,26 L84,26 Q104,26 104,46 L108,108 Q108,118 98,118 L30,118 Q20,118 20,108 Z" fill="#b0623a" {S}/>'
     f'<path d="M24,48 Q64,72 104,48" fill="#c4744a" {S}/><rect x="42" y="78" width="44" height="30" rx="6" fill="#9a5432" {S}/>'
     f'<rect x="56" y="58" width="16" height="12" rx="3" fill="#d8b04a" stroke="{INK}" stroke-width="3"/>')
icon("book", f'<rect x="22" y="14" width="84" height="102" rx="8" fill="#6e3b2a" {S}/>'
     f'<rect x="32" y="22" width="66" height="86" rx="4" fill="#8a4a32"/>'
     f'<rect x="40" y="40" width="50" height="22" rx="3" fill="#e8d6b0"/>'
     f'<path d="M82,14 L96,14 L96,46 L89,40 L82,46 Z" fill="#c8503c"/>')
icon("memory", f'<rect x="20" y="16" width="88" height="100" fill="#fdfbf5" {S}/><rect x="30" y="26" width="68" height="60" fill="#c9d6de"/>'
     f'<path d="M30,86 L54,58 L70,74 L82,62 L98,86 Z" fill="#8d8189"/>')
icon("knowledge", f'<path d="M64,14 Q100,14 100,50 Q100,70 84,82 L84,96 L44,96 L44,82 Q28,70 28,50 Q28,14 64,14 Z" fill="#f2d27a" {S}/>'
     f'<rect x="46" y="96" width="36" height="18" rx="4" fill="#b0a090" {S}/><path d="M54,70 L64,46 L74,70" fill="none" stroke="{INK}" stroke-width="4"/>')
icon("heart", f'<path d="M64,108 C20,78 10,52 26,34 C40,20 58,26 64,40 C70,26 88,20 102,34 C118,52 108,78 64,108 Z" fill="#d85a6a" {S}/>')
icon("close", f'<circle cx="64" cy="64" r="44" fill="#fbf5e6" {S}/><line x1="46" y1="46" x2="82" y2="82" {S}/><line x1="82" y1="46" x2="46" y2="82" {S}/>')
icon("arrow_left", f'<circle cx="64" cy="64" r="44" fill="#fbf5e6" {S}/><path d="M74,40 L50,64 L74,88" fill="none" {S}/>')
icon("arrow_right", f'<circle cx="64" cy="64" r="44" fill="#fbf5e6" {S}/><path d="M54,40 L78,64 L54,88" fill="none" {S}/>')
icon("map", f'<circle cx="64" cy="64" r="50" fill="#fbf5e6" {S}/>'
     f'<path d="M34,44 L54,36 L74,44 L94,36 L94,86 L74,94 L54,86 L34,94 Z" fill="#e8d6b0" stroke="{INK}" stroke-width="4"/>'
     f'<path d="M64,50 C76,50 76,66 64,78 C52,66 52,50 64,50 Z" fill="#c8503c" stroke="{INK}" stroke-width="3"/>')
icon("pin", f'<path d="M64,120 C38,84 26,66 26,48 Q26,12 64,12 Q102,12 102,48 C102,66 90,84 64,120 Z" fill="#e8a77c" {S}/>'
     f'<circle cx="64" cy="48" r="16" fill="#fbf5e6" {S}/>')
icon("pin_locked", f'<path d="M64,120 C38,84 26,66 26,48 Q26,12 64,12 Q102,12 102,48 C102,66 90,84 64,120 Z" fill="#b8b0a4" {S}/>'
     f'<circle cx="64" cy="48" r="16" fill="#e4dccb" {S}/>')
icon("pin_quiet", f'<path d="M64,120 C38,84 26,66 26,48 Q26,12 64,12 Q102,12 102,48 C102,66 90,84 64,120 Z" fill="#7fa6c4" {S}/>'
     f'<circle cx="64" cy="48" r="16" fill="#fbf5e6" {S}/>')
icon("bang", f'<circle cx="64" cy="64" r="44" fill="#e8a77c" {S}/><rect x="58" y="34" width="12" height="38" rx="6" fill="{INK}"/><circle cx="64" cy="88" r="7" fill="{INK}"/>')


if __name__ == "__main__":
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        br = p.chromium.launch()
        for name, (w, h, s) in FILES.items():
            path = os.path.join(OUT, name + ".png")
            os.makedirs(os.path.dirname(path), exist_ok=True)
            page = br.new_page(viewport={"width": w, "height": h})
            page.set_content(f'<html><body style="margin:0;background:transparent">{s}</body></html>')
            page.screenshot(path=path, omit_background=True)
            page.close()
        br.close()
    print(len(FILES), "archivos")
