"""
Recursos de REFERENCIA para los minijuegos de Misty (mismo estilo que gen_ui.py).
  images/bg_terminal.png     1920x1080  terminal terrestre (Encuentra a papá)
  images/ui/volcano_section  corte del volcán (Arma el volcán)
  images/ui/bed              cama con manta (Prepara la mochila)
  images/ui/card_back        reverso de carta (Parejas)
  images/ui/sign_miguel      cartel con el nombre (Agustín lo sostiene)
  images/icons/*             objetos inútiles, basura, naturaleza, estrellas
"""
import os, sys, math, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("gen_ui", os.path.join(HERE, "gen_ui.py"))
gu = importlib.util.module_from_spec(spec)
sys.argv_backup = sys.argv
spec.loader.exec_module(gu)
gu.FILES.clear()
OUT = sys.argv[1] if len(sys.argv) > 1 else "mg_out"
svg, add, INK = gu.svg, gu.add, gu.INK
S = f'stroke="{INK}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"'


def icon(name, body):
    add("icons/" + name, 128, 128, f'<g filter="url(#shs)">{body}</g>')


# ------------------------------------------------------------ objetos inútiles
icon("item_sandalias", f'<path d="M30,30 Q50,20 56,40 L58,104 Q46,114 34,104 Z" fill="#e8a040" {S}/>'
     f'<path d="M72,30 Q92,20 98,40 L100,104 Q88,114 76,104 Z" fill="#e8a040" {S}/>'
     f'<path d="M34,52 L56,46" {S}/><path d="M76,52 L98,46" {S}/>')
icon("item_consola", f'<rect x="12" y="38" width="104" height="56" rx="26" fill="#5a5a72" {S}/>'
     f'<rect x="42" y="50" width="44" height="30" rx="4" fill="#9ad0f0" stroke="{INK}" stroke-width="3"/>'
     f'<path d="M24,66 h12 M30,60 v12" {S}/><circle cx="100" cy="60" r="5" fill="#d24c3c"/><circle cx="92" cy="72" r="5" fill="#f2c94c"/>')
icon("item_paraguas", f'<path d="M14,64 Q64,0 114,64 Q100,56 89,64 Q77,56 64,64 Q51,56 39,64 Q27,56 14,64 Z" fill="#d85a8a" {S}/>'
     f'<path d="M64,64 L64,104 Q64,116 52,112" fill="none" {S}/>')
icon("item_pelota", f'<circle cx="64" cy="64" r="46" fill="#fbf5e6" {S}/>'
     f'<path d="M64,40 L84,54 L76,78 L52,78 L44,54 Z" fill="{INK}"/>'
     f'<path d="M64,18 L64,40 M84,54 L106,46 M76,78 L90,98 M52,78 L38,98 M44,54 L22,46" {S}/>')
icon("item_helado", f'<path d="M44,62 L64,118 L84,62 Z" fill="#d8a050" {S}/>'
     f'<circle cx="64" cy="48" r="26" fill="#f2a0c0" {S}/><circle cx="50" cy="60" r="16" fill="#fbe0a0" {S}/>'
     f'<circle cx="78" cy="60" r="16" fill="#a0d8b0" {S}/>')

# ------------------------------------------------------------ basura y naturaleza
icon("trash_botella", f'<g transform="rotate(-35 64 64)"><rect x="52" y="14" width="24" height="14" rx="3" fill="#3f6aa8" {S}/>'
     f'<path d="M48,28 L80,28 L84,44 L84,110 L44,110 L44,44 Z" fill="#c8e6f2" fill-opacity="0.9" {S}/>'
     f'<rect x="44" y="60" width="40" height="22" fill="#d24c3c"/></g>')
icon("trash_envoltura", f'<path d="M20,50 L36,40 L50,52 L66,38 L82,50 L98,40 L110,56 L100,80 L108,94 L88,92 L74,104 L58,92 L40,102 L30,86 L16,80 Z" fill="#f2c94c" {S}/>'
     f'<path d="M40,66 L86,62" stroke="#d24c3c" stroke-width="8"/>')
icon("trash_lata", f'<g transform="rotate(70 64 64)"><rect x="40" y="22" width="48" height="84" rx="8" fill="#b8c0c8" {S}/>'
     f'<rect x="40" y="46" width="48" height="36" fill="#5aa04a"/><ellipse cx="64" cy="24" rx="24" ry="6" fill="#d8dde2" {S}/></g>')
icon("nature_planta", f'<path d="M64,112 L64,58" {S}/>'
     f'<path d="M64,80 Q36,76 30,50 Q56,52 64,74" fill="#7c9a52" {S}/>'
     f'<path d="M64,70 Q92,64 98,38 Q72,40 64,62" fill="#93b060" {S}/>'
     f'<circle cx="64" cy="44" r="12" fill="#f2c94c" {S}/><path d="M40,112 L88,112" {S}/>')
icon("nature_piedra", f'<path d="M18,96 Q14,60 44,44 Q72,30 98,50 Q118,70 108,96 Z" fill="#9a8f92" {S}/>'
     f'<path d="M44,64 Q60,56 74,66" fill="none" stroke="#c8bec2" stroke-width="5"/><path d="M80,78 l10,4" stroke="#c8bec2" stroke-width="5"/>')
icon("star_full", f'<path d="M64,10 L80,46 L118,48 L88,72 L98,110 L64,88 L30,110 L40,72 L10,48 L48,46 Z" fill="#f2c94c" {S}/>')
icon("star_empty", f'<path d="M64,10 L80,46 L118,48 L88,72 L98,110 L64,88 L30,110 L40,72 L10,48 L48,46 Z" fill="#e8dcc4" {S} stroke-opacity="0.45"/>')
icon("check", f'<circle cx="64" cy="64" r="48" fill="#a8d890" {S}/><path d="M40,66 L58,84 L90,46" fill="none" {S}/>')
icon("cross", f'<circle cx="64" cy="64" r="48" fill="#f0a890" {S}/><path d="M46,46 L82,82 M82,46 L46,82" {S}/>')

# ------------------------------------------------------------ cartel, carta, cama
add("ui/sign_miguel", 220, 140,
    '<rect x="14" y="12" width="192" height="100" rx="6" fill="#fbf5e6" filter="url(#shs)"/>'
    '<rect x="14" y="12" width="192" height="100" rx="6" fill="none" stroke="#4a3526" stroke-width="5"/>'
    '<text x="110" y="78" text-anchor="middle" font-family="sans-serif" font-weight="bold" font-size="40" fill="#c8503c">MIGUEL</text>')

add("ui/card_back", 230, 290,
    '<rect x="12" y="10" width="206" height="266" rx="16" fill="#6e3b2a" filter="url(#sh)"/>'
    '<rect x="26" y="24" width="178" height="238" rx="10" fill="none" stroke="#e8c070" stroke-width="4"/>'
    + gu.FILES.get("x", ("", "", ""))[2]
    + '<path d="M70,190 L105,120 L115,128 L125,120 L160,190 Z" fill="#e8c070"/>'
    '<path d="M105,120 L115,104 L125,120 L115,128 Z" fill="#fbf5e6"/>'
    '<circle cx="115" cy="88" r="5" fill="#e8c070"/>')

add("ui/bed", 1000, 520,
    '<rect x="40" y="380" width="30" height="120" fill="#6a4a2e"/><rect x="930" y="380" width="30" height="120" fill="#6a4a2e"/>'
    '<rect x="20" y="60" width="60" height="400" rx="16" fill="#8a5a36" filter="url(#sh)"/>'
    '<path d="M60,200 L960,200 Q980,200 980,220 L980,400 L60,400 Z" fill="#9a6a44" filter="url(#sh)"/>'
    '<path d="M80,170 L960,170 Q985,170 985,200 L985,330 L80,330 Z" fill="#f3e9d2"/>'
    '<path d="M300,175 L960,175 Q985,175 985,205 L985,380 Q640,400 300,380 Z" fill="#3f6aa8"/>'
    + "".join(f'<path d="M{330+i*80},180 L{330+i*80},385" stroke="#5a84c0" stroke-width="10"/>' for i in range(8))
    + '<rect x="100" y="110" width="200" height="90" rx="40" fill="#fbf5e6" stroke="#d8c8a6" stroke-width="4"/>')

# ------------------------------------------------------------ corte del volcán
def volcano_section():
    w, h = 1300, 900
    b = (f'<rect x="0" y="0" width="{w}" height="{h}" rx="30" fill="#fbf5e6"/>'
         f'<rect x="0" y="0" width="{w}" height="{h}" rx="30" fill="url(#grain)"/>'
         # cielo
         f'<rect x="20" y="20" width="{w-40}" height="380" rx="20" fill="#c9dcea"/>'
         # subsuelo
         f'<rect x="20" y="540" width="{w-40}" height="{h-560}" rx="20" fill="#b8987a"/>'
         + "".join(f'<path d="M20,{600+i*60} Q650,{580+i*60} {w-20},{605+i*60}" stroke="#a08060" stroke-width="4" fill="none"/>' for i in range(5))
         # cono con capas
         + f'<path d="M150,560 L560,170 L740,170 L1150,560 Z" fill="#8d8189" stroke="{INK}" stroke-width="6"/>'
         + "".join(f'<path d="M{150+i*45},{560-i*45} L{1150-i*45},{560-i*45}" stroke="#7a6e76" stroke-width="5"/>' for i in range(1, 8))
         # cráter
         + f'<path d="M560,170 Q650,215 740,170" fill="#5a4e56" stroke="{INK}" stroke-width="6"/>'
         # chimenea
         + f'<path d="M620,195 L680,195 L700,700 L600,700 Z" fill="#e0602a" stroke="{INK}" stroke-width="6"/>'
         # cámara magmática
         + f'<ellipse cx="650" cy="760" rx="260" ry="90" fill="#e8743a" stroke="{INK}" stroke-width="6"/>'
         + f'<ellipse cx="650" cy="760" rx="200" ry="55" fill="#f2a050"/>'
         # fumarola
         + f'<path d="M700,170 q-25,-40 10,-80 t30,-80" stroke="#ffffff" stroke-width="22" fill="none" stroke-linecap="round" opacity="0.95"/>'
         + f'<path d="M700,170 q-25,-40 10,-80 t30,-80" stroke="{INK}" stroke-width="4" fill="none" stroke-linecap="round" stroke-dasharray="6 10"/>')
    add("ui/volcano_section", w, h, f'<g filter="url(#sh)">{b}</g>')


volcano_section()

# ------------------------------------------------------------ terminal terrestre
def terminal():
    w, h = 1920, 1080
    b = f'<rect width="{w}" height="{h}" fill="#e9dcc6"/>'
    b += f'<rect width="{w}" height="120" fill="#c8b48e"/>'
    for x in range(0, w, 240):
        b += f'<rect x="{x}" y="0" width="22" height="760" fill="#b8a07a"/>'
    # ventanales con buses
    for i, x in enumerate(range(80, w, 480)):
        b += f'<rect x="{x}" y="180" width="380" height="300" fill="#c9dcea" stroke="#8a7a66" stroke-width="10"/>'
        col = ["#d24c3c", "#3f6aa8", "#5aa04a", "#e0a030"][i % 4]
        b += f'<rect x="{x+20}" y="330" width="340" height="130" rx="20" fill="{col}"/>'
        b += "".join(f'<rect x="{x+40+k*70}" y="350" width="50" height="45" rx="6" fill="#e8f2f6"/>' for k in range(4))
        b += f'<circle cx="{x+90}" cy="465" r="20" fill="#333"/><circle cx="{x+300}" cy="465" r="20" fill="#333"/>'
    # letrero
    b += f'<rect x="660" y="30" width="600" height="70" rx="10" fill="#2f5a4a"/>'
    b += f'<text x="960" y="78" text-anchor="middle" font-family="sans-serif" font-size="40" font-weight="bold" fill="#f2ece0" letter-spacing="6">TERMINAL TERRESTRE</text>'
    # suelo
    b += f'<rect x="0" y="760" width="{w}" height="{h-760}" fill="#cbb894"/>'
    for i in range(1, 7):
        y = 760 + (h - 760) * (i / 7) ** 1.5
        b += f'<line x1="0" y1="{y}" x2="{w}" y2="{y}" stroke="#000" stroke-opacity="0.06" stroke-width="3"/>'
    # bancas y maletas
    for x in (150, 1500):
        b += f'<rect x="{x}" y="820" width="300" height="24" fill="#6a4a2e"/><rect x="{x+20}" y="844" width="16" height="60" fill="#4a3526"/><rect x="{x+264}" y="844" width="16" height="60" fill="#4a3526"/>'
    for x, c in ((560, "#8a4a6a"), (1380, "#3b6a6a"), (980, "#a05a3a")):
        b += f'<rect x="{x}" y="880" width="90" height="120" rx="10" fill="{c}"/><rect x="{x+30}" y="860" width="30" height="24" rx="6" fill="none" stroke="{c}" stroke-width="8"/>'
    # reloj
    b += f'<circle cx="960" cy="230" r="60" fill="#fbf5e6" stroke="#4a3526" stroke-width="8"/><path d="M960,230 L960,190 M960,230 L990,240" stroke="#4a3526" stroke-width="6"/>'
    b += gu.watermark(w, h) if hasattr(gu, "watermark") else ""
    add("bg_terminal", w, h, b)


terminal()

if __name__ == "__main__":
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        br = p.chromium.launch()
        for name, (w, h, s) in gu.FILES.items():
            path = os.path.join(OUT, name + ".png")
            os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
            page = br.new_page(viewport={"width": w, "height": h})
            page.set_content(f'<html><body style="margin:0;background:transparent">{s}</body></html>')
            page.screenshot(path=path, omit_background=True)
            page.close()
        br.close()
    print(len(gu.FILES), "archivos")
