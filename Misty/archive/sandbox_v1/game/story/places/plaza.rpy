## =============================================================================
## story/places/plaza.rpy — Actividades en la Plaza de Armas
## =============================================================================

label ev_x_plaza_recorrido:
    $ provisional()
    "Miguel recorre los portales de la plaza. Turistas, vendedores, familias y palomas comparten el espacio."
    "Un cartel explica que el centro histórico de Arequipa es Patrimonio Cultural de la Humanidad desde el año 2000."
    if story_state == "post_misti":
        mth "Esta ciudad lleva siglos aprendiendo a vivir junto al volcán."
    else:
        mth "Toda esta piedra blanca... ¿de dónde la habrán sacado?"
    return

label ev_o_plaza_catedral:
    $ provisional()
    if knows("uso_sillar"):
        "La fachada de la catedral brilla al sol. Miguel reconoce el sillar: roca volcánica tallada a mano."
        mth "La ciudad está construida con la historia de los volcanes."
    else:
        "La catedral ocupa todo un lado de la plaza. Su piedra es blanca y parece muy suave."
    return

label ev_c_jair_fotos:
    $ provisional()
    j "Ayúdame. Quiero una foto de la catedral con el Misti detrás, pero siempre pasa alguien."
    "Durante un buen rato, Miguel vigila a los peatones y avisa cuando el encuadre está libre."
    j "¡Ahora! ... Perfecta. Gracias."
    j "Oye... si quieres, te presto mi cámara vieja para el sábado. Así sacas tus propias fotos del volcán."
    menu:
        "Aceptar la cámara":
            $ record_decision("jair_camera", "aceptada")
            $ give_item("camara")
            m "¡Gracias! La voy a cuidar mucho."
            j "Más te vale. Tiene muchas historias."
        "Agradecer, pero no aceptarla":
            $ record_decision("jair_camera", "rechazada")
            m "Gracias, pero me daría miedo romperla."
            j "Bueno. Entonces yo saco las fotos por los dos."
    return

label ev_c_valentina_secreto:
    $ provisional()
    v "Miguel, ven. Nunca le enseño esto a nadie."
    "Valentina abre un cuaderno pequeño. Está lleno de dibujos del Misti: al amanecer, con nubes, nevado, de noche."
    v "Lo dibujo desde la ventana de mi cuarto. Cada día se ve diferente."
    m "Son increíbles. Parece que el volcán tuviera estados de ánimo."
    v "¡Eso pienso yo!"
    return

label ev_c_contar_sueno:
    $ provisional()
    m "Tengo que contarles algo. Anoche soñé que el Misti me hablaba."
    $ _order = decision("dream_order") or []
    if "peligros" in _order:
        m "Me dijo que lo peligroso no es él, sino olvidar que está ahí."
        j "Eso me gusta. Da menos miedo cuando lo entiendes."
    if "historia" in _order:
        m "Me contó que respira por el cráter, desde hace siglos."
        v "¡Lo voy a dibujar respirando!"
    if "contaminacion" in _order:
        m "Y me pidió que cuidemos la montaña."
        v "Podríamos organizar una limpieza con el colegio."
    if "estructura" in _order:
        m "También me explicó cómo es por dentro, con su cámara de magma."
        j "Qué envidia. Yo sueño con exámenes."
    return

label ev_c_despedida_amigos:
    $ provisional()
    "Valentina y Jair esperan a Miguel en la plaza, en la misma banca donde se conocieron."
    v "No vale irse tan pronto."
    j "Escríbenos. Y manda fotos de los nevados."
    m "Prometido. Y ustedes, cuídenme al Misti."
    return

label ev_x_plaza_aniversario:
    $ provisional()
    "Es el aniversario de Arequipa. La plaza está llena de familias paseando y hay un ambiente de fiesta."
    "Las fachadas de sillar se iluminan al caer la noche y, detrás, la silueta del Misti se recorta contra el cielo."
    mth "Hoy la ciudad celebra... y el volcán también está invitado."
    return
