## =============================================================================
## screens/chapter_book.rpy — El diario de Miguel como índice del juego
## =============================================================================
##
## mode="hub"  : pantalla principal del juego (call screen). Devuelve
##               ("play", n) | ("tab", tab) | ("sel", n) | "menu".
## mode="view" : consulta durante un capítulo (Show/Hide), sin jugar.

init offset = 2

transform book_open_anim:
    on show:
        alpha 0.0 zoom 0.3 rotate -10
        easeout 0.35 alpha 1.0 zoom 1.0 rotate 0
    on replace:
        alpha 0.85
        easein 0.12 alpha 1.0
    on hide:
        easein 0.2 alpha 0.0 zoom 0.4

transform stamp_in(d=0.0):
    alpha 0.0 zoom 2.2 rotate -18
    pause d
    easein 0.25 alpha 1.0 zoom 1.0 rotate -6

default book_ksel = None

transform polaroid_tilt(a, z=0.9):
    rotate a
    rotate_pad False
    zoom z

## Polaroid del diario: foto dentro de la ventana (38,38,224x196) y pie en la franja blanca.
screen polaroid(mid, angle=0, z=0.9):
    fixed at polaroid_tilt(angle, z):
        xysize (300, 340)
        add "images/ui/polaroid.png"
        add memory_thumb(mid, 224, 196) xpos 38 ypos 38
        text MEMORIES[mid][0] style "mt_hand" size 24 xalign 0.5 ypos 250 xsize 250 text_align 0.5 substitute False

init python:
    BOOK_TABS = (("chapters", "Capítulos", "book"),
                 ("knowledge", "Conocimientos", "knowledge"),
                 ("memories", "Recuerdos", "memory"))

    def book_action(mode, **kw):
        """Acción de navegación del libro según el modo."""
        if mode == "hub":
            if "play" in kw:
                return Return(("play", kw["play"]))
            if "tab" in kw:
                return Return(("tab", kw["tab"]))
            if "sel" in kw:
                return Return(("sel", kw["sel"]))
            return Return("menu")
        if "tab" in kw:
            return Show("chapter_book", mode="view", tab=kw["tab"], sel=kw.get("sel"))
        if "sel" in kw:
            return Show("chapter_book", mode="view", tab="chapters", sel=kw["sel"])
        return Hide("chapter_book")

    def stars_row(n_stars, size=0.3):
        return [Transform("images/icons/%s.png" % ("star_full" if i < n_stars else "star_empty"), zoom=size)
                for i in range(3)]


screen chapter_book(mode="hub", tab="chapters", sel=None):
    zorder 100
    modal True
    if mode == "view":
        key "game_menu" action Hide("chapter_book")
        button:
            xfill True yfill True background None action Hide("chapter_book")

    $ sel = sel or next_chapter() or 7

    fixed at book_open_anim:
        xysize (1560, 940) align (0.5, 0.56)
        button:
            xysize (1560, 940) background None action NullAction()
        add "images/ui/book_open.png"

        ## Cintas
        for i, (key, label, ic) in enumerate(BOOK_TABS):
            $ on = (tab == key)
            button:
                xpos 1050 + i * 120 ypos (-40 if on else -70)
                background None
                action book_action(mode, tab=key)
                tooltip label
                at icon_hover
                fixed:
                    xysize (90, 200)
                    add "images/ui/ribbon_%d.png" % i
                    add Transform("images/icons/%s.png" % ic, zoom=0.42) xpos 45 xanchor 0.5 ypos 100

        if tab == "chapters":
            ## Página izquierda: índice
            text "Diario de Miguel" style "mt_hand_title" size 50 xpos 130 ypos 100
            vbox:
                xpos 130 ypos 190 spacing 8
                for c in CHAPTERS:
                    $ n = c["n"]
                    $ ok = chapter_unlocked(n)
                    button:
                        background (Solid("#e8a77c33") if n == sel else None)
                        hover_background Solid("#e8a77c22")
                        padding (12, 6, 12, 6)
                        xsize 610
                        action (book_action(mode, sel=n) if ok else NullAction())
                        hbox:
                            spacing 16
                            text str(n) font mm.font_title size 34 color (INK if ok else "#b8a890") yalign 0.5 min_width 30
                            text c["title"] style "mt_hand" size 34 color (INK if ok else "#b8a890") yalign 0.5 xsize 330 substitute False
                            if chapter_done(n):
                                hbox:
                                    yalign 0.5 spacing 2
                                    for st in stars_row(chapter_stars[n], 0.26):
                                        add st
                            elif not ok:
                                add Transform("images/icons/lock.png", zoom=0.26) yalign 0.5
                            else:
                                add Transform("images/icons/bang.png", zoom=0.3) yalign 0.5
            text ("%d de %d estrellas" % (total_stars(), 3 * len(CHAPTERS))) style "mt_hand" size 28 color INK_SOFT xpos 140 ypos 800 substitute False

            ## Página derecha: el capítulo seleccionado
            $ c = chapter(sel)
            vbox:
                xpos 850 ypos 150 xsize 600 spacing 16
                text ("Capítulo %d" % sel) style "mt_hand" size 30 color INK_SOFT substitute False
                text c["title"] style "mt_hand_title" size 54 substitute False
                fixed:
                    xysize (600, 260)
                    frame:
                        background Solid("#fdfbf5") padding (10, 10, 10, 10) xalign 0.5
                        add memory_thumb(c["memory"], 440, 230)
                    if chapter_done(sel):
                        add Transform("images/icons/check.png", zoom=0.7) xalign 0.95 yalign 0.95 at stamp_in
                text c["summary"] style "mt_hand" size 32 substitute False
                hbox:
                    spacing 12
                    add Transform("images/icons/cat_exploration.png", zoom=0.34) yalign 0.5
                    text ("Minijuego: " + c["game"]) style "mt_hand" size 30 yalign 0.5 substitute False
                if mode == "hub" and chapter_unlocked(sel):
                    button:
                        background paper("paper_tag", 40, 24, 40, 30)
                        hover_background paper("paper_tag_hover", 40, 24, 40, 30)
                        padding (40, 18, 48, 26)
                        action book_action(mode, play=sel)
                        at icon_hover
                        hbox:
                            spacing 14
                            add Transform("images/icons/arrow_right.png", zoom=0.36) yalign 0.5
                            text ("Repetir" if chapter_done(sel) else "Jugar") style "mt_ink_title" yalign 0.5

        elif tab == "knowledge":
            text "Lo que aprendí" style "mt_hand_title" size 50 xpos 130 ypos 100
            $ ks = list(knowledge)
            $ kcur = book_ksel if book_ksel in ks else (ks[0] if ks else None)
            vbox:
                xpos 130 ypos 190 xsize 600 spacing 4
                if not ks:
                    text "Todavía nada… ¡juega el primer capítulo!" style "mt_hand" color INK_SOFT
                for kid in ks:
                    button:
                        xfill True ysize 54 padding (14, 0, 10, 0)
                        background (Solid("#e9cfa866") if kid == kcur else None)
                        hover_background Solid("#e9cfa844")
                        action SetVariable("book_ksel", kid)
                        hbox:
                            spacing 12 yalign 0.5
                            add Transform("images/icons/knowledge.png", zoom=0.28) yalign 0.5
                            text KNOWLEDGE[kid]["title"] style "mt_hand_title" size 28 yalign 0.5 substitute False
            text ("%d de %d conocimientos" % (len(ks), len(KNOWLEDGE))) style "mt_hand" size 28 color INK_SOFT xpos 140 ypos 800 substitute False
            if kcur:
                vbox:
                    xpos 850 ypos 170 xsize 590 spacing 22
                    add Transform("images/icons/knowledge.png", zoom=0.5)
                    text KNOWLEDGE[kcur]["title"] style "mt_hand_title" size 46 substitute False
                    text KNOWLEDGE[kcur]["text"] style "mt_hand" size 30 line_spacing 4 substitute False

        else:
            text "Recuerdos" style "mt_hand_title" size 50 xpos 130 ypos 100
            if not memories:
                text "Aún no hay fotos en el diario." style "mt_hand" color INK_SOFT xpos 140 ypos 200
            for idx, mid in enumerate(memories):
                $ pg, k = divmod(idx, 4)
                fixed:
                    xysize (300, 340)
                    xpos (150 + pg * 720 + (k % 2) * 300) ypos (175 + (k // 2) * 320)
                    use polaroid(mid, (idx * 7 % 9) - 4)
            text ("%d de %d recuerdos" % (len(memories), len(MEMORIES))) style "mt_hand" size 28 color INK_SOFT xpos 140 ypos 800 substitute False

        ## Cerrar / salir
        imagebutton:
            idle Transform("images/icons/close.png", zoom=0.55)
            hover Transform("images/icons/close.png", zoom=0.62)
            action book_action(mode)
            pos (1510, 60) anchor (0.5, 0.5)
            tooltip ("Volver al menú principal" if mode == "hub" else "Cerrar")

    $ tip = GetTooltip()
    if tip:
        text tip style "mt_pin_text" xalign 0.5 yalign 1.0 yoffset -6 substitute False


## Resultado de un capítulo: página con estrellas, aprendizajes y recuerdo.
screen chapter_result(n, stars):
    modal True
    $ c = chapter(n)
    fixed at book_open_anim:
        xysize (1560, 940) align (0.5, 0.56)
        add "images/ui/book_open.png"
        vbox:
            xpos 130 ypos 140 xsize 600 spacing 18
            text ("Capítulo %d" % n) style "mt_hand" size 32 color INK_SOFT substitute False
            text c["title"] style "mt_hand_title" size 56 substitute False
            hbox:
                spacing 10
                for i in range(3):
                    add Transform("images/icons/%s.png" % ("star_full" if i < stars else "star_empty"), zoom=0.8) at stamp_in(0.25 + i * 0.25)
            null height 10
            for kid in c["knowledge"]:
                hbox:
                    spacing 12
                    add Transform("images/icons/knowledge.png", zoom=0.36) yalign 0.5
                    text KNOWLEDGE[kid]["title"] style "mt_hand" size 32 yalign 0.5 substitute False
        fixed:
            xpos 980 ypos 150 xysize (420, 470)
            use polaroid(c["memory"], 4, 1.35)
        text "Nuevo recuerdo en el diario" style "mt_hand" size 30 color INK_SOFT xpos 1182 xanchor 0.5 ypos 640 substitute False
        imagebutton:
            idle Transform("images/icons/arrow_right.png", zoom=0.75)
            hover Transform("images/icons/arrow_right.png", zoom=0.82)
            action Return(True)
            pos (1440, 820) anchor (0.5, 0.5)
    if mt_autoplay:
        timer 0.05 action Return(True)


## Etiqueta del capítulo durante el minijuego + instrucción breve + mensajes.
screen mg_hud(n, instruction, msg=None, who=None):
    frame:
        background paper("paper_note", 30, 24, 30, 30)
        padding (34, 22, 40, 30)
        xpos 30 ypos 24 xmaximum 720
        vbox:
            spacing 4
            text ("Capítulo %d · %s" % (n, chapter(n)["title"])) style "mt_ink_title" size 26 substitute False
            text instruction style "mt_hand" size 30 substitute False
    if msg:
        frame at pop_in:
            background paper("paper_card", 50, 44, 50, 54)
            padding (44, 34, 50, 46)
            xalign 0.5 yalign 1.0 yoffset -24 xmaximum 1100
            hbox:
                spacing 20
                if who:
                    add portrait(who, 110) yalign 0.5
                text msg style "mt_hand" size 34 yalign 0.5 xmaximum 860 substitute False
    fixed:
        xalign 1.0 xoffset -30 ypos 24 xysize (104, 104)
        use icon_button("images/icons/book.png", Show("chapter_book", mode="view"), "Diario", 100)
