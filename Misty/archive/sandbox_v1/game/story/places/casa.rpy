## =============================================================================
## story/places/casa.rpy — Actividades en la casa de Agustín
## =============================================================================

label ev_o_casa_ventana:
    $ provisional()
    if story_state == "post_misti":
        "El Misti, a la luz del día. Después del sueño, a Miguel le parece casi que respira."
        mth "Gracias por la conversación, vecino."
    elif knows("partes_volcan"):
        "Miguel mira el volcán e imagina lo que hay dentro: la cámara, la chimenea, el cráter."
        mth "Desde afuera parece tan tranquilo..."
    else:
        "Desde la ventana, el Misti ocupa casi todo el cielo. Una nubecita blanca descansa junto a la cumbre."
        mth "¿Será una nube... o humo del volcán?"
    return

label ev_c_agustin_charla:
    $ provisional()
    m "Papá, ¿por qué te gusta tanto Arequipa?"
    a "Por muchas cosas. Las calles de piedra blanca, la comida, la gente... y que en cada esquina aparece el volcán."
    a "Cuando llegué, caminaba horas sin rumbo. Así aprendí la historia de casi cada calle."
    a "Y los fines de semana iba a la campiña, a Sabandía. Hay un molino antiguo entre los sembríos. Te va a gustar."
    m "¿Podemos ir?"
    a "Claro. Cuando quieras, está en el mapa."
    return

label ev_c_agustin_huaraz:
    $ provisional()
    a "Cuéntame de la familia. ¿Cómo está tu mamá? ¿Y tus abuelos?"
    m "Bien. La abuela te mandó saludos y dice que comas mejor."
    a "Ja, ja. Siempre dice lo mismo."
    "Agustín se queda un rato callado mirando las montañas."
    a "Extraño Huaraz, ¿sabes? Los nevados, el frío de la mañana... Allá también se vive junto a montañas que hay que respetar."
    m "Igual que aquí con el Misti."
    a "Igual que aquí."
    return

label ev_c_agustin_confianza:
    $ provisional()
    a "Miguel, quería decirte algo."
    a "Me alegra mucho cómo has vivido estos días. Preguntaste, escuchaste, cuidaste a los demás."
    a "Cuando era joven pensaba que proteger a alguien era no contarle las cosas difíciles. Ahora sé que es al revés: hay que explicarlas bien."
    m "Como con el volcán."
    a "Como con el volcán. Puedes volver cuando quieras, hijo."
    return

label ev_c_repaso_amigos:
    $ provisional()
    $ show_place_background("casa")
    "Valentina y Jair vienen a la casa en la mañana. Repasan juntos lo que Agustín les explicó."
    v "En el colegio hicimos un simulacro. Nos explicaron que por las quebradas pueden bajar lahares: ríos de lodo y piedras."
    j "Y que la ceniza puede caer sobre toda la ciudad, aunque el volcán esté lejos."
    m "Entonces hay que saber hacia dónde ir y no vivir en los cauces."
    v "¡Exacto! Y hacer caso a la información oficial, no a los rumores."
    return

label ev_c_diario_final:
    $ provisional()
    "Miguel y Agustín se sientan con el diario abierto sobre la mesa."
    $ _n = len(journal_entries) + len(memories)
    a "Mira todo lo que has escrito: [_n] páginas de recuerdos en una semana."
    m "Quiero que mis amigos de Huaraz sepan todo lo que vi."
    a "Entonces este diario es el mejor regalo que te llevas."
    return

label ev_c_azotea_estrellas:
    $ provisional()
    "Por la noche, Agustín lleva a Miguel a la azotea. El cielo está despejado y lleno de estrellas."
    a "¿Ves esa silueta oscura? Ahora mismo, mientras dormimos, hay personas vigilando el volcán."
    m "¿Toda la noche?"
    a "Todo el tiempo. Tienen instrumentos que registran pequeños temblores, gases y cambios en el terreno. Si algo cambiara, avisarían."
    a "Toma. Es mi vieja brújula. Desde aquí, el Misti queda al noreste. Llévala el sábado."
    m "¡Gracias, papá!"
    return
