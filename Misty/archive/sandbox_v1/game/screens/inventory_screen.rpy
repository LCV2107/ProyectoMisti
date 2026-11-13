## =============================================================================
## screens/inventory_screen.rpy — Mochila abierta sobre la escena
## =============================================================================
##
## No es un menú aparte: la mochila sube desde abajo sobre el escenario actual.
## Los objetos son iconos; al tocarlos aparece su nota. Clic fuera = cerrar.

init offset = 2

transform backpack_slide:
    zoom 0.84
    on show:
        yoffset 700 rotate 4
        easeout 0.35 yoffset 0 rotate 0
    on replace:
        yoffset 0
    on hide:
        easein 0.25 yoffset 800

screen inventory_screen(item=None):
    zorder 100
    modal True
    key "game_menu" action Hide("inventory_screen")

    ## Clic fuera de la mochila: cerrar
    button:
        xfill True yfill True
        background None
        action Hide("inventory_screen")

    fixed at backpack_slide:
        xysize (980, 900) xalign 0.62 yalign 1.0 yoffset 10
        button:
            xysize (980, 900) background None action NullAction()
        add "images/ui/backpack_open.png"

        ## Objetos dentro del forro (3 x 3)
        for idx, iid in enumerate(inventory[:9]):
            $ cx = 300 + (idx % 3) * 190
            $ cy = 370 + (idx // 3) * 160
            imagebutton:
                idle Transform(item_icon(iid), zoom=1.05)
                hover Transform(item_icon(iid), zoom=1.18)
                selected_idle Transform(item_icon(iid), zoom=1.18)
                selected (item == iid)
                pos (cx, cy) anchor (0.5, 0.5)
                action Show("inventory_screen", item=iid)
                tooltip ITEMS[iid]["name"]
        if not inventory:
            text "Vacía" style "mt_hand_title" color "#a0784e" align (0.5, 0.55)

        ## Lo imprescindible para la excursión, cosido en el cuero
        hbox:
            xalign 0.5 ypos 806 spacing 18
            for iid in ESSENTIAL_ITEMS:
                add Transform(item_icon(iid), zoom=0.42, alpha=(1.0 if iid in inventory else 0.28))

        ## Cerrar
        imagebutton:
            idle Transform("images/icons/close.png", zoom=0.55)
            hover Transform("images/icons/close.png", zoom=0.62)
            action Hide("inventory_screen")
            pos (840, 120) anchor (0.5, 0.5)

    ## Nota del objeto elegido
    if item:
        frame at pop_in:
            background paper("paper_note", 30, 24, 30, 30)
            padding (40, 32, 40, 42)
            xpos 90 yalign 0.62 xmaximum 560
            vbox:
                spacing 10
                add Transform(item_icon(item), zoom=1.1)
                text ITEMS[item]["name"] style "mt_ink_title" substitute False
                text ITEMS[item]["desc"] style "mt_hand" size 30 substitute False

    $ tip = GetTooltip()
    if tip:
        text tip style "mt_pin_text" xalign 0.62 yalign 1.0 yoffset -10 substitute False
