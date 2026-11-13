## =============================================================================
## story/places/santa_catalina.rpy — Monasterio de Santa Catalina
## =============================================================================

label ev_c_valentina_dibujo:
    $ provisional()
    "Valentina se sienta en un patio silencioso y empieza a dibujar un arco de piedra."
    v "¿Ves los poros de la piedra? Es sillar. Se formó con ceniza y fragmentos de erupciones muy antiguas."
    v "Como es blanda, se puede tallar. Por eso hay tantos adornos en las fachadas."
    m "Entonces todo este monasterio está hecho de volcán."
    v "¡Toda la ciudad, casi! Por eso le dicen la Ciudad Blanca."
    "Pasan la mañana entre patios y colores. Valentina dibuja; Miguel pregunta."
    return

label ev_e_santa_catalina:
    $ provisional()
    if "c_valentina_dibujo" in events_done:
        "Miguel vuelve al monasterio y reconoce los patios que dibujó Valentina."
    else:
        "Calles estrechas, muros rojos y azules, flores en macetas de barro. Parece una pequeña ciudad dentro de la ciudad."
    "Un cartel explica que los muros están construidos con sillar, una roca volcánica blanca y porosa."
    mth "Fácil de tallar, pero resistente. Como si el volcán hubiera regalado la piedra para construir."
    return
