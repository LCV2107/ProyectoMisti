## =============================================================================
## story/ending.rpy — Lunes: Despedida y epílogo variable
## =============================================================================
## El desenlace siempre es el regreso de Miguel a Huaraz (2:00 p. m.).
## Varían: quién acompaña la despedida, lo aprendido, el cuidado ambiental,
## las fotos y la relación con Agustín.

default ending_summary = {}

init python:

    def compute_ending():
        friends_close = [w for w in ("valentina", "jair") if rel(w) >= 3]
        if len(friends_close) == 2:
            friends = "ambos"
        elif friends_close:
            friends = friends_close[0]
        else:
            friends = "mensaje"
        n_k = len(knowledge)
        return {
            "friends": friends,
            "knowledge": "amplio" if n_k >= 8 else ("medio" if n_k >= 5 else "basico"),
            "eco": "comprometido" if len(eco_actions) >= 2 else ("algo" if eco_actions else "ninguno"),
            "photo": "foto_misti" in memories,
            "agustin_close": flag("agustin_close"),
            "dream_first": (decision("dream_order") or [None])[0],
            "said_goodbye": flag("said_goodbye"),
        }


## m_farewell · Acontecimiento original.
label ev_m_farewell:
    $ show_place_background("casa")
    $ provisional()
    "Es lunes. La maleta está lista junto a la puerta. El bus a Huaraz sale a las dos de la tarde."
    call ending_epilogue from _call_ending_epilogue
    return


label ending_epilogue:
    $ ending_summary = compute_ending()
    $ _e = ending_summary

    "En el terminal, Agustín ayuda a Miguel con la maleta."

    ## Amigos
    if _e["friends"] == "ambos":
        v "¡Miguel! ¡Llegamos a tiempo!"
        j "Te trajimos algo."
        "Valentina le da un dibujo del Misti visto desde la plaza. Jair, una foto impresa de los tres juntos."
        v "Para que no te olvides de tu volcán."
    elif _e["friends"] == "valentina":
        v "¡Espera! No podía dejar que te fueras sin esto."
        "Valentina le entrega un dibujo del Misti al amanecer."
    elif _e["friends"] == "jair":
        j "Hola. Toma... la imprimí ayer."
        "Jair le da una foto del volcán tomada desde el mirador."
    else:
        if _e["said_goodbye"]:
            a "Valentina y Jair te mandan saludos. Dicen que fue muy bonito despedirse esta mañana."
        else:
            a "Valentina y Jair te mandan saludos. Dicen que la próxima vez te muestran más lugares."

    ## Lo aprendido
    if _e["knowledge"] == "amplio":
        m "Papá, cuando vuelva al colegio voy a contarles todo sobre el Misti: su historia, cómo es por dentro, cómo lo vigilan..."
        a "Vas a ser el experto en volcanes de tu salón."
    elif _e["knowledge"] == "medio":
        m "Aprendí un montón de cosas. Quiero leer más sobre volcanes."
    else:
        m "Me quedé con ganas de conocer más lugares. La próxima vez quiero ver todo."

    ## Cuidado ambiental
    if _e["eco"] == "comprometido":
        a "Y me gustó cómo cuidaste cada lugar que visitamos. Eso también es aprender."
    elif _e["eco"] == "algo":
        a "Gracias por ayudar a limpiar. Pequeños gestos cuentan."

    ## Fotos
    if _e["photo"]:
        "En la mochila, Miguel guarda la cámara con la foto del Misti. Se la devolverá a Jair por encomienda."

    ## Agustín
    if _e["agustin_close"]:
        a "Vuelve en las próximas vacaciones, ¿sí? Esta casa también es tuya."
        m "Te lo prometo, papá."
    else:
        a "Cuídate mucho, hijo. Escríbeme cuando llegues."

    "El bus arranca. Por la ventana, Miguel ve alejarse la ciudad blanca."
    if _e["dream_first"] == "peligros":
        mth "Allá se queda el Misti. No es un enemigo: es un vecino al que hay que conocer."
    elif _e["dream_first"] == "contaminacion":
        mth "Allá se queda el Misti. Ojalá quienes lo visiten lo cuiden como él cuida el valle."
    else:
        mth "Allá se queda el Misti, respirando despacio, mirando crecer la ciudad."
    "En Huaraz, Miguel tendrá muchas historias que contar."

    scene expression Solid("#0b0b0e")
    $ set_story_state("completed")
    centered "{size=+20}{font=fonts/Cinzel-700.ttf}Fin{/font}{/size}\n\n{size=-4}Recuerdos de mi visita al Señor Misti — prototipo{/size}"
    return
