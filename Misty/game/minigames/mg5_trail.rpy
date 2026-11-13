## =============================================================================
## Capítulo 5 — «Sendero seguro» (recoger basura sin tocar la naturaleza)
## =============================================================================

init -9 python:

    class TrailGame(MiniGame):
        THINGS = [
            ("t1", "trash_botella", 260, 900), ("t2", "trash_envoltura", 610, 980),
            ("t3", "trash_lata", 980, 920), ("t4", "trash_botella", 1330, 1000),
            ("t5", "trash_envoltura", 1620, 905), ("t6", "trash_lata", 450, 1030),
            ("n1", "nature_planta", 820, 1010), ("n2", "nature_piedra", 1150, 960),
            ("n3", "nature_planta", 1480, 940), ("n4", "nature_piedra", 140, 1000),
        ]
        NATURE_MSG = ("Las plantas y las piedras se quedan en su lugar.",
                      "¡Esa es parte de la montaña! Solo recogemos basura.",
                      "Recuerda: no nos llevamos nada del volcán.")

        def __init__(self):
            MiniGame.__init__(self)
            self.picked = set()

        def trash_left(self):
            return [t for t in self.THINGS if t[0].startswith("t") and t[0] not in self.picked]

        def pick(self, tid):
            self.picked.add(tid)
            left = len(self.trash_left())
            if left == 0:
                return self.stars()
            self.say("¡Bien! Quedan %d." % left, "valentina")
            return None

        def touch_nature(self):
            self.miss(self.NATURE_MSG[min(self.mistakes, len(self.NATURE_MSG) - 1)], "agustin")


screen mg_trail(g):
    add Transform("images/bg_misti.png", crop=(1000, 0, 1920, 1080))
    for (tid, img, x, y) in g.THINGS:
        if tid not in g.picked:
            imagebutton:
                idle Transform("images/icons/%s.png" % img, zoom=0.75)
                hover Transform("images/icons/%s.png" % img, zoom=0.85)
                xpos x ypos y anchor (0.5, 0.5)
                focus_mask True
                action (Function(g.pick, tid) if tid.startswith("t") else Function(g.touch_nature))

    frame:
        background paper("paper_note", 30, 24, 30, 30)
        padding (30, 18, 34, 26)
        xalign 1.0 xoffset -150 ypos 66
        text ("Basura: %d / 6" % (6 - len(g.trash_left()))) style "mt_hand" size 32 substitute False

    use mg_hud(5, "Recoge la basura del sendero. ¡La naturaleza se queda!", g.msg, g.who)
    if mt_autoplay:
        timer 0.05 action Return(3)
