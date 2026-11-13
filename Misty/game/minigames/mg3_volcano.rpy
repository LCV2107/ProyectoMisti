## =============================================================================
## Capítulo 3 — «Arma el volcán» (arrastrar etiquetas a un corte del volcán)
## =============================================================================

init -9 python:

    class VolcanoGame(MiniGame):
        ## Posiciones en images/ui/volcano_section.png (1300x900); se dibuja a escala 0.8 en (60, 170)
        SCALE, OX, OY = 0.8, 60, 170
        PARTS = [
            {"id": "fumarola", "name": "Fumarola", "at": (760, 60),
             "say": "Las fumarolas son salidas de gas y vapor. El Misti tiene varias en su cráter."},
            {"id": "crater", "name": "Cráter", "at": (650, 200),
             "say": "El cráter es la abertura de la cima, por donde sale el material."},
            {"id": "cono", "name": "Cono", "at": (250, 470),
             "say": "El cono se forma con capas de lava y ceniza de erupciones pasadas."},
            {"id": "chimenea", "name": "Chimenea", "at": (650, 470),
             "say": "Por la chimenea sube el magma desde las profundidades hasta el cráter."},
            {"id": "camara", "name": "Cámara magmática", "at": (650, 770),
             "say": "En la cámara magmática se acumula la roca fundida, muy abajo."},
        ]
        TAG_W, TAG_H = 300, 76

        def __init__(self):
            MiniGame.__init__(self)
            self.placed = set()

        def target_pos(self, pid):
            p = [q for q in self.PARTS if q["id"] == pid][0]
            x, y = p["at"]
            return (int(self.OX + x * self.SCALE - self.TAG_W / 2), int(self.OY + y * self.SCALE - self.TAG_H / 2))

        def home(self, pid):
            i = [q["id"] for q in self.PARTS].index(pid)
            return (1400, 220 + i * 120)

        def dropped(self, drags, drop):
            d = drags[0]
            pid = d.drag_name
            if drop is not None and drop.drag_name == "slot_" + pid:
                tx, ty = self.target_pos(pid)
                d.snap(tx, ty, 0.15)
                self.placed.add(pid)
                self.say([q for q in self.PARTS if q["id"] == pid][0]["say"], "agustin")
                if len(self.placed) == len(self.PARTS):
                    return self.stars()
                return None
            hx, hy = self.home(pid)
            d.snap(hx, hy, 0.2)
            if drop is not None:
                self.miss("Casi. Piensa por dónde pasa el magma, de abajo hacia arriba.", "agustin")
            return None


screen mg_volcano(g):
    add Transform("images/bg_casa.png", crop=(1240, 0, 1920, 1080), matrixcolor=TINTS["afternoon"])
    add Transform("images/ui/volcano_section.png", zoom=g.SCALE) xpos g.OX ypos g.OY

    draggroup:
        for p in g.PARTS:
            $ tx, ty = g.target_pos(p["id"])
            drag:
                drag_name ("slot_" + p["id"])
                draggable False
                droppable True
                xpos tx ypos ty
                if p["id"] in g.placed:
                    null width g.TAG_W height g.TAG_H
                else:
                    frame:
                        xysize (g.TAG_W, g.TAG_H)
                        background Frame(Solid("#fbf5e6b0"), 0, 0)
                        text "?" font mm.font_title size 40 color INK_SOFT align (0.5, 0.5)

        for p in g.PARTS:
            $ hx, hy = g.target_pos(p["id"]) if p["id"] in g.placed else g.home(p["id"])
            drag:
                drag_name p["id"]
                droppable False
                draggable (p["id"] not in g.placed)
                dragged g.dropped
                xpos hx ypos hy
                frame:
                    xysize (g.TAG_W, g.TAG_H)
                    background paper(("paper_tag_hover" if p["id"] in g.placed else "paper_tag"), 30, 20, 30, 24)
                    text p["name"] style "mt_ink_title" size (28 if len(p["name"]) < 12 else 21) align (0.5, 0.45) substitute False

    use mg_hud(3, "Arrastra cada nombre a su parte del volcán.", g.msg, g.who)
    if mt_autoplay:
        timer 0.05 action Return(3)
