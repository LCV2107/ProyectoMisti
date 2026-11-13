## =============================================================================
## screens/city_map.rpy — Mapa ilustrado de Arequipa (clic para ir)
## =============================================================================
##
## Devuelve: ("goto", location_id) | ("rest",)
## Moverse no consume tiempo. Marcadores: chincheta naranja = hay actividades,
## azul = abierto, gris = cerrado o bloqueado.

init offset = 2

style mt_pin_text is mt_text:
    size 26
    color INK
    outlines [(4, "#f2ebdd", 0, 0)]

screen city_map():
    add place_background(None)
    use calendar_hud

    for lid in map_locations():
        $ st, why = location_status(lid)
        $ mx, my = MAP_POS[lid]
        $ n_av = len(available_events(lid)) if st == "open" else 0
        $ pin = "pin" if n_av else ("pin_quiet" if st == "open" else "pin_locked")
        button:
            pos (mx, my) anchor (0.5, 1.0)
            background None
            action (Return(("goto", lid)) if st == "open" else NullAction())
            tooltip lid
            at pin_hover
            vbox:
                spacing 0
                fixed:
                    xysize (76, 76) xalign 0.5
                    add Transform("images/icons/%s.png" % pin, size=(76, 76))
                    if n_av:
                        text str(n_av) font mm.font_title size 24 color INK xpos 38 xanchor 0.5 ypos 13
                text LOCATIONS[lid]["name"] style "mt_pin_text" xalign 0.5 substitute False color (INK if st == "open" else "#8a8279")

    ## Ficha de papel del lugar bajo el cursor
    $ tip = GetTooltip()
    if tip in LOCATIONS:
        $ st, why = location_status(tip)
        $ mx, my = MAP_POS[tip]
        frame at pop_in:
            background paper("paper_note", 30, 24, 30, 30)
            padding (40, 30, 40, 40)
            xpos (mx + 60 if mx < 1300 else mx - 560) ypos (my - 150)
            xmaximum 520
            vbox:
                spacing 10
                text LOCATIONS[tip]["name"] style "mt_ink_title" substitute False
                if st == "open":
                    $ who = people_at(tip)
                    $ n_av = len(available_events(tip))
                    hbox:
                        spacing 10
                        for w in who:
                            add portrait(w, 64)
                        for _i in range(n_av):
                            add Transform("images/icons/bang.png", zoom=0.3) yalign 0.5
                else:
                    hbox:
                        spacing 10
                        add Transform("images/icons/lock.png", zoom=0.32) yalign 0.5
                        text why style "mt_hand" size 28 yalign 0.5 xmaximum 380 substitute False

    ## Próximo acontecimiento: una nota clavada en el mapa
    $ nxt = next_main_event()
    if nxt:
        $ (d, p, eid) = nxt
        frame:
            background paper("paper_note", 30, 24, 30, 30)
            padding (36, 26, 36, 36)
            xalign 1.0 xoffset -40 ypos 150
            xmaximum 460
            hbox:
                spacing 14
                add Transform(period_icon(p), zoom=0.5) yalign 0.5
                vbox:
                    yalign 0.5
                    text EVENTS[eid]["title"] style "mt_hand" size 32 substitute False
                    $ when = ("hoy" if d == cal_day else cal_date_text(d).lower()) + (" · " + SLOT_TIME_NOTES[(d, p)].split(" a las ")[-1] if (d, p) in SLOT_TIME_NOTES else "")
                    text when style "mt_hand" size 24 color INK_SOFT substitute False

    ## Pasar el tiempo
    fixed:
        xpos 40 yalign 1.0 yoffset -30 xysize (110, 110)
        use icon_button("images/icons/hourglass.png", Return(("rest",)), "Dejar pasar el tiempo", 100)

    ## Nombre de los iconos al pasar el cursor
    if tip and tip not in LOCATIONS:
        text tip style "mt_pin_text" xpos 160 yalign 1.0 yoffset -64 substitute False
