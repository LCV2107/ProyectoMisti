## =============================================================================
## story/day_04.rpy — Viernes: Preparación
## =============================================================================

## m_planning · Acontecimiento original: preparación de la excursión.
## Si Valentina tiene confianza (>= 2) trae un mapa (decisión: map_source).
label ev_m_planning:
    $ show_place_background("casa")
    $ provisional()
    "Valentina y Jair llegan por la tarde. Agustín extiende una hoja con el plan del sábado."
    a "Saldremos a las seis. Subiremos por un sendero conocido hasta un punto seguro y volveremos después del mediodía."
    a "Tres reglas. Uno: nadie se separa del grupo. Dos: si alguien se siente mal, avisa y paramos. Tres: no dejamos nada en la montaña, ni nos llevamos nada de ella."
    if knows("condiciones_altura"):
        m "Y hay que tomar agua a menudo, por la altura. Me lo explicaron en el mercado."
        a "Exacto. Veo que te estás preparando bien."
    if knows("riesgos_volcanicos"):
        j "¿Y si el volcán hace algo raro mientras estamos ahí?"
        a "Los científicos lo vigilan todos los días. Si hubiera una alerta, no iríamos. Por eso es importante informarse."
    if rel("valentina") >= 2 and not has_item("mapa"):
        v "Traje esto: un mapa de la zona que tenía mi papá. Te lo presto, Miguel."
        $ give_item("mapa")
        $ record_decision("map_source", "valentina")
    elif has_item("mapa"):
        m "Yo compré un mapa en el mercado."
        $ record_decision("map_source", "mercado")
    a "Esta noche preparamos la mochila. Revisa lo que tienes."
    return


## m_backpack · Acontecimiento original + mecánica: grado de preparación.
## Agustín completa lo imprescindible que falte: un descuido no pone a nadie en riesgo.
label ev_m_backpack:
    $ show_place_background("casa")
    $ provisional()
    $ _missing = essentials_missing()
    "Miguel vacía la mochila sobre la cama y revisa todo con Agustín."
    if not _missing:
        $ record_decision("prep_level", "completa")
        a "Agua, comida, abrigo, gorro... Lo tienes todo. Te preparaste solo, como un buen excursionista."
        $ rel_add("agustin", 1)
    else:
        $ record_decision("prep_level", "parcial")
        $ _names = ", ".join(ITEMS[i]["name"].lower() for i in _missing)
        a "Te falta: [_names]. No te preocupes, yo tengo de sobra."
        $ set_flag("agustin_supplied")
        python:
            for _i in _missing:
                give_item(_i)
        a "La próxima vez, prepara tus cosas con tiempo. En la montaña no hay tiendas."
    if has_item("camara"):
        m "Llevo la cámara de Jair."
        a "Buena idea. Las fotos son el mejor recuerdo: no le quitan nada al lugar."
    if has_item("brujula"):
        a "Y lleva la brújula. Mañana te enseño a orientarte con ella."
    "Miguel se acuesta temprano. Le cuesta dormir: el volcán, por la ventana, parece esperar."
    return
