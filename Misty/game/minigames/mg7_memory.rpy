## =============================================================================
## Capítulo 7 — «Parejas de recuerdos» (memoria)
## =============================================================================

init -9 python:

    class MemoryGame(MiniGame):
        FACES = [("plaza", "bg_plaza", 960), ("catalina", "bg_santa_catalina", 1400),
                 ("sachaca", "bg_sachaca", 300), ("sabandia", "bg_sabandia", 1000),
                 ("misti", "bg_misti", 1300), ("casa", "bg_casa", 1700)]

        def __init__(self):
            MiniGame.__init__(self)
            import random
            cards = [f for f in self.FACES for _k in (0, 1)]
            random.Random(11).shuffle(cards)
            self.cards = cards
            self.open = []
            self.matched = set()
            self.moves = 0
            self.pending = False

        def flip(self, i):
            if self.pending or i in self.open or self.cards[i][0] in self.matched:
                return None
            self.open.append(i)
            if len(self.open) == 2:
                self.moves += 1
                a, b = self.open
                if self.cards[a][0] == self.cards[b][0]:
                    self.matched.add(self.cards[a][0])
                    self.open = []
                    if len(self.matched) == len(self.FACES):
                        return 3 if self.moves <= 9 else (2 if self.moves <= 14 else 1)
                else:
                    self.pending = True
            renpy.restart_interaction()
            return None

        def hide(self):
            self.open = []
            self.pending = False
            renpy.restart_interaction()


screen mg_memory(g):
    add Transform("images/bg_sachaca.png", crop=(1500, 0, 1920, 1080), matrixcolor=TINTS["afternoon"])
    grid 6 2:
        xalign 0.5 yalign 0.62 spacing 26
        for i, (fid, bg, x0) in enumerate(g.cards):
            $ up = (i in g.open) or (fid in g.matched)
            button:
                xysize (230, 290)
                background None
                action Function(g.flip, i)
                at icon_hover
                if up:
                    fixed:
                        add Transform("images/ui/polaroid.png", size=(230, 290))
                        add place_thumb(bg, 176, 156, x0) xpos 27 ypos 27
                        if fid in g.matched:
                            add Transform("images/icons/check.png", zoom=0.32) xalign 0.92 yalign 0.95
                else:
                    add "images/ui/card_back.png"
    if g.pending:
        timer 0.9 action Function(g.hide)
    frame:
        background paper("paper_note", 30, 24, 30, 30)
        padding (30, 18, 34, 26)
        xalign 1.0 xoffset -150 ypos 66
        text ("Intentos: %d" % g.moves) style "mt_hand" size 32 substitute False

    use mg_hud(7, "Encuentra las parejas de recuerdos.")
    if mt_autoplay:
        timer 0.05 action Return(3)
