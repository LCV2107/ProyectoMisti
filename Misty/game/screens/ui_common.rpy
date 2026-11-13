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

    TINTS = {
        "day": IdentityMatrix(),
        "afternoon": TintMatrix("#ffe2c2"),
        "night": TintMatrix("#5d6a9c") * SaturationMatrix(0.75),
    }

    def bg_image(name, tint="day", crop=None):
        """Fondo images/<name>.png con tinte de hora del día (y recorte opcional)."""
        path = "images/%s.png" % name
        kw = {"matrixcolor": TINTS.get(tint, IdentityMatrix())}
        if crop:
            kw["crop"] = crop
        return Transform(path, **kw)

    def show_bg(name, tint="day", crop=None):
        renpy.scene()
        renpy.show("place_bg", what=bg_image(name, tint, crop))

    ## Las siluetas Placeholder son semitransparentes: esta matriz multiplica el alfa.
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

    def crowd_sprite(base, zoom, shade="#5a575e", hover=False):
        """Silueta de transeúnte (gris)."""
        m = ColorizeMatrix("#8a868e" if hover else shade, "#ffffff")
        return Transform(Placeholder(base), zoom=zoom, matrixcolor=ALPHA_SOLID * m)

    def portrait(who, size=150):
        """Busto (cabeza y hombros) de la silueta del personaje."""
        cs = CHAR_SPRITES[who]
        w = 380 if cs["base"] == "boy" else 411
        return Transform(Placeholder(cs["base"]), crop=(0, 0, w, 430),
                         size=(size, int(size * 430 / w)),
                         matrixcolor=ALPHA_SOLID * ColorizeMatrix(cs["tint"], "#ffffff"))

    def item_icon(iid):
        return "images/icons/item_%s.png" % iid

    def paper(name, l=48, t=40, r=48, b=48):
        return Frame("images/ui/%s.png" % name, l, t, r, b)

    def place_thumb(bg, w=250, h=140, x0=None):
        """Miniatura de una panorámica (images/bg_<lugar>.png)."""
        path = "images/%s.png" % bg
        if x0 is None:
            x0 = 960
        return Transform(path, crop=(x0, 0, 1920, 1080), size=(w, h))

    def journal_available():
        return not main_menu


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
