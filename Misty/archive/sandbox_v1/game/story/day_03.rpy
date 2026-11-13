## =============================================================================
## story/day_03.rpy — Jueves: Amistades y aprendizaje
## =============================================================================

## m_volcano_lesson · Acontecimiento original: aprendizaje sobre volcanes.
## Decisión registrada: lesson_quiz (correcta | incorrecta). Correcta -> +1 Agustín.
label ev_m_volcano_lesson:
    $ show_place_background("casa")
    $ provisional()
    "Por la tarde, Agustín despeja la mesa y dibuja un volcán en una hoja grande."
    a "Antes de ir al Misti, tienes que entender qué es un volcán. Si lo entiendes, lo respetas sin tenerle miedo."
    a "Un volcán es un lugar por donde sale material del interior de la Tierra: roca fundida, que llamamos magma, además de gases y ceniza."
    a "Aquí abajo está la cámara magmática. El magma sube por la chimenea hasta el cráter. Y el cono se forma con capas de erupciones pasadas."
    if "c_valentina_dibujo" in events_done or "e_santa_catalina" in events_done:
        m "¡Como el sillar del monasterio! Valentina dijo que viene de erupciones muy antiguas."
        a "Exacto. Esa piedra blanca es un recuerdo de la actividad volcánica de la región."
    if "c_jair_mirador" in events_done or "e_sachaca_volcanes" in events_done:
        m "Desde el mirador vi tres volcanes. ¿Todos son iguales?"
        a "No. El Pichu Pichu es más antiguo y está muy erosionado. El Misti es joven y sigue activo."
    a "El Misti tuvo su última erupción importante hace unos cinco siglos. Hoy sale vapor y gas por su cráter: son las fumarolas."
    a "A ver, una pregunta. ¿Por dónde sube el magma hasta el cráter?"
    menu:
        "Por la chimenea":
            $ record_decision("lesson_quiz", "correcta")
            $ rel_add("agustin", 1)
            $ set_flag("lesson_attentive")
            a "¡Muy bien! Estabas atento."
        "Por las fumarolas":
            $ record_decision("lesson_quiz", "incorrecta")
            a "Casi. Por las fumarolas sale gas y vapor. El magma sube por la chimenea. No pasa nada, para eso estamos aprendiendo."
        "Por el cono":
            $ record_decision("lesson_quiz", "incorrecta")
            a "El cono es la forma de la montaña. El magma sube por dentro, por la chimenea."
    a "Mañana planificamos la excursión con tus amigos. Y el viernes por la noche preparamos la mochila."
    return
