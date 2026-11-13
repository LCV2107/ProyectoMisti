## =============================================================================
## data/chapters.rpy — Los 7 capítulos (fuente única de verdad)
## =============================================================================
##
## Cada capítulo = escena breve + minijuego + página del diario.
## origin: "original" (acontecimiento del cuento) / "verificar" (confirmar con el texto).

init -16 python:

    CHAPTERS = [
        {"n": 1, "title": "Llegada", "game": "Encuentra a papá", "label": "ch1",
         "origin": "original", "memory": "llegada", "knowledge": [],
         "summary": "Miguel llega de Huaraz y busca a su papá en el terminal."},
        {"n": 2, "title": "La Ciudad Blanca", "game": "Postales al mapa", "label": "ch2",
         "origin": "original", "memory": "ciudad",
         "knowledge": ["uso_sillar", "patrimonio_arequipa", "volcanes_arequipa"],
         "summary": "Valentina y Jair le enseñan Arequipa."},
        {"n": 3, "title": "¿Qué es un volcán?", "game": "Arma el volcán", "label": "ch3",
         "origin": "original", "memory": "leccion",
         "knowledge": ["que_es_volcan", "partes_volcan", "historia_misti"],
         "summary": "Agustín explica cómo es el Misti por dentro."},
        {"n": 4, "title": "Preparación", "game": "Prepara la mochila", "label": "ch4",
         "origin": "original", "memory": "mochila", "knowledge": ["condiciones_altura"],
         "summary": "La noche antes de la excursión hay que preparar la mochila."},
        {"n": 5, "title": "Excursión al Misti", "game": "Sendero seguro", "label": "ch5",
         "origin": "original", "memory": "excursion", "knowledge": ["cuidado_entorno"],
         "summary": "A las 6:00 a. m. comienza la subida hasta un punto seguro."},
        {"n": 6, "title": "El Señor Misti", "game": "¿Qué harías si…?", "label": "ch6",
         "origin": "original", "memory": "sueno",
         "knowledge": ["riesgos_volcanicos", "monitoreo_volcanico"],
         "summary": "En un sueño, el volcán conversa con Miguel."},
        {"n": 7, "title": "Despedida", "game": "Parejas de recuerdos", "label": "ch7",
         "origin": "original", "memory": "despedida", "knowledge": [],
         "summary": "Es hora de volver a Huaraz con el diario lleno."},
    ]

    ## Recuerdos (polaroids): id -> (título, fondo, recorte x, tinte)
    MEMORIES = {
        "llegada":   ("Llegada a Arequipa", "bg_terminal", 0, "day"),
        "ciudad":    ("La Ciudad Blanca", "bg_plaza", 960, "day"),
        "leccion":   ("La lección de papá", "bg_casa", 900, "afternoon"),
        "mochila":   ("La mochila lista", "bg_casa", 1700, "night"),
        "excursion": ("En las faldas del Misti", "bg_misti", 1300, "day"),
        "sueno":     ("Conversación con el Señor Misti", "bg_misti", 1600, "night"),
        "despedida": ("Hasta pronto, Arequipa", "bg_sachaca", 1500, "afternoon"),
    }

    ## Posición de las chinchetas en images/map.png (1920x1080)
    MAP_POS = {"plaza": (960, 600), "santa_catalina": (780, 440),
               "sachaca": (520, 770), "sabandia": (1430, 820)}
