## =============================================================================
## data/characters.rpy — Personajes y notas del diario sobre ellos
## =============================================================================
##
## Roles según la instrucción del proyecto (verificar detalles con el cuento):
##   Miguel      protagonista; viene de Huaraz a visitar a su padre.
##   Agustín     padre de Miguel; vive en Arequipa y organiza la excursión.
##   Valentina   amiga de Miguel en Arequipa.
##   Jair        amigo de Miguel en Arequipa.
##   Señor Misti el volcán, que conversa con Miguel en un sueño.

## callback=speaker_callback muestra la silueta de quien habla (ver abajo).
define m = Character("Miguel", callback=speaker_callback, cb_speaker="miguel")
define a = Character("Agustín", callback=speaker_callback, cb_speaker="agustin")
define v = Character("Valentina", callback=speaker_callback, cb_speaker="valentina")
define j = Character("Jair", callback=speaker_callback, cb_speaker="jair")
define sm = Character("Señor Misti", what_italic=True, what_color="#7a3a1a")
define mth = Character(None, what_italic=True, what_color="#6a5644")   # pensamientos de Miguel

init -18 python:

    ## Posición horizontal de cada personaje en los diálogos.
    SPEAKER_POS = {"miguel": 0.17, "jair": 0.40, "valentina": 0.62, "agustin": 0.84}
    SPEAKER_ZOOM = 0.88

    def speaker_callback(event, interact=True, speaker=None, **kwargs):
        """
        Al empezar una línea de diálogo, muestra (o ilumina) la silueta de quien
        habla y atenúa a los demás presentes. Solo presentación: no toca el estado
        de la partida. Las escenas nuevas (show_place_background) la limpian.
        """
        if event != "begin" or speaker is None:
            return
        if getattr(renpy.store, "mt_autoplay", None):
            return
        for w, x in SPEAKER_POS.items():
            tag = "sp_" + w
            if w == speaker or renpy.showing(tag):
                z = SPEAKER_ZOOM * CHAR_SPRITES[w]["zoom"] / 0.54
                renpy.show(tag, what=char_sprite(w, dim=(w != speaker), zoom=z),
                           at_list=[Transform(xpos=x, xanchor=0.5, ypos=1.12, yanchor=1.0)])

    ## Silueta de referencia (Placeholder de Ren'Py) y color de cada personaje.
    CHAR_SPRITES = {
        "miguel":    {"base": "boy",  "tint": "#34466e", "zoom": 0.52},
        "agustin":   {"base": "boy",  "tint": "#7a4a26", "zoom": 0.62},
        "valentina": {"base": "girl", "tint": "#5e3f94", "zoom": 0.52},
        "jair":      {"base": "boy",  "tint": "#24705a", "zoom": 0.50},
    }

    CHAR_NAMES = {"miguel": "Miguel", "agustin": "Agustín", "valentina": "Valentina",
                  "jair": "Jair", "misti": "Señor Misti"}

    ## Personajes que aparecen en la pestaña "Personajes" del diario.
    JOURNAL_CHARACTERS = ("miguel", "agustin", "valentina", "jair", "misti")

    ## Notas desbloqueables: id -> (personaje, texto). Texto provisional.
    CHAR_NOTES = {
        "miguel_1":    ("miguel", "Vengo de Huaraz a pasar unos días con mi papá. Es mi primera vez en Arequipa."),
        "agustin_1":   ("agustin", "Mi papá vive en Arequipa. Me esperaba en el terminal con una sonrisa enorme."),
        "agustin_2":   ("agustin", "Le encanta caminar por la ciudad y conoce la historia de casi cada calle."),
        "agustin_3":   ("agustin", "Extraña Huaraz más de lo que dice. Me pidió que le cuente todo de la familia."),
        "agustin_4":   ("agustin", "Me dijo que la mejor forma de cuidar a alguien es explicarle bien los riesgos, no asustarlo."),
        "valentina_1": ("valentina", "Valentina habla rápido, pregunta todo y siempre lleva un cuaderno de dibujo."),
        "valentina_2": ("valentina", "Dibuja los edificios de sillar. Dice que cada piedra cuenta una historia del volcán."),
        "valentina_3": ("valentina", "Me mostró su cuaderno secreto: está lleno de dibujos del Misti en distintas horas del día."),
        "jair_1":      ("jair", "Jair es más callado. Le gusta la fotografía y conoce los mejores miradores."),
        "jair_2":      ("jair", "Desde el mirador me enseñó a reconocer los volcanes que rodean la ciudad."),
        "jair_3":      ("jair", "Me confesó que de pequeño le daba miedo el Misti. Ahora quiere entenderlo."),
        "misti_1":     ("misti", "En mi sueño, el volcán tenía voz. No era un monstruo: era un vecino muy antiguo."),
    }
