## =============================================================================
## data/scenes.rpy — Composición visual: mapa y panorámicas
## =============================================================================
##
## Solo presentación: dónde va cada marcador del mapa, cada zona clicable
## (hotspot) de una panorámica, cada personaje y cada transeúnte. La lógica
## (qué actividad hay, cuándo, con qué requisitos) sigue en event_catalog.rpy:
## allí cada evento indica en qué hotspot aparece con hotspot=...
##
## Coordenadas de las panorámicas: imagen de 3840x1080 (images/bg_<lugar>.png).
## Coordenadas del mapa: 1920x1080 (images/map.png).
## Personajes: siluetas Placeholder de Ren'Py (referencia provisional).

init -12 python:

    PANO_W = 3840

    MAP_POS = {
        "casa": (1010, 600), "plaza": (900, 540), "santa_catalina": (860, 455),
        "tienda": (1110, 520), "picanteria": (760, 655), "sachaca": (520, 770),
        "sabandia": (1430, 820),
    }

    ## Silueta y color de cada personaje principal.
    CHAR_SPRITES = {
        "miguel":    {"base": "boy",  "tint": "#34466e", "zoom": 0.52},
        "agustin":   {"base": "boy",  "tint": "#7a4a26", "zoom": 0.62},
        "valentina": {"base": "girl", "tint": "#5e3f94", "zoom": 0.52},
        "jair":      {"base": "boy",  "tint": "#24705a", "zoom": 0.50},
    }

    ## kind: "object" (zona clicable). Si no tiene eventos, muestra "flavor".
    SCENES = {
        "casa": {
            "initial": 0.45,
            "objects": [
                {"id": "ventana", "label": "Ventana", "x": 3050, "y": 440, "w": 900, "h": 540},
                {"id": "mesa", "label": "Mesa del comedor", "x": 1920, "y": 760, "w": 700, "h": 220},
                {"id": "escalera", "label": "Escalera a la azotea", "x": 1000, "y": 520, "w": 520, "h": 560},
                {"id": "estanteria", "label": "Estantería", "x": 1450, "y": 510, "w": 300, "h": 420,
                 "flavor": "Libros de historia, mapas viejos y una foto de Miguel de pequeño en Huaraz."},
                {"id": "puerta", "label": "Puerta", "x": 430, "y": 620, "w": 340, "h": 400,
                 "flavor": "La puerta da a la calle. Desde aquí se llega caminando a la plaza."},
            ],
            "people_pos": {"agustin": (2380, 1075), "valentina": (1620, 1075), "jair": (2700, 1075)},
            "ambient": [],
        },
        "plaza": {
            "initial": 0.5,
            "objects": [
                {"id": "portales", "label": "Portales", "x": 500, "y": 690, "w": 1000, "h": 340},
                {"id": "catedral", "label": "Catedral", "x": 2000, "y": 560, "w": 900, "h": 460},
                {"id": "fuente", "label": "Fuente", "x": 1950, "y": 900, "w": 480, "h": 200,
                 "flavor": "El agua de la fuente brilla al sol. Unas palomas se acercan a beber."},
            ],
            "people_pos": {"valentina": (1480, 1075), "jair": (2640, 1075)},
            "ambient": [
                {"base": "girl", "x": 780, "y": 1060, "zoom": 0.44, "name": "Turista",
                 "line": "«¡Qué blanca es la ciudad! Parece hecha de nubes.»"},
                {"base": "boy", "x": 3360, "y": 1060, "zoom": 0.46, "name": "Heladero",
                 "line": "«¿Un queso helado, joven? Es el postre de Arequipa.»"},
                {"base": "girl", "x": 2280, "y": 975, "zoom": 0.30, "name": "Señora",
                 "line": "La señora pasea con su nieto y le señala el volcán."},
            ],
        },
        "santa_catalina": {
            "initial": 0.45,
            "objects": [
                {"id": "patio", "label": "Patio interior", "x": 2160, "y": 640, "w": 560, "h": 480},
                {"id": "cartel", "label": "Cartel informativo", "x": 990, "y": 640, "w": 240, "h": 330},
                {"id": "muros", "label": "Muros de colores", "x": 320, "y": 560, "w": 560, "h": 420,
                 "flavor": "Rojo intenso y azul añil. Los colores resaltan sobre el sillar."},
            ],
            "people_pos": {"valentina": (2720, 1075)},
            "ambient": [
                {"base": "girl", "x": 1420, "y": 1060, "zoom": 0.45, "name": "Guía",
                 "line": "La guía explica a un grupo la historia del monasterio."},
            ],
        },
        "sachaca": {
            "initial": 0.35,
            "objects": [
                {"id": "torre", "label": "Torre del mirador", "x": 1060, "y": 540, "w": 480, "h": 700},
                {"id": "panel", "label": "Panel de los volcanes", "x": 2220, "y": 800, "w": 300, "h": 220},
                {"id": "baranda", "label": "Baranda", "x": 3300, "y": 960, "w": 700, "h": 150,
                 "flavor": "Desde la baranda se ven los sembríos, los sauces y la ciudad a lo lejos."},
            ],
            "people_pos": {"jair": (1680, 1075)},
            "ambient": [
                {"base": "boy", "x": 2920, "y": 1060, "zoom": 0.46, "name": "Señor mayor",
                 "line": "«Hoy está despejado. Buen día para ver al Misti.»"},
            ],
        },
        "tienda": {
            "initial": 0.3,
            "objects": [
                {"id": "frutas", "label": "Puesto de frutas", "x": 820, "y": 640, "w": 1100, "h": 440},
                {"id": "ropa", "label": "Puesto de ropa de abrigo", "x": 2070, "y": 600, "w": 1060, "h": 500},
                {"id": "quiosco", "label": "Quiosco", "x": 3160, "y": 600, "w": 760, "h": 520},
            ],
            "people_pos": {},
            "ambient": [
                {"base": "girl", "x": 1250, "y": 1075, "zoom": 0.48, "name": "Vendedora",
                 "line": "«¡Casero, lleve fruta fresquita para el camino!»"},
                {"base": "boy", "x": 2480, "y": 1075, "zoom": 0.48, "name": "Vendedor",
                 "line": "«Para la montaña, casaca y gorro. El sol de altura no perdona.»"},
                {"base": "boy", "x": 3620, "y": 1075, "zoom": 0.45, "name": "Quiosquero",
                 "line": "El quiosquero ordena los periódicos del día."},
            ],
        },
        "sabandia": {
            "initial": 0.4,
            "objects": [
                {"id": "molino", "label": "Molino de piedra", "x": 1950, "y": 600, "w": 900, "h": 520},
                {"id": "acequia", "label": "Acequia", "x": 2900, "y": 985, "w": 1200, "h": 110,
                 "flavor": "El agua baja fría desde las alturas y se reparte entre los andenes."},
            ],
            "people_pos": {},
            "ambient": [
                {"base": "boy", "x": 3320, "y": 1040, "zoom": 0.45, "name": "Campesino",
                 "line": "«Esta agua riega toda la campiña. Hay que cuidarla.»"},
            ],
        },
        "picanteria": {
            "initial": 0.35,
            "objects": [
                {"id": "mesa", "label": "Mesa junto a la pizarra", "x": 900, "y": 740, "w": 1400, "h": 200},
                {"id": "mesa_larga", "label": "Mesa larga", "x": 3050, "y": 740, "w": 1300, "h": 200},
                {"id": "cocina", "label": "Cocina a leña", "x": 1980, "y": 580, "w": 520, "h": 480,
                 "flavor": "Huele a leña y a ají. Las ollas de barro hierven despacio."},
            ],
            "people_pos": {"agustin": (1500, 1075)},
            "ambient": [
                {"base": "girl", "x": 2320, "y": 1075, "zoom": 0.48, "name": "Cocinera",
                 "line": "«Siéntense nomás. Hoy el chupe está buenazo.»"},
                {"base": "boy", "x": 560, "y": 1075, "zoom": 0.46, "name": "Comensal",
                 "line": "Una familia comparte platos y se ríe en voz alta."},
                {"base": "girl", "x": 3560, "y": 1075, "zoom": 0.46, "name": "Comensal",
                 "line": "«El rocoto relleno de aquí es el mejor de la ciudad.»"},
            ],
        },
    }
