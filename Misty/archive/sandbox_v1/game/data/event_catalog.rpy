## =============================================================================
## data/event_catalog.rpy — Matriz de eventos (fuente única de verdad)
## =============================================================================
##
## Cada evento declara cuándo y dónde ocurre, qué requiere, cuánto tiempo
## cuesta y qué consecuencias registra. Los labels de story/ solo narran y
## registran decisiones internas; las consecuencias fijas viven aquí.
##
## origin: "original" (cuento) · "verificar" (confirmar con el texto)
##         "ampliacion" (ampliación narrativa) · "mecanica" (creada para el juego)
##
## docs/EVENT_CATALOG.md se genera a partir de este archivo.

init -13 python:

    _M, _A, _E = ("morning",), ("afternoon",), ("evening",)
    _MA = ("morning", "afternoon")
    _AE = ("afternoon", "evening")
    _ALL = ("morning", "afternoon", "evening")

    # =================================================================== NIVEL A
    # Eventos principales. Los lanza el calendario (DAY_PLAN), cuestan 1 periodo.

    register_event("m_arrival", "Llegada a Arequipa", category="main", origin="original",
        location_id="casa", states=("arrival",), enter_state="city_exploration",
        effects=[("journal", "llegada"), ("note", "miguel_1"), ("note", "agustin_1"),
                 ("unlock", "plaza")],
        summary="Miguel llega y se encuentra con Agustín. Se desbloquea la exploración.")

    register_event("m_d1_dinner", "Primera cena", category="main", origin="verificar",
        location_id="casa", states=("city_exploration",),
        effects=[("journal", "plan_excursion"), ("flag", "excursion_announced")],
        summary="Agustín anuncia la excursión del sábado.")

    register_event("m_meet_friends", "Valentina y Jair", category="main", origin="original",
        location_id="plaza", states=("city_exploration",),
        effects=[("journal", "amigos"), ("note", "valentina_1"), ("note", "jair_1"),
                 ("rel", "valentina", 1), ("rel", "jair", 1),
                 ("unlock", "santa_catalina"), ("unlock", "sachaca"),
                 ("unlock", "tienda"), ("unlock", "picanteria")],
        summary="Miguel conoce a Valentina y Jair. Decisión: con quién hablar primero (+1).")

    register_event("m_volcano_lesson", "¿Qué es un volcán?", category="main", origin="original",
        location_id="casa", states=("city_exploration",),
        effects=[("journal", "leccion"), ("know", "que_es_volcan"),
                 ("know", "partes_volcan"), ("know", "historia_misti")],
        summary="Actividad educativa con Agustín. Pregunta final: si Miguel acierta, +1 Agustín.")

    register_event("m_planning", "Planificando la excursión", category="main", origin="original",
        location_id="casa", states=("city_exploration",), enter_state="volcano_preparation",
        effects=[("journal", "planificacion"), ("flag", "rules_heard")],
        summary="Reglas de seguridad. Valentina trae un mapa si la relación es buena.")

    register_event("m_backpack", "Preparar la mochila", category="main", origin="original",
        location_id="casa", states=("volcano_preparation",),
        effects=[("journal", "mochila")],
        summary="Se evalúa la preparación. Agustín completa lo imprescindible que falte.")

    register_event("m_excursion", "Excursión al Misti", category="main", origin="original",
        location_id="misti", states=("volcano_preparation",), enter_state="misti_excursion",
        effects=[("journal", "excursion"), ("memory", "excursion")],
        summary="6:00 a. m. Decisiones de observación, foto, cuidado ambiental y seguridad.")

    register_event("m_excursion_return", "El descenso", category="main", origin="verificar",
        location_id="misti", states=("misti_excursion",),
        effects=[("journal", "regreso")],
        summary="Regreso. La preparación cambia cómo se siente Miguel.")

    register_event("m_dream", "El Señor Misti", category="main", origin="original",
        states=("misti_excursion",), enter_state="misti_dream",
        effects=[("journal", "sueno"), ("note", "misti_1"), ("memory", "sueno")],
        summary="Sueño: Miguel elige 3 de 4 preguntas; el orden se registra.")

    register_event("m_wake", "Al despertar", category="main", origin="verificar",
        location_id="casa", states=("misti_dream",), enter_state="post_misti",
        effects=[("journal", "despertar"), ("flag", "sabandia_invite")],
        summary="Conversación con Agustín según la primera pregunta del sueño.")

    register_event("m_farewell", "Despedida", category="main", origin="original",
        location_id="casa", states=("post_misti",), enter_state="farewell",
        effects=[("journal", "despedida")],
        summary="2:00 p. m. Epílogo variable y regreso a Huaraz.")

    # =================================================================== NIVEL B
    # Rutas de personajes (amistad; sin romance).

    register_event("c_agustin_charla", "Conversar con Agustín sobre la ciudad", "ev_c_agustin_charla",
        "casa", 1, 3, _AE, category="character", priority=60,
        effects=[("rel", "agustin", 1), ("note", "agustin_2"), ("flag", "sabandia_invite")],
        summary="Agustín habla de Arequipa y menciona la campiña (abre Sabandía).",
        hotspot='agustin')

    register_event("c_agustin_huaraz", "Contarle a Agustín sobre la familia", "ev_c_agustin_huaraz",
        "casa", 3, 7, _ALL, prerequisites=[("done", "c_agustin_charla")], category="character",
        effects=[("rel", "agustin", 1), ("note", "agustin_3"), ("memory", "huaraz_charla")],
        hotspot='agustin')

    register_event("c_agustin_confianza", "Una charla tranquila con papá", "ev_c_agustin_confianza",
        "casa", 6, 7, _ALL, prerequisites=[("rel", "agustin", 3)], category="character", priority=70,
        effects=[("note", "agustin_4"), ("memory", "agustin_confianza"), ("flag", "agustin_close")],
        hint="Quizá con más tiempo compartido con papá",
        hotspot='agustin')

    register_event("c_jair_fotos", "Ayudar a Jair con sus fotos", "ev_c_jair_fotos",
        "plaza", 2, 4, _A, category="character",
        effects=[("rel", "jair", 1), ("memory", "fotos_plaza")],
        summary="Decisión: aceptar la cámara prestada de Jair.",
        hotspot='jair')

    register_event("c_valentina_dibujo", "Acompañar a Valentina a dibujar", "ev_c_valentina_dibujo",
        "santa_catalina", 3, 3, _M, category="character", priority=70,
        excludes=["c_jair_mirador"],
        effects=[("rel", "valentina", 2), ("note", "valentina_2"), ("know", "uso_sillar"),
                 ("memory", "dibujo_patios")],
        summary="Excluyente con «Ir con Jair al mirador» (misma mañana).",
        hotspot='valentina')

    register_event("c_jair_mirador", "Ir con Jair al mirador", "ev_c_jair_mirador",
        "sachaca", 3, 3, _M, category="character", priority=70,
        excludes=["c_valentina_dibujo"],
        effects=[("rel", "jair", 2), ("note", "jair_2"), ("know", "volcanes_arequipa"),
                 ("memory", "mirador_jair"), ("flag", "sabandia_invite")],
        summary="Excluyente con «Acompañar a Valentina». Abre Sabandía.",
        hotspot='jair')

    register_event("c_repaso_amigos", "Repasar lo aprendido con tus amigos", "ev_c_repaso_amigos",
        "casa", 4, 4, _M, prerequisites=[("done", "m_volcano_lesson")], category="educational",
        effects=[("rel", "valentina", 1), ("rel", "jair", 1), ("know", "riesgos_volcanicos")],
        summary="Compite con las compras (fecha límite: jueves/viernes).",
        hotspot='mesa')

    register_event("c_valentina_secreto", "Valentina quiere enseñarte algo", "ev_c_valentina_secreto",
        "plaza", 4, 7, _ALL, prerequisites=[("rel", "valentina", 3)], category="character", priority=80,
        effects=[("note", "valentina_3"), ("memory", "cuaderno_valentina"), ("rel", "valentina", 1)],
        hint="Valentina todavía no te tiene tanta confianza",
        hotspot='valentina')

    register_event("c_jair_secreto", "Jair te espera en el mirador", "ev_c_jair_secreto",
        "sachaca", 4, 7, _MA, prerequisites=[("rel", "jair", 3)], category="character", priority=80,
        effects=[("note", "jair_3"), ("memory", "jair_miedo"), ("rel", "jair", 1)],
        hint="Jair todavía no te tiene tanta confianza",
        hotspot='jair')

    register_event("c_picanteria_amigos", "Invitar a Valentina y Jair a comer", "ev_c_picanteria_amigos",
        "picanteria", 3, 6, _AE,
        prerequisites=[("any", ("rel", "valentina", 2), ("rel", "jair", 2))], category="character",
        effects=[("rel", "valentina", 1), ("rel", "jair", 1), ("memory", "picanteria_amigos")],
        hint="Primero conoce un poco más a Valentina o a Jair",
        hotspot='mesa_larga')

    register_event("c_contar_sueno", "Contarles el sueño a tus amigos", "ev_c_contar_sueno",
        "plaza", 6, 7, _MA, states=("post_misti",), category="character", priority=75,
        effects=[("rel", "valentina", 1), ("rel", "jair", 1), ("flag", "told_dream")],
        summary="Diálogo distinto según las preguntas hechas en el sueño.",
        hotspot=('valentina', 'jair'))

    register_event("c_despedida_amigos", "Despedirte de Valentina y Jair", "ev_c_despedida_amigos",
        "plaza", 7, 7, _M, states=("post_misti",), category="character", priority=90,
        effects=[("memory", "despedida_amigos"), ("flag", "said_goodbye")],
        hotspot=('valentina', 'jair'))

    register_event("c_diario_final", "Completar el diario con papá", "ev_c_diario_final",
        "casa", 7, 7, _M, states=("post_misti",), category="character", priority=85,
        effects=[("memory", "diario_final"), ("flag", "diary_complete"), ("rel", "agustin", 1)],
        hotspot='agustin')

    # =================================================================== NIVEL C
    # Exploración educativa y actividades opcionales.

    register_event("o_casa_ventana", "Mirar el Misti por la ventana", "ev_o_casa_ventana",
        "casa", 1, 7, _ALL, time_cost=0, category="exploration", priority=20,
        effects=[("flag", "seen_misti_window")],
        summary="Observación sin coste. El texto cambia con lo aprendido.",
        hotspot='ventana')

    register_event("c_azotea_estrellas", "Mirar el cielo desde la azotea", "ev_c_azotea_estrellas",
        "casa", 2, 4, _E, category="educational",
        effects=[("rel", "agustin", 1), ("know", "monitoreo_volcanico"), ("item", "brujula"),
                 ("memory", "azotea")],
        hotspot='escalera')

    register_event("x_plaza_recorrido", "Recorrer la Plaza de Armas", "ev_x_plaza_recorrido",
        "plaza", 1, 7, _MA, category="exploration",
        effects=[("know", "patrimonio_arequipa"), ("memory", "plaza")],
        hotspot='portales')

    register_event("o_plaza_catedral", "Observar la fachada de la catedral", "ev_o_plaza_catedral",
        "plaza", 1, 7, _ALL, time_cost=0, category="exploration", priority=20,
        effects=[("flag", "seen_cathedral")],
        hotspot='catedral')

    register_event("x_plaza_aniversario", "Pasear por la plaza en el aniversario", "ev_x_plaza_aniversario",
        "plaza", 6, 6, _E, states=("post_misti",), category="exploration", priority=70,
        effects=[("memory", "aniversario")],
        summary="Ambiente festivo genérico; no se inventa un programa real.",
        hotspot='fuente')

    register_event("e_santa_catalina", "Visitar el monasterio", "ev_e_santa_catalina",
        "santa_catalina", 2, 6, _MA, category="educational",
        effects=[("know", "uso_sillar"), ("memory", "monasterio")],
        hotspot='cartel')

    register_event("e_sachaca_volcanes", "Reconocer los volcanes desde el mirador", "ev_e_sachaca_volcanes",
        "sachaca", 2, 7, _MA, category="educational",
        effects=[("know", "volcanes_arequipa"), ("memory", "mirador")],
        hotspot='panel')

    register_event("e_tienda_provisiones", "Comprar agua y comida para la excursión", "ev_e_tienda_provisiones",
        "tienda", 2, 4, _MA, category="optional", origin="mecanica", priority=60,
        effects=[("item", "agua"), ("item", "comida"), ("flag", "bought_supplies")],
        summary="Fecha límite: día 4. Decisión ambiental: botella reutilizable.",
        hotspot='frutas')

    register_event("e_tienda_abrigo", "Buscar abrigo y gorro", "ev_e_tienda_abrigo",
        "tienda", 2, 4, _MA, category="educational", origin="mecanica", priority=60,
        effects=[("item", "abrigo"), ("item", "gorro"), ("know", "condiciones_altura")],
        summary="Fecha límite: día 4.",
        hotspot='ropa')

    register_event("o_tienda_mapa", "Comprar un mapa de la zona", "ev_o_tienda_mapa",
        "tienda", 2, 4, _MA, time_cost=0, prerequisites=[("not_has", "mapa")],
        category="optional", origin="mecanica", priority=30,
        effects=[("item", "mapa")],
        hotspot='quiosco')

    register_event("e_sabandia_molino", "Visitar el Molino de Sabandía", "ev_e_sabandia_molino",
        "sabandia", 3, 7, _MA, category="educational",
        effects=[("know", "cuidado_entorno"), ("memory", "molino")],
        summary="Decisión ambiental: recoger la basura de la acequia.",
        hotspot='molino')

    register_event("e_picanteria", "Comer en una picantería con papá", "ev_e_picanteria",
        "picanteria", 2, 7, _AE, category="exploration",
        effects=[("rel", "agustin", 1), ("memory", "picanteria")],
        summary="El plato cambia si es domingo.",
        hotspot='mesa')
