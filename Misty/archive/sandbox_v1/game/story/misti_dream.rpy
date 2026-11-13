## =============================================================================
## story/misti_dream.rpy — Sábado por la noche: el sueño con el Señor Misti
## =============================================================================
## Acontecimiento original. Las preguntas cambian el orden y el contenido de la
## conversación, pero el sueño siempre termina con el mismo mensaje central.
## Decisiones: dream_q1, dream_q2, dream_q3 y dream_order.

label ev_m_dream:
    scene expression Solid("#0d0b10")
    $ provisional()
    "Esa noche, Miguel sueña."
    "Está otra vez en la explanada, pero ahora no hay nadie. Solo el viento, y una voz profunda que parece salir de la tierra."
    sm "Hola, Miguel. Hoy caminaste sobre mis faldas."
    m "¿Señor... Misti?"
    sm "Así me llaman. Llevo mucho tiempo mirando crecer esta ciudad. Pregúntame lo que quieras. Tenemos tiempo para tres preguntas."

    $ _asked = []
    while len(_asked) < 3:
        menu:
            "¿Qué le preguntas?"
            "¿Desde cuándo está aquí? ¿Cómo ha sido su historia?" if "historia" not in _asked:
                $ _asked.append("historia")
                $ record_decision("dream_q%d" % len(_asked), "historia")
                sm "Nací hace mucho, mucho tiempo, capa sobre capa. La última vez que desperté con fuerza fue hace unos cinco siglos: cubrí de ceniza los campos."
                sm "Desde entonces respiro despacio. Ese vapor que ves en mi cráter es mi respiración."
                $ learn("historia_misti")
            "¿Cómo es usted por dentro?" if "estructura" not in _asked:
                $ _asked.append("estructura")
                $ record_decision("dream_q%d" % len(_asked), "estructura")
                sm "Muy abajo guardo roca fundida, en una cámara. Cuando sube, busca el camino por mi chimenea hasta el cráter."
                sm "Mi cuerpo está hecho de todo lo que alguna vez salió de mí."
                $ learn("partes_volcan")
            "¿Es peligroso vivir tan cerca de usted?" if "peligros" not in _asked:
                $ _asked.append("peligros")
                $ record_decision("dream_q%d" % len(_asked), "peligros")
                sm "Si despierto, puedo lanzar ceniza, y por mis quebradas pueden bajar ríos de lodo y piedras."
                sm "Pero no despierto de un día para otro sin avisar. Hay personas que escuchan mis temblores y mis gases cada día."
                sm "Lo peligroso es olvidar que estoy aquí: construir en los cauces, no saber hacia dónde ir, no prepararse."
                $ learn("riesgos_volcanicos")
            "¿Le molesta lo que hacemos los humanos?" if "contaminacion" not in _asked:
                $ _asked.append("contaminacion")
                $ record_decision("dream_q%d" % len(_asked), "contaminacion")
                if "misti_basura" in eco_actions:
                    sm "Hoy recogiste botellas de mis laderas. Gracias. No todos lo hacen."
                else:
                    sm "A veces encuentro en mis laderas cosas que no me pertenecen: plásticos, latas..."
                sm "La montaña, el agua y el aire se cuidan entre todos. Lo que se deja aquí arriba, baja tarde o temprano a la ciudad."
                $ learn("cuidado_entorno")

    $ record_decision("dream_order", list(_asked))
    ## Mensaje central, siempre igual.
    sm "No soy tu enemigo, Miguel. Soy parte de este lugar, como el río y como la gente."
    sm "Conóceme, respétame y cuéntale a otros lo que aprendiste. Esa es la mejor forma de vivir a mi lado."
    "La voz se apaga. El viento sopla una vez más... y Miguel despierta."
    return
