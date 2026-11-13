## Estilo minimalista para los menús del juego ################################
##
## Este archivo sobrescribe estilos definidos en screens.rpy y gui.rpy.
## 'init offset = 1' asegura que se aplique después de ellos.
## Para volver al diseño por defecto basta con borrar este archivo.

init offset = 1

## Paleta (puedes ajustar aquí) -----------------------------------------------
define mm.bg       = "#101013"
define mm.line     = "#2a2a30"
define mm.dim      = "#5f5f66"
define mm.text     = "#d8d8dc"
define mm.bright   = "#ffffff"
define mm.surface  = "#16161a"
define mm.surface_hover = "#1d1d22"

## Fuentes (todas en game/fonts, licencia OFL) ------------------------------------
## Para probar otra combinación cambia estas dos líneas, p. ej.:
##   "fonts/Syne-800.ttf" + "fonts/SpaceGrotesk-400.ttf"
##   "fonts/Unbounded-700.ttf" + "fonts/Outfit-300.ttf"
##   "fonts/CormorantGaramond-500.ttf" + "fonts/JosefinSans-400.ttf"
## (la fuente de texto también se define en gui.rpy: gui.text_font / gui.interface_text_font)
define mm.font_title = "fonts/Cinzel-700.ttf"
define mm.font_label = "fonts/Cinzel-500.ttf"


## Marco general de los menús ---------------------------------------------------
style game_menu_outer_frame:
    background None

## Título de cada pantalla (Opciones, Cargar, ...), alineado con la navegación.
style game_menu_label:
    xpos 120
    ysize 180

style game_menu_label_text:
    font mm.font_title
    size 46
    color mm.text
    kerning 4
    yalign 0.6

## Navegación lateral (mismo aspecto que el menú principal).
style navigation_button:
    padding (0, 2, 0, 2)
    background None

style navigation_button_text:
    size 34
    kerning 1
    idle_color "#7d7d85"
    hover_color mm.bright
    selected_color mm.bright
    insensitive_color "#3a3a40"

style return_button:
    xpos 120
    yalign 1.0
    yoffset -45

style return_button_text:
    size 24
    color mm.dim
    hover_color mm.bright


## Etiquetas de sección (Pantalla, Saltar, Volumen...) -----------------------------
style pref_label_text:
    font mm.font_label
    size 22
    kerning 2
    color mm.dim

style about_label_text:
    font mm.font_title
    color mm.text

style help_label_text:
    color mm.text


## Botones de opción y casillas: sin imágenes, una raya fina marca el activo -----
style radio_button:
    foreground None
    selected_foreground Fixed(Solid(mm.bright, xsize=14, ysize=2, xpos=0, yalign=0.5))
    hover_foreground Fixed(Solid(mm.dim, xsize=14, ysize=2, xpos=0, yalign=0.5))
    selected_hover_foreground Fixed(Solid(mm.bright, xsize=14, ysize=2, xpos=0, yalign=0.5))

style check_button:
    foreground None
    selected_foreground Fixed(Solid(mm.bright, xsize=14, ysize=2, xpos=0, yalign=0.5))
    hover_foreground Fixed(Solid(mm.dim, xsize=14, ysize=2, xpos=0, yalign=0.5))
    selected_hover_foreground Fixed(Solid(mm.bright, xsize=14, ysize=2, xpos=0, yalign=0.5))


## Deslizadores: línea fina con un marcador vertical ---------------------------
style slider:
    ysize 28
    base_bar None
    left_bar Fixed(Solid(mm.text, ysize=2, yalign=0.5))
    right_bar Fixed(Solid(mm.line, ysize=2, yalign=0.5))
    thumb Solid("#9a9aa2", xsize=4, ysize=20)
    hover_thumb Solid(mm.bright, xsize=4, ysize=20)
    thumb_offset 2

style bar:
    ysize 28
    base_bar None
    left_bar Fixed(Solid(mm.text, ysize=2, yalign=0.5))
    right_bar Fixed(Solid(mm.line, ysize=2, yalign=0.5))

style slider_slider:
    xsize 480


## Barras de desplazamiento ----------------------------------------------------
style vscrollbar:
    xsize 4
    base_bar Solid(mm.surface)
    thumb Solid("#3a3a40")
    hover_thumb Solid("#6a6a72")

style scrollbar:
    ysize 4
    base_bar Solid(mm.surface)
    thumb Solid("#3a3a40")
    hover_thumb Solid("#6a6a72")


## Guardar / Cargar --------------------------------------------------------------
style slot_button:
    background Solid(mm.surface)
    hover_background Solid(mm.surface_hover)

style slot_button_text:
    idle_color mm.dim
    hover_color mm.text

style page_label_text:
    color mm.text
    hover_color mm.bright

style page_button_text:
    idle_color mm.dim
    hover_color mm.bright
    selected_color mm.bright


## Ventana de confirmación (¿Salir?, ¿Sobrescribir?) ------------------------------
style confirm_frame:
    background Solid("#141417")

style confirm_prompt_text:
    color mm.text

style confirm_button_text:
    idle_color "#7d7d85"
    hover_color mm.bright


## Título del menú principal con la fuente de títulos.
style mm_title:
    font mm.font_title
    size 76
    kerning 8

style mm_button_text:
    size 34


## Elecciones dentro de los diálogos -------------------------------------------
style choice_button:
    background Solid("#16161ae6")
    hover_background Solid("#26262c")
    insensitive_background Solid("#121215b0")

style choice_button_text:
    idle_color "#b8b8c0"
    hover_color mm.bright
    insensitive_color "#4a4a50"


## =============================================================================
## Diálogo de pergamino, elecciones de papel y avisos (sin paneles oscuros)
## =============================================================================

style window:
    xfill False
    xsize 1720
    xalign 0.5
    ysize 300
    yalign 1.0
    yoffset -4
    background Frame("images/ui/textbox_paper.png", 70, 60, 70, 60)

style namebox:
    xpos 90
    ypos -26
    background Frame("images/ui/namebox_ribbon.png", 44, 20, 44, 20)
    padding (56, 12, 56, 16)

style say_label:
    color "#fbf5e6"
    size 32
    outlines [(2, "#7a2a1a", 0, 0)]

style say_dialogue:
    color "#3a2a1c"
    xpos 110
    xsize 1480
    ypos 96

style quick_button_text:
    idle_color "#8a7660"
    hover_color "#c8503c"
    selected_color "#c8503c"
    insensitive_color "#c8bba0"

style choice_button:
    background Frame("images/ui/paper_tag.png", 40, 24, 40, 30)
    hover_background Frame("images/ui/paper_tag_hover.png", 40, 24, 40, 30)
    insensitive_background Frame("images/ui/paper_tag_locked.png", 40, 24, 40, 30)
    padding (50, 22, 50, 30)

style choice_button_text:
    idle_color "#3d2b1e"
    hover_color "#c8503c"
    insensitive_color "#9a8a74"

style notify_frame:
    background Frame("images/ui/toast_tag.png", 60, 20, 30, 20)
    padding (70, 26, 44, 32)

style notify_text:
    font "fonts/Caveat-500.ttf"
    size 32
    color "#3d2b1e"

style quick_menu:
    yoffset -26

style quick_button_text:
    idle_color "#6a5644"
