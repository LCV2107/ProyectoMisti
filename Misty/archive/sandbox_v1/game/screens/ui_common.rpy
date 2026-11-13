## =============================================================================
## screens/ui_common.rpy — Estilos y elementos compartidos de las pantallas de juego
## =============================================================================
##
## Interfaz PROVISIONAL: texto y paneles simples. Las pantallas no modifican el
## estado del juego: solo devuelven intenciones con Return(...) o abren paneles
## de consulta (diario, mochila). Sustituirlas por fondos ilustrados y hotspots
## no requiere tocar core/ ni data/.

init offset = 2

style mt_text is gui_text:
    size 26
    color "#c8c8cc"

style mt_small is mt_text:
    size 21
    color "#7d7d85"

style mt_tiny is mt_text:
    size 18
    color "#5f5f66"
    kerning 1

style mt_h1 is mt_text:
    font mm.font_title
    size 52
    color "#f2f2f2"
    kerning 4

style mt_h2 is mt_text:
    font mm.font_label
    size 24
    color "#8e8e96"
    kerning 3

style mt_button is button:
    padding (0, 4, 0, 4)
    background None

style mt_button_text is gui_text:
    size 30
    idle_color "#8e8e96"
    hover_color "#ffffff"
    selected_color "#ffffff"
    insensitive_color "#4a4a50"

style mt_small_button is mt_button
style mt_small_button_text is mt_button_text:
    size 24

style mt_panel is frame:
    background Solid("#16161acc")
    padding (40, 32, 40, 32)

style mt_modal_frame is frame:
    background Solid("#121215")
    padding (60, 50, 60, 50)
    xalign 0.5
    yalign 0.5


## --- Estética de papel y tinta (sin paneles oscuros) -------------------------

define INK = "#3d2b1e"
define INK_SOFT = "#7a634c"
define HAND = "fonts/Caveat-500.ttf"
define HAND_B = "fonts/Caveat-700.ttf"

style mt_ink is gui_text:
    size 26
    color INK

style mt_ink_small is mt_ink:
    size 21
    color INK_SOFT

style mt_hand is gui_text:
    font HAND
    size 34
    color INK

style mt_hand_title is mt_hand:
    font HAND_B
    size 44

style mt_ink_title is mt_ink:
    font mm.font_title
    size 30
    kerning 2

style mt_icon_button is button:
    background None
    padding (0, 0)

## Etiqueta discreta para escenas con texto provisional.
screen provisional_tag():
    zorder 50
    text "TEXTO PROVISIONAL" style "mt_tiny":
        xalign 1.0 xoffset -40 ypos 30 color "#e8a77c80"


transform pin_hover:
    on idle:
        easein 0.12 zoom 1.0
    on hover:
        easein 0.12 zoom 1.25

transform icon_hover:
    on idle:
        easein 0.12 zoom 1.0
    on hover:
        easein 0.12 zoom 1.12

transform pop_in:
    on show:
        alpha 0.0 zoom 0.85
        easeout 0.18 alpha 1.0 zoom 1.0
    on hide:
        easein 0.12 alpha 0.0 zoom 0.9

transform marker_bob:
    yoffset 0
    block:
        easein 0.8 yoffset -8
        easeout 0.8 yoffset 0
        repeat

style mt_tag is mt_text:
    size 22
    color "#f2f2f2"
    outlines [(2, "#000000b0", 0, 0)]

## Marcador sobre una zona o personaje con actividades.
screen hotspot_marker(kind):
    if kind == "available":
        add Transform("images/icons/bang.png", zoom=0.42) at marker_bob
    elif kind == "locked":
        add Transform("images/icons/lock.png", zoom=0.28, alpha=0.75)

## Botón-icono con nombre al pasar el cursor (tooltip).
screen icon_button(img, action, tip, size=96):
    imagebutton:
        idle Transform(img, size=(size, size), fit="contain")
        hover Transform(img, size=(size, size), fit="contain", matrixcolor=BrightnessMatrix(0.08))
        action action
        tooltip tip
        at icon_hover

init python:

    def provisional():
        """Marca la escena actual como texto provisional."""
        renpy.show_screen("provisional_tag")

    def period_matrix(soft=False):
        """Tinte de la ilustración según el periodo: mañana neutra, tarde cálida, noche azul."""
        p = current_period()
        if p == "afternoon":
            return TintMatrix("#ffe2c2" if not soft else "#fff0e0")
        if p == "evening":
            return TintMatrix("#5d6a9c" if not soft else "#9aa4c8") * SaturationMatrix(0.75)
        return IdentityMatrix()

    def place_background(lid):
        """
        Fondo de un lugar: images/bg_<lid>.(png|jpg|webp) con el tinte del
        periodo; si no existe, un marcador de posición. Sin lugar: el mapa.
        """
        key = ("bg_" + lid) if lid else "map"
        for ext in ("png", "jpg", "webp"):
            path = "images/%s.%s" % (key, ext)
            if renpy.loadable(path):
                return Transform(path, matrixcolor=period_matrix(soft=(lid is None)))
        name = LOCATIONS[lid]["name"].upper() if lid in LOCATIONS else "AREQUIPA"
        return Fixed(Solid("#101013"),
                     Text(name, font=mm.font_title, size=150, color="#ffffff08",
                          xalign=0.92, yalign=0.88, kerning=12))

    def show_place_background(lid):
        renpy.scene()
        renpy.show("place_bg", what=place_background(lid))

    # ------------------------------------------------ siluetas de referencia

    ## Las siluetas Placeholder son semitransparentes: esta matriz triplica el alfa.
    class AlphaBoostMatrix(ColorMatrix):
        def __init__(self, factor=3.0):
            self.value = factor
        def get(self, value):
            return Matrix([1, 0, 0, 0,  0, 1, 0, 0,  0, 0, 1, 0,  0, 0, 0, value])

    ALPHA_SOLID = AlphaBoostMatrix(6.0)

    def char_sprite(who, hover=False, dim=False, zoom=None):
        """Silueta Placeholder de Ren'Py coloreada con el color del personaje."""
        cs = CHAR_SPRITES[who]
        m = ColorizeMatrix(cs["tint"], "#ffffff")
        if hover:
            m = m * BrightnessMatrix(0.18)
        if dim:
            m = m * BrightnessMatrix(-0.32) * SaturationMatrix(0.5)
        return Transform(Placeholder(cs["base"]), zoom=zoom or cs["zoom"], matrixcolor=ALPHA_SOLID * m)

    def ambient_sprite(amb, hover=False):
        m = ColorizeMatrix("#5a575e" if not hover else "#8a868e", "#ffffff")
        return Transform(Placeholder(amb["base"]), zoom=amb["zoom"], matrixcolor=ALPHA_SOLID * m, alpha=0.85)

    def portrait(who, size=150, dim=False):
        """Busto (cabeza y hombros) de la silueta del personaje."""
        cs = CHAR_SPRITES[who]
        w = 380 if cs["base"] == "boy" else 411
        m = ColorizeMatrix(cs["tint"], "#ffffff")
        if dim:
            m = m * SaturationMatrix(0.0)
        return Transform(Placeholder(cs["base"]), crop=(0, 0, w, 430),
                         size=(size, int(size * 430 / w)), matrixcolor=ALPHA_SOLID * m)

    def ambient_portrait(amb, size=150):
        w = 380 if amb["base"] == "boy" else 411
        return Transform(Placeholder(amb["base"]), crop=(0, 0, w, 430),
                         size=(size, int(size * 430 / w)),
                         matrixcolor=ALPHA_SOLID * ColorizeMatrix("#6a666e", "#ffffff"))

    CAT_ICONS = {"main": "cat_character", "character": "cat_character", "educational": "cat_educational",
                 "exploration": "cat_exploration", "optional": "cat_optional", "ending": "cat_character"}

    def cat_icon(category):
        return "images/icons/%s.png" % CAT_ICONS.get(category, "cat_exploration")

    def item_icon(iid):
        return "images/icons/item_%s.png" % iid

    def period_icon(period=None):
        return "images/icons/period_%s.png" % (period or current_period())

    def paper(name, l=48, t=40, r=48, b=48):
        return Frame("images/ui/%s.png" % name, l, t, r, b)

    def sprite_height(zoom):
        return int(1080 * zoom)

    def journal_available():
        return story_state not in ("arrival",) and story_state != "completed" and cal_day >= 1


## Aviso de descubrimiento: etiqueta de papel con icono que entra por la derecha.
transform toast_in:
    on show:
        xoffset 600 alpha 0.0
        easeout 0.3 xoffset 0 alpha 1.0
    on hide:
        easein 0.3 xoffset 600 alpha 0.0

screen discovery_toast(text, icon, slot=0):
    zorder 150
    frame at toast_in:
        background Frame("images/ui/toast_tag.png", 60, 20, 30, 20)
        padding (66, 18, 40, 26)
        xalign 1.0 xoffset -30 ypos 160 + slot * 110
        hbox:
            spacing 14
            add Transform(icon, size=(64, 64), fit="contain") yalign 0.5
            text text style "mt_hand" size 32 yalign 0.5 substitute False
    timer 3.2 action Hide("toast%d" % slot)
