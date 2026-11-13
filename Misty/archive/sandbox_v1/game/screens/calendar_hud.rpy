## =============================================================================
## screens/calendar_hud.rpy — Hoja de calendario, periodo y accesos (iconos)
## =============================================================================

init offset = 2

transform period_now:
    zoom 1.0
    block:
        easein 1.2 zoom 1.06
        easeout 1.2 zoom 1.0
        repeat

screen calendar_hud():
    $ d = cal_date()
    ## Hoja de calendario
    fixed:
        xpos 36 ypos 12 xysize (240, 270)
        add "images/ui/calendar_page.png" zoom 0.86
        text _WEEKDAYS[d.weekday()][:3].upper() font mm.font_title size 22 color "#fbf5e6" kerning 3 xpos 103 xanchor 0.5 ypos 40
        text str(d.day) font mm.font_title size 76 color INK xpos 103 xanchor 0.5 ypos 80
        text _MONTHS[d.month - 1][:3].upper() font mm.font_title size 18 color INK_SOFT kerning 4 xpos 103 xanchor 0.5 ypos 172

    ## Periodo actual (grande) y los tres periodos del día (pequeños)
    fixed:
        xpos 214 ypos 28 xysize (300, 200)
        add Transform(period_icon(), zoom=0.95) at period_now
        hbox:
            ypos 128 spacing 6
            for i, p in enumerate(PERIODS):
                $ s = slot(cal_day, p)
                $ a = 0.25 if i < cal_period else (1.0 if i == cal_period else (0.7 if s == "free" else 0.45))
                add Transform(period_icon(p), zoom=0.36, alpha=a)

    ## Mochila y diario
    hbox:
        xalign 1.0 xoffset -40 ypos 24
        spacing 18
        use icon_button("images/icons/backpack.png", Show("inventory_screen"), "Mochila", 104)
        use icon_button("images/icons/book.png", Show("journal_screen"), "Diario", 104)


## Resumen de la jornada: una doble página del diario.
screen day_summary():
    modal True
    $ snap = day_snapshot
    $ new_k = [k for k in knowledge if k not in snap.get("knowledge", [])]
    $ new_i = [i for i in inventory if i not in snap.get("inventory", [])]
    $ new_m = [x for x in memories if x not in snap.get("memories", [])]
    $ rel_up = [w for w in ("valentina", "jair", "agustin") if relationships[w] > snap.get("relationships", {}).get(w, 0)]

    fixed at book_open_anim:
        xysize (1560, 940) align (0.5, 0.55)
        add "images/ui/book_open.png"

        ## Página izquierda: el día y lo que hiciste
        vbox:
            xpos 130 ypos 120 xsize 590 spacing 10
            text cal_date_text() style "mt_hand_title" substitute False
            add Transform(period_icon("evening"), zoom=0.5)
            null height 6
            if today_log:
                for eid in today_log:
                    hbox:
                        spacing 14
                        add Transform(cat_icon(EVENTS[eid]["category"]), zoom=0.36) yalign 0.5
                        text EVENTS[eid]["title"] style "mt_hand" size 30 yalign 0.5 substitute False
            else:
                text "Un día tranquilo." style "mt_hand"

        ## Página derecha: lo que te llevas
        vbox:
            xpos 850 ypos 130 xsize 590 spacing 18
            if new_i:
                hbox:
                    spacing 10
                    for i in new_i:
                        add Transform(item_icon(i), zoom=0.7)
            if new_k:
                for k in new_k:
                    hbox:
                        spacing 12
                        add Transform("images/icons/knowledge.png", zoom=0.36) yalign 0.5
                        text KNOWLEDGE[k]["title"] style "mt_hand" size 30 yalign 0.5 substitute False
            if new_m:
                hbox:
                    spacing 14
                    for x in new_m[:3]:
                        fixed:
                            xysize (150, 170)
                            add Transform("images/ui/polaroid.png", zoom=0.5) rotate ((len(x) % 9) - 4)
                            text MEMORY_TEXT[x][0] style "mt_hand" size 20 xpos 75 xanchor 0.5 ypos 124 xsize 130 text_align 0.5 substitute False
            if rel_up:
                hbox:
                    spacing 22
                    for w in rel_up:
                        hbox:
                            spacing 4
                            add portrait(w, 70)
                            add Transform("images/icons/heart.png", zoom=0.32) yalign 1.0

        imagebutton:
            idle Transform("images/icons/arrow_right.png", zoom=0.75)
            hover Transform("images/icons/arrow_right.png", zoom=0.82)
            action Return(True)
            xpos 1440 ypos 820 anchor (0.5, 0.5)
            tooltip "Continuar"
