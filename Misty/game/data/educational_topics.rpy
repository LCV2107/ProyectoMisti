## =============================================================================
## data/educational_topics.rpy — Conocimientos desbloqueables
## =============================================================================
##
## CONTENIDO CIENTÍFICO PROVISIONAL. Redactado de forma general para el
## prototipo; debe revisarse y actualizarse con fuentes oficiales (Instituto
## Geofísico del Perú — Observatorio Vulcanológico del Sur) antes de publicar.
## Cada tema guarda un campo "review" para seguir ese proceso.

init -18 python:

    KNOWLEDGE = {
        "que_es_volcan": {
            "title": "Qué es un volcán",
            "text": "Un volcán es un lugar de la corteza terrestre por donde sale material del "
                    "interior de la Tierra: magma (roca fundida), gases y ceniza. Cuando el magma "
                    "sale a la superficie se llama lava.",
            "review": "pendiente"},
        "partes_volcan": {
            "title": "Partes de un volcán",
            "text": "Debajo está la cámara magmática, donde se acumula el magma. Por la chimenea "
                    "sube hasta el cráter, en la cima. El cono se forma con capas de lava y ceniza "
                    "de erupciones pasadas. Las fumarolas son salidas de gas y vapor.",
            "review": "pendiente"},
        "historia_misti": {
            "title": "Historia del Misti",
            "text": "El Misti es un estratovolcán de casi 5 800 metros de altura, vecino de la "
                    "ciudad de Arequipa. Su última erupción importante ocurrió hace unos 550 años, "
                    "en el siglo XV, y cubrió de ceniza la zona. Hoy presenta actividad fumarólica "
                    "y se considera un volcán activo.",
            "review": "pendiente — confirmar cifras con el IGP"},
        "riesgos_volcanicos": {
            "title": "Riesgos volcánicos",
            "text": "Una erupción puede producir caída de ceniza, flujos piroclásticos (nubes muy "
                    "calientes de gas y fragmentos) y lahares: flujos de lodo y rocas que bajan por "
                    "las quebradas, sobre todo con lluvias. Vivir cerca de un volcán activo exige "
                    "conocer los mapas de peligro, las rutas de evacuación y seguir la información "
                    "oficial.",
            "review": "pendiente"},
        "uso_sillar": {
            "title": "El sillar",
            "text": "El sillar es una roca volcánica blanca y porosa, formada por erupciones muy "
                    "antiguas de la región. Es fácil de tallar y con ella se construyeron muchas "
                    "casas, iglesias y monasterios del centro de Arequipa: por eso la llaman la "
                    "«Ciudad Blanca».",
            "review": "pendiente"},
        "cuidado_entorno": {
            "title": "Cuidado del entorno",
            "text": "Los paisajes de la campiña y de la montaña son frágiles. No dejar basura, no "
                    "llevarse piedras ni plantas, cuidar el agua y respetar los caminos ayuda a que "
                    "otras personas puedan disfrutarlos después.",
            "review": "pendiente"},
        "condiciones_altura": {
            "title": "Condiciones de altura",
            "text": "A gran altura hay menos oxígeno y el cuerpo se cansa antes; puede aparecer el "
                    "mal de altura o soroche (dolor de cabeza, mareo, cansancio). Conviene subir "
                    "despacio, beber agua a menudo, abrigarse por los cambios de temperatura y "
                    "protegerse del sol, que es muy intenso.",
            "review": "pendiente"},
        "volcanes_arequipa": {
            "title": "Los volcanes de Arequipa",
            "text": "Tres grandes volcanes rodean la ciudad: el Misti, en el centro; el Chachani, el "
                    "más alto, a su izquierda vistos desde la ciudad; y el Pichu Pichu, más antiguo "
                    "y erosionado, a la derecha.",
            "review": "pendiente — confirmar orientación y alturas"},
        "monitoreo_volcanico": {
            "title": "Vigilar un volcán",
            "text": "Los científicos vigilan los volcanes activos con instrumentos que registran "
                    "sismos, gases y pequeños cambios en la forma del terreno. En el sur del Perú "
                    "esa tarea la realiza el Instituto Geofísico del Perú desde su observatorio "
                    "vulcanológico en Arequipa.",
            "review": "pendiente"},
        "patrimonio_arequipa": {
            "title": "Patrimonio de Arequipa",
            "text": "El Centro Histórico de Arequipa fue declarado Patrimonio Cultural de la "
                    "Humanidad por la UNESCO en el año 2000. La ciudad celebra su aniversario cada "
                    "15 de agosto.",
            "review": "pendiente"},
    }
