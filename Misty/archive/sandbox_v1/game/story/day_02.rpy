## =============================================================================
## story/day_02.rpy — Miércoles: Primer recorrido
## =============================================================================

## m_meet_friends · Acontecimiento original: amistad con Valentina y Jair.
## Decisión registrada: friends_first (valentina | jair) -> +1 relación.
label ev_m_meet_friends:
    $ show_place_background("plaza")
    $ provisional()
    "A media mañana, Agustín lleva a Miguel a la Plaza de Armas. Junto a una banca esperan dos chicos."
    a "Miguel, ellos son Valentina y Jair. Conocen la ciudad mejor que yo."
    v "¡Hola! ¿Es verdad que vienes de Huaraz? ¿Allá se ven los nevados desde la casa?"
    j "Hola."
    "Valentina lleva un cuaderno de dibujo bajo el brazo. Jair tiene una cámara colgada del cuello."
    menu:
        "¿Con quién hablas primero?"
        "Contestarle a Valentina sobre Huaraz":
            $ record_decision("friends_first", "valentina")
            $ rel_add("valentina", 1)
            m "Sí, desde mi colegio se ven las montañas blancas. ¿Tú dibujas?"
            v "¡Todo el tiempo! Edificios, sobre todo. Aquí todo está hecho de una piedra blanca muy especial."
        "Preguntarle a Jair por su cámara":
            $ record_decision("friends_first", "jair")
            $ rel_add("jair", 1)
            m "¿Esa cámara es tuya? ¿Qué fotografías?"
            j "Paisajes. Desde algunos miradores se ven los tres volcanes juntos. Te puedo mostrar uno."
    v "Tenemos que llevarte al monasterio de Santa Catalina. ¡Y al mirador de Sachaca!"
    j "Y al mercado, si van a subir al Misti. Allí se consigue de todo."
    a "Y un día de estos los invito a una picantería. Pero primero, que Miguel conozca la ciudad."
    "Ahora hay nuevos lugares en el mapa."
    return
