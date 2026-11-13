## =============================================================================
## data/journal_texts.rpy — Textos del diario (provisionales)
## =============================================================================

init -18 python:

    ## Acontecimientos principales.
    JOURNAL_TEXT = {
        "llegada":        "Llegué a Arequipa y mi papá me esperaba. Desde su casa se ve el Misti.",
        "plan_excursion": "En la cena, papá anunció que el sábado subiremos al Misti hasta un punto seguro.",
        "amigos":         "Conocí a Valentina y a Jair. Me propusieron recorrer la ciudad juntos.",
        "leccion":        "Papá nos explicó qué es un volcán y cómo es el Misti por dentro.",
        "planificacion":  "Planificamos la excursión: horarios, reglas de seguridad y qué llevar.",
        "mochila":        "Preparé la mochila para mañana. Papá revisó que no faltara nada importante.",
        "excursion":      "Subimos por las faldas del Misti hasta el punto acordado. El paisaje era enorme.",
        "regreso":        "Bajamos cansados pero contentos. Esa noche me dormí pensando en el volcán.",
        "sueno":          "Soñé que el Señor Misti me hablaba. Le hice preguntas y me respondió con calma.",
        "despertar":      "Desperté con el sueño fresco en la memoria. Arequipa ya no se veía igual.",
        "despedida":      "Llegó la hora de volver a Huaraz.",
    }

    ## Recuerdos destacados: id -> (título, texto). Preparados para fotos/ilustraciones.
    MEMORY_TEXT = {
        "plaza":              ("La Plaza de Armas", "Palomas, portales y el volcán al fondo, como un vecino más."),
        "monasterio":         ("Santa Catalina", "Muros de colores y silencio. Todo construido con piedra de volcán."),
        "dibujo_patios":      ("Dibujando con Valentina", "Ella dibujaba los patios y yo intentaba no estorbar."),
        "mirador":            ("El mirador", "Desde arriba, la ciudad parecía abrazada por tres volcanes."),
        "mirador_jair":       ("El mirador con Jair", "Jair me enseñó a reconocer cada volcán por su silueta."),
        "fotos_plaza":        ("Fotos en la plaza", "Jair esperó diez minutos a que una paloma se moviera para la foto."),
        "azotea":             ("La azotea", "Papá me habló de quienes vigilan el volcán noche y día."),
        "huaraz_charla":      ("Hablando de Huaraz", "Le conté a papá de la familia. Se quedó callado mirando las montañas."),
        "picanteria":         ("La picantería", "Comida picante, mesas largas y risas de otras familias."),
        "picanteria_amigos":  ("Almuerzo con amigos", "Valentina pidió de todo; Jair no pudo con el rocoto."),
        "molino":             ("El molino", "El agua de las acequias sonaba igual que los ríos de Huaraz."),
        "cuaderno_valentina": ("El cuaderno de Valentina", "Decenas de Mistis dibujados: al amanecer, con nubes, de noche."),
        "jair_miedo":         ("La confesión de Jair", "Entender algo ayuda a no tenerle miedo."),
        "aniversario":        ("Aniversario de Arequipa", "La ciudad estaba de fiesta y las familias paseaban por la plaza."),
        "excursion":          ("En las faldas del Misti", "Aire frío, cielo enorme y la ciudad pequeñita allá abajo."),
        "foto_misti":         ("Foto en el Misti", "Una foto del cráter lejano. Lo único que me llevé de la montaña."),
        "sueno":              ("Conversación con el Señor Misti", "No sé si fue un sueño, pero aprendí mucho."),
        "agustin_confianza":  ("Una charla con papá", "Me dijo que puedo volver cuando quiera."),
        "despedida_amigos":   ("Despedida en la plaza", "Prometimos escribirnos. Valentina ya estaba dibujando la escena."),
        "diario_final":       ("El diario completo", "Papá y yo repasamos cada página de estos días."),
    }
