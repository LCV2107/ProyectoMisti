## =============================================================================
## Capítulo 1 — «Encuentra a papá» (búsqueda en escena)
## =============================================================================
## Agustín espera entre la gente del terminal con un cartel que dice MIGUEL.

init -9 python:

    class FindDadGame(MiniGame):
        HINTS = ("Papá dijo que llevaría un cartel.",
                 "Busca un cartel con tu nombre.",
                 "Está esperando cerca de los buses.")

        def __init__(self):
            MiniGame.__init__(self)
            import random
            rnd = random.Random(7)
            self.crowd = []
            shades = ("#5a575e", "#625e66", "#6a6670", "#56535a", "#6e6a72")
            for i in range(9):      # fila del fondo
                x = 140 + i * 205 + rnd.randint(-30, 30)
                if abs(x - 1270) < 120:
                    continue
                self.crowd.append({"x": x, "y": 830, "base": rnd.choice(("boy", "girl")),
                                   "zoom": rnd.uniform(0.32, 0.36), "shade": rnd.choice(shades)})
            for i in range(8):      # fila de delante
                x = 220 + i * 215 + rnd.randint(-30, 30)
                self.crowd.append({"x": x, "y": 1075, "base": rnd.choice(("boy", "girl")),
                                   "zoom": rnd.uniform(0.40, 0.45), "shade": rnd.choice(shades)})
            self.dad = {"x": 1270, "y": 840, "zoom": 0.37}

        def miss_click(self):
            self.miss(self.HINTS[min(self.mistakes, len(self.HINTS) - 1)], "miguel")

        def win(self):
            return self.stars()


screen mg_find_dad(g):
    add "images/bg_terminal.png"

    $ d = g.dad
    ## Fila del fondo (Agustín está entre ellos)
    for p in g.crowd:
        if p["y"] < 900:
            imagebutton:
                idle crowd_sprite(p["base"], p["zoom"], p["shade"])
                hover crowd_sprite(p["base"], p["zoom"], p["shade"], True)
                xpos p["x"] ypos p["y"] anchor (0.5, 1.0)
                focus_mask True
                action Function(g.miss_click)
    imagebutton:
        idle crowd_sprite("boy", d["zoom"], "#625e66")
        hover crowd_sprite("boy", d["zoom"], "#625e66", True)
        xpos d["x"] ypos d["y"] anchor (0.5, 1.0)
        focus_mask True
        action Function(g.win)
    ## Fila de delante
    for p in g.crowd:
        if p["y"] >= 900:
            imagebutton:
                idle crowd_sprite(p["base"], p["zoom"], p["shade"])
                hover crowd_sprite(p["base"], p["zoom"], p["shade"], True)
                xpos p["x"] ypos p["y"] anchor (0.5, 1.0)
                focus_mask True
                action Function(g.miss_click)
    ## El cartel, en alto por encima de las cabezas (también se puede tocar)
    imagebutton:
        idle Transform("images/ui/sign_miguel.png", zoom=0.55, rotate=-4)
        hover Transform("images/ui/sign_miguel.png", zoom=0.6, rotate=-4)
        xpos d["x"] + 40 ypos (d["y"] - int(1080 * d["zoom"]) - 10) anchor (0.5, 0.5)
        action Function(g.win)

    use mg_hud(1, "Haz clic en papá entre la gente.", g.msg, g.who)
    if mt_autoplay:
        timer 0.05 action Return(3)
