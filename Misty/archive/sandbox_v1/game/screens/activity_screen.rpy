## =============================================================================
## screens/activity_screen.rpy — Vista panorámica de un lugar
## =============================================================================
##
## Devuelve: ("select", hotspot_id | None) | ("event", event_id) | ("map",)
## La panorámica (3840 px) se recorre arrastrando, con la rueda, acercando el
## cursor a los bordes o con las flechas. Personajes = siluetas Placeholder.
## Al seleccionar algo aparece una tarjeta de papel con su retrato y sus
## actividades (icono de tipo + relojes de coste).

init offset = 2

style mt_tag_text is mt_ink:
    size 25

screen location_view(lid, sel=None):
    $ sc = SCENES[lid]
    $ loc = LOCATIONS[lid]

    viewport id "pano":
        xadjustment PANO_ADJ[lid]
        draggable True
        mousewheel "horizontal"
        edgescroll (110, 1400)
        child_size (PANO_W, 1080)

        fixed:
            xysize (PANO_W, 1080)
            add place_background(lid)

            ## Objetos clicables
            for o in sc["objects"]:
                button:
                    xpos o["x"] ypos o["y"] anchor (0.5, 0.5)
                    xysize (o["w"], o["h"])
                    background None
                    hover_background Solid("#fff6dc33")
                    selected_background Solid("#fff6dc22")
                    selected (sel == o["id"])
                    action Return(("select", o["id"]))
                    tooltip o["label"]
            for o in sc["objects"]:
                $ mk = hotspot_marker(lid, o["id"])
                if mk:
                    fixed:
                        xpos o["x"] ypos (o["y"] - o["h"] // 2 - 10) anchor (0.5, 1.0) fit_first True
                        use hotspot_marker(mk)

            ## Transeúntes (solo ambiente)
            for i, amb in enumerate(sc["ambient"]):
                imagebutton:
                    idle ambient_sprite(amb)
                    hover ambient_sprite(amb, True)
                    xpos amb["x"] ypos amb["y"] anchor (0.5, 1.0)
                    focus_mask True
                    action Return(("select", "amb:%d" % i))
                    tooltip amb["name"]

            ## Personajes principales
            for who in scene_people(lid):
                $ px, py = sc["people_pos"][who]
                $ z = CHAR_SPRITES[who]["zoom"]
                imagebutton:
                    idle char_sprite(who)
                    hover char_sprite(who, hover=True)
                    selected_idle char_sprite(who, hover=True)
                    selected (sel == who)
                    xpos px ypos py anchor (0.5, 1.0)
                    focus_mask True
                    action Return(("select", who))
                    tooltip CHAR_NAMES[who]
                $ mk = hotspot_marker(lid, who)
                if mk:
                    fixed:
                        xpos px ypos (py - sprite_height(z) - 6) anchor (0.5, 1.0) fit_first True
                        use hotspot_marker(mk)

    ## Flechas
    fixed:
        xpos 20 yalign 0.5 xysize (90, 90)
        use icon_button("images/icons/arrow_left.png", Function(pano_scroll, lid, -700), "", 80)
    fixed:
        xalign 1.0 xoffset -20 yalign 0.5 xysize (90, 90)
        use icon_button("images/icons/arrow_right.png", Function(pano_scroll, lid, 700), "", 80)

    ## Letrero con el nombre del lugar
    fixed:
        xalign 0.5 ypos 0 xysize (760, 170)
        add "images/ui/sign_wood.png"
        text loc["name"] font mm.font_title size 34 color "#fbf5e6" kerning 2 xalign 0.5 ypos 68 outlines [(2, "#4a2e1a", 0, 0)] substitute False

    use calendar_hud

    ## Nombre de lo que está bajo el cursor
    $ tip = GetTooltip()
    if tip:
        text tip style "mt_pin_text" size 30 xalign 0.5 ypos 178 substitute False

    ## Volver al mapa
    fixed:
        xpos 30 yalign 1.0 yoffset -24 xysize (110, 110)
        use icon_button("images/icons/map.png", Return(("map",)), "Volver al mapa", 104)

    ## Tarjeta de la selección (se oculta mientras la mochila o el diario están abiertos)
    if sel and not renpy.get_screen("inventory_screen") and not renpy.get_screen("journal_screen"):
        use hotspot_card(lid, sel)


screen hotspot_card(lid, sel):
    $ info = hotspot_info(lid, sel)
    $ evs = location_events(lid, sel) if info["kind"] != "ambient" else []
    $ evs = [t for t in evs if t[1] != "done"] + [t for t in evs if t[1] == "done"][:1]

    frame at pop_in:
        background paper("paper_card", 50, 44, 50, 54)
        padding (54, 44, 54, 58)
        xalign 0.5 yalign 1.0 yoffset -20
        xminimum 760 xmaximum 1100

        hbox:
            spacing 30
            ## Retrato o icono
            fixed:
                xysize (170, 190) yalign 0.0
                if info["kind"] == "person":
                    add portrait(sel, 170)
                elif info["kind"] == "ambient":
                    add ambient_portrait(SCENES[lid]["ambient"][int(sel[4:])], 170)
                else:
                    $ ic = cat_icon(EVENTS[evs[0][0]]["category"]) if evs else "images/icons/cat_exploration.png"
                    add Transform(ic, zoom=1.2) align (0.5, 0.4)

            vbox:
                spacing 12
                yalign 0.0
                text info["label"] style "mt_ink_title" substitute False
                if info["flavor"]:
                    text info["flavor"] style "mt_hand" size 30 xmaximum 760 substitute False
                elif not evs and info["kind"] != "ambient":
                    text "Nada por ahora." style "mt_hand" size 30 color INK_SOFT

                for (eid, st, why) in evs:
                    $ ev = EVENTS[eid]
                    if st == "available":
                        button:
                            background paper("paper_tag", 40, 24, 40, 30)
                            hover_background paper("paper_tag_hover", 40, 24, 40, 30)
                            padding (34, 18, 40, 26)
                            action Return(("event", eid))
                            at icon_hover
                            hbox:
                                spacing 14
                                add Transform(cat_icon(ev["category"]), zoom=0.36) yalign 0.5
                                text ev["title"] style "mt_tag_text" yalign 0.5 substitute False
                                if ev["time_cost"]:
                                    for _c in range(ev["time_cost"]):
                                        add Transform("images/icons/clock.png", zoom=0.26) yalign 0.5
                                else:
                                    add Transform("images/icons/free.png", zoom=0.26) yalign 0.5
                    elif st == "locked":
                        frame:
                            background paper("paper_tag_locked", 40, 24, 40, 30)
                            padding (34, 18, 40, 26)
                            hbox:
                                spacing 14
                                add Transform("images/icons/lock.png", zoom=0.32) yalign 0.5
                                vbox:
                                    yalign 0.5
                                    text ev["title"] style "mt_tag_text" color "#8a7a66" substitute False
                                    text why style "mt_hand" size 24 color "#a0683c" substitute False
                    else:
                        hbox:
                            spacing 10
                            add Transform("images/icons/free.png", zoom=0.24, alpha=0.6) yalign 0.5
                            text ev["title"] style "mt_hand" size 26 color "#9a8a74" yalign 0.5 substitute False

            ## Cerrar
            imagebutton:
                idle Transform("images/icons/close.png", zoom=0.42)
                hover Transform("images/icons/close.png", zoom=0.48)
                action Return(("select", None))
                yalign 0.0
                tooltip "Cerrar"

