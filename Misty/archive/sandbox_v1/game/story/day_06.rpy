## =============================================================================
## story/day_06.rpy — Domingo: El Señor Misti y Arequipa
## =============================================================================

## m_wake · Por verificar con el texto. El diálogo depende de la primera
## pregunta del sueño. Agustín propone ir a la campiña (abre Sabandía).
label ev_m_wake:
    $ show_place_background("casa")
    $ provisional()
    "Miguel despierta con la luz del domingo entrando por la ventana. El Misti está ahí, igual que siempre."
    mth "Pero ya no lo veo igual."
    a "Buenos días, dormilón. ¿Descansaste?"
    m "Papá... soñé que el Misti me hablaba."
    $ _first = (decision("dream_order") or ["historia"])[0]
    if _first == "historia":
        m "Me contó que su última erupción fuerte fue hace unos quinientos años, y que el vapor del cráter es como su respiración."
        a "Qué buena forma de decirlo. Esa historia está escrita en las capas de la montaña."
    elif _first == "estructura":
        m "Me explicó cómo es por dentro: la cámara, la chimenea... Lo vi clarísimo."
        a "Parece que la lección del jueves se te quedó grabada hasta en los sueños."
    elif _first == "peligros":
        m "Le pregunté si era peligroso vivir cerca de él. Dijo que lo peligroso es olvidar que está ahí."
        a "Tiene toda la razón. Conocer los riesgos es lo que nos permite vivir tranquilos aquí."
    else:
        m "Me dijo que lo que dejamos en la montaña termina bajando a la ciudad."
        a "Es verdad. Lo que hacemos arriba nos afecta abajo."
    a "Hoy es el aniversario de Arequipa. Esta tarde puedes pasear. Y si quieres, un día de estos vamos a la campiña de Sabandía."
    return
