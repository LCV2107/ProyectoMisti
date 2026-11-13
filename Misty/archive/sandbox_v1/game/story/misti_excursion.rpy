## =============================================================================
## story/misti_excursion.rpy — Sábado: Excursión al Misti
## =============================================================================
## Capítulo guiado. Miguel nunca asciende por su cuenta: Agustín garantiza la
## seguridad y el juego no recompensa el riesgo.

## m_excursion · Acontecimiento original (6:00 a. m.).
## Decisiones: excursion_pick_1/2 (observar | foto | basura), excursion_safety.
label ev_m_excursion:
    $ show_place_background("misti")
    $ provisional()
    "Sábado, seis de la mañana. Todavía hace frío cuando el grupo sale de casa."
    a "¿Todos listos? Agua, abrigo, gorro... Bien. Vamos con calma."
    if has_item("brujula"):
        a "Miguel, saca la brújula. ¿Hacia dónde queda el Misti desde aquí?"
        m "Hacia... el noreste."
        a "Correcto. Si alguna vez te desorientas, la montaña y la brújula te ayudan."
    if has_item("mapa"):
        "Miguel sigue el sendero en el mapa. Ver la ruta dibujada lo tranquiliza."
    "Suben despacio. La ciudad se va haciendo pequeña y el aire se vuelve más fino."
    if knows("condiciones_altura"):
        m "Voy a tomar agua aunque no tenga sed. Con la altura hay que hacerlo."
        a "Eso es. Aprendiste bien."
    "Llegan al punto acordado: una explanada desde donde se ve el cono del volcán muy cerca y, al fondo, toda Arequipa."
    a "Hasta aquí llegamos hoy. Tienen un rato para descansar y mirar."

    $ _picks = []
    while len(_picks) < 2:
        menu:
            "¿Qué haces mientras descansan?"
            "Observar el paisaje con atención" if "observar" not in _picks:
                $ _picks.append("observar")
                $ record_decision("excursion_pick_%d" % len(_picks), "observar")
                $ set_flag("observed_landscape")
                "Miguel distingue capas de distintos colores en las laderas, como páginas de un libro."
                if knows("partes_volcan"):
                    mth "Cada capa es una erupción antigua. El cono se formó así, poco a poco."
            "Tomar una foto con la cámara de Jair" if has_item("camara") and "foto" not in _picks:
                $ _picks.append("foto")
                $ record_decision("excursion_pick_%d" % len(_picks), "foto")
                $ add_memory("foto_misti")
                j "¡Espera, encuadra bien! Que se vea la ciudad abajo."
                "Clic. El volcán, el cielo y la ciudad, en una sola imagen."
            "Recoger la basura que dejaron otros visitantes" if "basura" not in _picks:
                $ _picks.append("basura")
                $ record_decision("excursion_pick_%d" % len(_picks), "basura")
                $ eco_actions.append("misti_basura") if "misti_basura" not in eco_actions else None
                $ learn("cuidado_entorno")
                v "¿Quién deja botellas aquí arriba? Te ayudo."
                a "Gracias, chicos. La montaña no puede limpiarse sola."

    "Un poco más arriba, el sendero sigue hacia la cumbre. Nadie mira hacia allí."
    menu:
        "Quedarte con el grupo":
            $ record_decision("excursion_safety", "grupo")
            "Miguel se sienta junto a los demás. Desde aquí la vista ya es enorme."
        "Adelantarte un poco por el sendero, solo":
            $ record_decision("excursion_safety", "adelantarse")
            $ set_flag("safety_talk")
            a "Miguel. Ven, por favor."
            a "Recuerda la primera regla: nadie se separa. Arriba hay menos oxígeno, el terreno está suelto y el clima cambia rápido."
            a "Llegar más alto no es más valiente. Lo valiente es volver todos bien."
            m "Perdón, papá. Tienes razón."
    return


## m_excursion_return · Por verificar con el texto: el descenso.
label ev_m_excursion_return:
    $ show_place_background("misti")
    $ provisional()
    "Después del mediodía empiezan a bajar."
    if decision("prep_level") == "completa" or knows("condiciones_altura"):
        $ record_decision("altitude_feeling", "bien")
        "Miguel está cansado, pero se siente bien: bebió agua, iba abrigado y caminó a buen ritmo."
    else:
        $ record_decision("altitude_feeling", "mareo")
        "A mitad de camino, a Miguel le duele un poco la cabeza."
        a "Paremos un momento. Toma agua despacio. Es la altura; bajando se pasa."
        "Después de un rato, Miguel se siente mejor y siguen bajando juntos."
        a "Por eso preparamos todo con tiempo. El cuerpo también necesita adaptarse."
    "Al llegar a casa, Miguel apenas puede mantener los ojos abiertos."
    return
