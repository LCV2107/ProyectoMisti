## =============================================================================
## Capítulo 2 — «Postales al mapa» (arrastrar y soltar)
## =============================================================================

init -9 python:

    class PostcardGame(MiniGame):
        CARDS = [
            {"id": "plaza", "name": "Plaza de Armas", "bg": "bg_plaza", "x0": 960,
             "hint": "El corazón de la ciudad"},
            {"id": "santa_catalina", "name": "Santa Catalina", "bg": "bg_santa_catalina", "x0": 1400,
             "hint": "Una ciudad dentro de la ciudad"},
            {"id": "sachaca", "name": "Mirador de Sachaca", "bg": "bg_sachaca", "x0": 300,
             "hint": "Torre con vista a los volcanes"},
            {"id": "sabandia", "name": "Molino de Sabandía", "bg": "bg_sabandia", "x0": 1000,
             "hint": "Un molino entre andenes"},
        ]
        CARD_W, CARD_H = 250, 210

        def __init__(self):
            MiniGame.__init__(self)
            self.placed = set()
            self.home = {}
            for i, c in enumerate(self.CARDS):
                self.home[c["id"]] = (1560, 170 + i * 220)

        def target_pos(self, cid):
            mx, my = MAP_POS[cid]
            return (mx - self.CARD_W // 2, my - self.CARD_H - 40)

        def dropped(self, drags, drop):
            d = drags[0]
            cid = d.drag_name
            if drop is not None and drop.drag_name == "pin_" + cid:
                tx, ty = self.target_pos(cid)
                d.snap(tx, ty, 0.15)
                d.draggable = False
                self.placed.add(cid)
                card = [c for c in self.CARDS if c["id"] == cid][0]
                self.say("¡Sí! %s: %s." % (card["name"], card["hint"].lower()), "valentina")
                if len(self.placed) == len(self.CARDS):
                    return self.stars()
                return None
            hx, hy = self.home[cid]
            d.snap(hx, hy, 0.2)
            if drop is not None:
                self.miss("Mmm, ese no es su lugar. Lee la pista de la chincheta.", "jair")
            return None


screen mg_postcards(g):
    add Transform("images/map.png", matrixcolor=TINTS["day"])

    draggroup:
        ## Chinchetas destino con su pista
        for cid, (mx, my) in MAP_POS.items():
            drag:
                drag_name ("pin_" + cid)
                draggable False
                droppable True
                xpos (mx - 110) ypos (my - 150)
                fixed:
                    xysize (220, 190)
                    add Transform("images/icons/pin.png", size=(70, 70)) xalign 0.5 ypos 110
                    frame:
                        background paper("paper_tag", 30, 20, 30, 24)
                        padding (22, 10, 24, 16)
                        xalign 0.5 ypos 40
                        text [c["hint"] for c in g.CARDS if c["id"] == cid][0] style "mt_hand" size 22 substitute False

        ## Postales
        for c in g.CARDS:
            $ hx, hy = g.target_pos(c["id"]) if c["id"] in g.placed else g.home[c["id"]]
            drag:
                drag_name c["id"]
                droppable False
                draggable (c["id"] not in g.placed)
                dragged g.dropped
                xpos hx ypos hy
                frame:
                    background Solid("#fdfbf5")
                    padding (10, 10, 10, 10)
                    vbox:
                        spacing 4
                        add place_thumb(c["bg"], 230, 150, c["x0"])
                        text c["name"] style "mt_hand" size 26 xalign 0.5 substitute False

    use mg_hud(2, "Arrastra cada postal a la chincheta de su pista.", g.msg, g.who)
    if mt_autoplay:
        timer 0.05 action Return(3)
