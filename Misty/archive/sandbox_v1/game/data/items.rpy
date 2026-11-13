## =============================================================================
## data/items.rpy — Objetos de la mochila
## =============================================================================

init -18 python:

    ITEMS = {
        "agua":    {"name": "Agua", "desc": "Botella reutilizable. En altura hay que hidratarse a menudo."},
        "comida":  {"name": "Comida ligera", "desc": "Frutas secas, pan y algo dulce para recuperar energía."},
        "abrigo":  {"name": "Abrigo", "desc": "Casaca cortaviento. En la montaña el frío llega de golpe."},
        "gorro":   {"name": "Gorro", "desc": "Protege del sol fuerte de la altura y del frío."},
        "camara":  {"name": "Cámara", "desc": "La vieja cámara de Jair. Sirve para guardar recuerdos sin llevarse nada del lugar."},
        "mapa":    {"name": "Mapa de la zona", "desc": "Muestra la ciudad, el valle y los volcanes cercanos."},
        "brujula": {"name": "Brújula", "desc": "Regalo de Agustín. Desde la ciudad, el Misti queda hacia el noreste."},
    }

    ## Lo imprescindible para la excursión. Agustín garantiza que nadie salga sin ello.
    ESSENTIAL_ITEMS = ("agua", "comida", "abrigo", "gorro")
