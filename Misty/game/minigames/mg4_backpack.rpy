## =============================================================================
## Capítulo 4 — «Prepara la mochila» (arrastrar lo necesario)
## =============================================================================

init -9 python:

    class BackpackGame(MiniGame):
        ITEMS = [
            ("agua", True, None), ("sandalias", False, "En el cerro hacen falta zapatillas, no sandalias."),
            ("comida", True, None), ("consola", False, "Mañana toca mirar el paisaje, no la pantalla."),
            ("abrigo", True, None), ("paraguas", False, "Para el frío y el viento sirve más el abrigo."),
            ("gorro", True, None), ("pelota", False, "No vamos a jugar fútbol en la montaña."),
            ("mapa", True, None), ("helado", False, "Se derretiría en el camino. Mejor fruta o pan."),
        ]
        NAMES = {"agua": "Agua", "comida": "Comida", "abrigo": "Abrigo", "gorro": "Gorro", "mapa": "Mapa",
                 "sandalias": "Sandalias", "consola": "Consola", "paraguas": "Paraguas",
                 "pelota": "Pelota", "helado": "Helado"}
        BAG = (1180, 300)   # posición del dibujo de la mochila (escala 0.7)

        def __init__(self):
            MiniGame.__init__(self)
            self.packed = []

        def home(self, iid):
            i = [x[0] for x in self.ITEMS].index(iid)
            return (125 + (i % 5) * 190, 460 + (i // 5) * 170)

        def slot(self, iid):
            k = self.packed.index(iid)
            return (self.BAG[0] + 170 + (k % 3) * 140, self.BAG[1] + 220 + (k // 3) * 140)

        def useful_left(self):
            return [x[0] for x in self.ITEMS if x[1] and x[0] not in self.packed]

        def dropped(self, drags, drop):
            d = drags[0]
            iid = d.drag_name
            item = [x for x in self.ITEMS if x[0] == iid][0]
            if drop is not None and drop.drag_name == "bag":
                if item[1]:
                    self.packed.append(iid)
                    sx, sy = self.slot(iid)
                    d.snap(sx, sy, 0.15)
                    left = self.useful_left()
                    if not left:
                        return self.stars()
                    self.say("¡Bien! Faltan %d cosas importantes." % len(left), "agustin")
                    return None
                hx, hy = self.home(iid)
                d.snap(hx, hy, 0.25)
                self.miss(item[2], "agustin")
                return None
            hx, hy = self.home(iid)
            d.snap(hx, hy, 0.2)
            return None


screen mg_backpack(g):
    add Transform("images/bg_casa.png", crop=(1240, 0, 1920, 1080), matrixcolor=TINTS["night"])
    ## Bandeja de papel donde están las cosas sueltas
    frame:
        xpos 70 ypos 400 xysize (1010, 420)
        background paper("paper_card", 40, 40, 40, 40)

    draggroup:
        drag:
            drag_name "bag"
            draggable False
            droppable True
            xpos g.BAG[0] ypos g.BAG[1]
            add Transform("images/ui/backpack_open.png", zoom=0.7)

        for (iid, useful, why) in g.ITEMS:
            $ hx, hy = g.slot(iid) if iid in g.packed else g.home(iid)
            drag:
                drag_name iid
                droppable False
                draggable (iid not in g.packed)
                dragged g.dropped
                xpos hx ypos hy
                vbox:
                    add Transform(item_icon(iid), zoom=(0.9 if iid in g.packed else 1.05))
                    if iid not in g.packed:
                        text g.NAMES[iid] style "mt_hand" size 28 color INK xalign 0.5

    use mg_hud(4, "Mete en la mochila solo lo que sirve para el volcán.", g.msg, g.who)
    if mt_autoplay:
        timer 0.05 action Return(3)
