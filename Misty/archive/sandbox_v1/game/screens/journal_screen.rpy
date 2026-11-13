## =============================================================================
## screens/journal_screen.rpy — Diario de Miguel como libro
## =============================================================================
##
## El libro se abre sobre la escena. Las cintas de marcapáginas son las
## secciones; las flechas pasan de página. Clic fuera = cerrar.

init offset = 2

transform book_open_anim:
    on show:
        alpha 0.0 zoom 0.25 rotate -12 xoffset 620 yoffset -380
        easeout 0.38 alpha 1.0 zoom 1.0 rotate 0 xoffset 0 yoffset 0
    on replace:
        alpha 0.85
        easein 0.12 alpha 1.0
    on hide:
        easein 0.25 alpha 0.0 zoom 0.3 xoffset 620 yoffset -380

init python:
    JOURNAL_TABS = (("events", "Acontecimientos", "book"),
                    ("people", "Personajes", "heart"),
                    ("places", "Lugares", "pin"),
                    ("knowledge", "Conocimientos", "knowledge"),
                    ("memories", "Recuerdos", "memory"))
    JOURNAL_PER_PAGE = {"events": 5, "people": 1, "places": 3, "knowledge": 2, "memories": 4}

    def journal_items(tab):
        if tab == "events":
            return list(journal_entries)
        if tab == "people":
            return [w for w in JOURNAL_CHARACTERS if any(CHAR_NOTES[n][0] == w for n in char_notes)]
        if tab == "places":
            return list(visited)
        if tab == "knowledge":
            return list(knowledge)
        return list(memories)

    def journal_pages(tab):
        items = journal_items(tab)
        n = JOURNAL_PER_PAGE[tab]
        return [items[i:i + n] for i in range(0, len(items), n)] or [[]]

    def place_thumb(lid, w=250, h=140):
        path = "images/bg_%s.png" % lid
        if not renpy.loadable(path):
            return Solid("#d8ccb6", xysize=(w, h))
        x0 = int(SCENES.get(lid, {}).get("initial", 0.5) * (PANO_W - 1920))
        return Transform(path, crop=(x0, 0, 1920, 1080), size=(w, h))

    def rel_hearts(who):
        return min(5, rel(who) // 2 + 1)


screen journal_page(tab, entries):
    vbox:
        spacing 22
        if not entries:
            text "Página en blanco…" style "mt_hand" color INK_SOFT

        elif tab == "events":
            for jid in entries:
                text JOURNAL_TEXT[jid] style "mt_hand" size 32 substitute False

        elif tab == "people":
            for who in entries:
                hbox:
                    spacing 20
                    add portrait(who, 150)
                    vbox:
                        yalign 0.5 spacing 6
                        text CHAR_NAMES[who] style "mt_hand_title" substitute False
                        if who in relationships:
                            hbox:
                                spacing 4
                                for _h in range(rel_hearts(who)):
                                    add Transform("images/icons/heart.png", zoom=0.26)
                for n in char_notes:
                    if CHAR_NOTES[n][0] == who:
                        text CHAR_NOTES[n][1] style "mt_hand" size 30 substitute False

        elif tab == "places":
            for lid in entries:
                hbox:
                    spacing 20
                    frame:
                        background Solid("#fdfbf5") padding (8, 8, 8, 8)
                        add place_thumb(lid)
                    text LOCATIONS[lid]["name"] style "mt_hand_title" size 38 yalign 0.5 xmaximum 300 substitute False

        elif tab == "knowledge":
            for kid in entries:
                vbox:
                    spacing 4
                    hbox:
                        spacing 10
                        add Transform("images/icons/knowledge.png", zoom=0.34) yalign 0.5
                        text KNOWLEDGE[kid]["title"] style "mt_hand_title" size 36 yalign 0.5 substitute False
                    text KNOWLEDGE[kid]["text"] style "mt_hand" size 27 substitute False

        else:
            grid 2 2:
                spacing 20
                for mid in entries:
                    fixed:
                        xysize (290, 330)
                        add Transform("images/ui/polaroid.png", zoom=0.9) rotate ((len(mid) % 9) - 4)
                        text MEMORY_TEXT[mid][0] style "mt_hand" size 24 xpos 135 xanchor 0.5 ypos 228 xsize 230 text_align 0.5 substitute False
                for _e in range(4 - len(entries)):
                    null


screen journal_screen(tab="events", page=0):
    zorder 100
    modal True
    key "game_menu" action Hide("journal_screen")

    $ pages = journal_pages(tab)
    $ page = max(0, min(page, (len(pages) - 1) // 2))

    button:
        xfill True yfill True
        background None
        action Hide("journal_screen")

    fixed at book_open_anim:
        xysize (1560, 940) align (0.5, 0.58)
        button:
            xysize (1560, 940) background None action NullAction()
        add "images/ui/book_open.png"

        ## Cintas de marcapáginas (secciones)
        for i, (key, label, ic) in enumerate(JOURNAL_TABS):
            $ on = (tab == key)
            button:
                xpos 900 + i * 110 ypos (-40 if on else -70)
                background None
                action Show("journal_screen", tab=key, page=0)
                tooltip label
                at icon_hover
                fixed:
                    xysize (90, 200)
                    add "images/ui/ribbon_%d.png" % i
                    add Transform("images/icons/%s.png" % ic, zoom=0.42) xpos 45 xanchor 0.5 ypos 100

        ## Título de la sección
        text dict((k, l) for (k, l, _i) in JOURNAL_TABS)[tab] style "mt_hand_title" size 48 xpos 130 ypos 104 substitute False

        ## Páginas
        fixed:
            xpos 130 ypos 186 xysize (600, 660)
            use journal_page(tab, pages[page * 2] if page * 2 < len(pages) else [])
        fixed:
            xpos 850 ypos 150 xysize (600, 690)
            use journal_page(tab, pages[page * 2 + 1] if page * 2 + 1 < len(pages) else [])

        ## Pasar página
        if page > 0:
            imagebutton:
                idle Transform("images/icons/arrow_left.png", zoom=0.6)
                hover Transform("images/icons/arrow_left.png", zoom=0.67)
                action Show("journal_screen", tab=tab, page=page - 1)
                pos (110, 860) anchor (0.5, 0.5)
        if (page + 1) * 2 < len(pages):
            imagebutton:
                idle Transform("images/icons/arrow_right.png", zoom=0.6)
                hover Transform("images/icons/arrow_right.png", zoom=0.67)
                action Show("journal_screen", tab=tab, page=page + 1)
                pos (1450, 860) anchor (0.5, 0.5)

        imagebutton:
            idle Transform("images/icons/close.png", zoom=0.55)
            hover Transform("images/icons/close.png", zoom=0.62)
            action Hide("journal_screen")
            pos (1510, 60) anchor (0.5, 0.5)

    $ tip = GetTooltip()
    if tip:
        text tip style "mt_pin_text" xalign 0.5 yalign 1.0 yoffset -6 substitute False
