## =============================================================================
## story/day_01.rpy — Martes: Llegada
## =============================================================================

## m_arrival · Acontecimiento original: Miguel llega y se encuentra con Agustín.
label ev_m_arrival:
    $ show_place_background("casa")
    $ provisional()
    "El bus entra en Arequipa con las primeras luces. Miguel lleva horas de viaje desde Huaraz."
    mth "Todo se ve más claro aquí. Las casas, el cielo... hasta la luz parece distinta."
    a "¡Miguel! ¡Aquí, hijo!"
    m "¡Papá!"
    a "Mírate, estás más alto. ¿Qué tal el viaje? ¿Dormiste algo?"
    m "Un poco. Me desperté cuando el bus empezó a bajar entre los cerros."
    "Agustín carga la maleta y caminan juntos hacia la casa. Al doblar una esquina, Miguel se detiene."
    "Detrás de los techos, enorme y tranquilo, se levanta un volcán de cumbre gris."
    m "¿Ese es...?"
    a "El Misti. El vecino más antiguo de Arequipa. Ya tendrás tiempo de conocerlo."
    a "Esta tarde puedes salir a dar una vuelta por la plaza, queda cerca. Yo tengo unas cosas que hacer, pero nos vemos para cenar."
    return


## m_d1_dinner · Por verificar con el texto: anuncio de la excursión.
label ev_m_d1_dinner:
    $ show_place_background("casa")
    $ provisional()
    "Por la noche, Agustín sirve la cena junto a la ventana. Afuera, la silueta del volcán apenas se distingue."
    a "Tengo una sorpresa. El sábado vamos a ir al Misti."
    m "¿A subir hasta arriba?"
    a "No, hasta arriba no. Iremos hasta un punto seguro, con calma y con todo preparado. La montaña se respeta."
    a "Saldremos muy temprano, a las seis de la mañana. Hasta entonces, conoce la ciudad. Arequipa también te va a contar cosas del volcán."
    if "x_plaza_recorrido" in events_done:
        m "Hoy en la plaza vi el Misti detrás de la catedral. Parece que vigila todo."
        a "Lo hace desde hace mucho tiempo. Ya verás que la ciudad entera está hecha con su historia."
    else:
        m "Desde la ventana parece más cerca de lo que es, ¿no?"
        a "Sí, engaña. Está a varios kilómetros, pero es tan grande que parece que pudieras tocarlo."
    a "Mañana te presento a dos chicos del barrio. Seguro se llevan bien."
    return
