## =============================================================================
## Capítulo 6 — «¿Qué harías si…?» (tarjetas de decisión ante riesgos)
## =============================================================================
## Contenido educativo provisional: revisar con el IGP.

init -9 python:

    class WhatIfGame(MiniGame):
        CARDS = [
            ("Empieza a caer ceniza sobre la ciudad.",
             ("Me quedo dentro, cierro ventanas y me cubro nariz y boca.", True),
             ("Salgo a jugar con la ceniza.", False),
             "La ceniza volcánica irrita los ojos y los pulmones. Dentro de casa estás protegido."),
            ("Llueve fuerte y bajan lodo y piedras por la quebrada.",
             ("Me acerco a mirar.", False),
             ("Me alejo de la quebrada hacia un lugar alto.", True),
             "Eso es un lahar: un río de lodo y piedras. Hay que alejarse de los cauces."),
            ("La radio anuncia una alerta del volcán.",
             ("Sigo las indicaciones oficiales.", True),
             ("Creo lo que dicen los rumores del chat.", False),
             "La información oficial viene de quienes vigilan el volcán. Los rumores confunden."),
            ("Preparamos la mochila de emergencia de la casa.",
             ("Juguetes y golosinas.", False),
             ("Agua, linterna, botiquín y documentos.", True),
             "Una mochila de emergencia lleva lo necesario para salir rápido y estar seguros."),
            ("¿Quién vigila al Misti?",
             ("Científicos del IGP, con instrumentos, todos los días.", True),
             ("Nadie: los volcanes no avisan.", False),
             "El Instituto Geofísico del Perú registra sismos, gases y cambios del terreno."),
            ("Hay un simulacro de evacuación en el colegio.",
             ("Me escondo en el baño.", False),
             ("Participo y aprendo la ruta de evacuación.", True),
             "Practicar la ruta hace que, si un día hace falta, sepamos qué hacer sin miedo."),
        ]

        def __init__(self):
            MiniGame.__init__(self)
            self.i = 0
            self.answered = None   # None | True | False
            self.correct = 0

        def answer(self, ok):
            self.answered = ok
            if ok:
                self.correct += 1
            else:
                self.mistakes += 1
            renpy.restart_interaction()

        def next(self):
            self.i += 1
            self.answered = None
            if self.i >= len(self.CARDS):
                return 3 if self.correct == 6 else (2 if self.correct >= 4 else 1)
            renpy.restart_interaction()
            return None


screen mg_whatif(g):
    add Transform("images/bg_misti.png", crop=(1400, 0, 1920, 1080), matrixcolor=TINTS["night"])
    add char_sprite("miguel", zoom=0.62) xpos 230 ypos 1100 anchor (0.5, 1.0)

    $ card = g.CARDS[min(g.i, len(g.CARDS) - 1)]
    frame at pop_in:
        background paper("paper_card", 50, 44, 50, 54)
        padding (60, 50, 60, 60)
        xalign 0.6 yalign 0.55 xsize 1080
        vbox:
            spacing 24
            text ("Tarjeta %d de %d" % (g.i + 1, len(g.CARDS))) style "mt_hand" size 28 color INK_SOFT substitute False
            text card[0] style "mt_hand_title" size 46 substitute False
            for opt in (card[1], card[2]):
                $ chosen_ok = opt[1]
                if g.answered is None:
                    button:
                        background paper("paper_tag", 40, 24, 40, 30)
                        hover_background paper("paper_tag_hover", 40, 24, 40, 30)
                        padding (40, 20, 48, 28)
                        xfill True
                        action Function(g.answer, chosen_ok)
                        text opt[0] style "mt_tag_text" size 30 color INK hover_color "#7a3b1c" substitute False
                else:
                    frame:
                        background paper(("paper_tag_hover" if opt[1] else "paper_tag_locked"), 40, 24, 40, 30)
                        padding (40, 20, 48, 28)
                        xfill True
                        hbox:
                            spacing 16
                            add Transform("images/icons/%s.png" % ("check" if opt[1] else "cross"), zoom=0.34) yalign 0.5
                            text opt[0] style "mt_tag_text" size 30 yalign 0.5 color (INK if opt[1] else "#9a8a74") substitute False
            if g.answered is not None:
                hbox:
                    spacing 18
                    text ("¡Muy bien! " if g.answered else "Casi. ") + card[3] style "mt_hand" size 32 xmaximum 820 substitute False
                    imagebutton:
                        idle Transform("images/icons/arrow_right.png", zoom=0.62)
                        hover Transform("images/icons/arrow_right.png", zoom=0.7)
                        action Function(g.next)
                        yalign 0.5

    use mg_hud(6, "Elige qué harías en cada situación.")
    if mt_autoplay:
        timer 0.05 action Return(3)
