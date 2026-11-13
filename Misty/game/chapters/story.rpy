## =============================================================================
## chapters/story.rpy — Escenas de los 7 capítulos (TEXTO PROVISIONAL)
## =============================================================================
## Cada label narra, llama a su minijuego y devuelve las estrellas obtenidas.

label ch1:
    $ show_bg("bg_terminal")
    $ provisional()
    "El bus entra en Arequipa con las primeras luces. Miguel lleva horas de viaje desde Huaraz."
    mth "Todo se ve más claro aquí. Papá dijo que me esperaría en el terminal…"
    mth "…pero hay muchísima gente."
    $ g = FindDadGame()
    $ quick_menu = False
    call screen mg_find_dad(g)
    $ quick_menu = True
    $ _s = _return
    $ show_bg("bg_terminal")
    a "¡Miguel! ¡Aquí, hijo!"
    m "¡Papá! Vi tu cartel."
    a "Mírate, estás más alto. Vamos a casa: desde la ventana se ve el Misti."
    return _s

label ch2:
    $ show_bg("bg_plaza", crop=(960, 0, 1920, 1080))
    $ provisional()
    a "Miguel, ellos son Valentina y Jair. Conocen la ciudad mejor que yo."
    v "¡Hola! Te vamos a enseñar los lugares más bonitos de Arequipa."
    j "Traje postales. Pero tienes que adivinar dónde queda cada lugar."
    $ g = PostcardGame()
    $ quick_menu = False
    call screen mg_postcards(g)
    $ quick_menu = True
    $ _s = _return
    $ show_bg("bg_plaza", crop=(960, 0, 1920, 1080))
    v "¿Viste? Casi todo está construido con sillar, una piedra blanca de origen volcánico."
    j "Y desde el mirador se ven los tres volcanes: el Chachani, el Misti y el Pichu Pichu."
    return _s

label ch3:
    $ show_bg("bg_casa", "afternoon", crop=(1240, 0, 1920, 1080))
    $ provisional()
    a "Antes de ir al Misti, tienen que entender qué es un volcán. Si lo entienden, lo respetan sin tenerle miedo."
    a "Un volcán es un lugar por donde sale material del interior de la Tierra: magma, gases y ceniza."
    a "Les dibujé el Misti por dentro. ¿Pueden ponerle el nombre a cada parte?"
    $ g = VolcanoGame()
    $ quick_menu = False
    call screen mg_volcano(g)
    $ quick_menu = True
    $ _s = _return
    $ show_bg("bg_casa", "afternoon", crop=(1240, 0, 1920, 1080))
    a "Muy bien. El Misti tuvo su última erupción importante hace unos cinco siglos, y hoy respira por sus fumarolas."
    return _s

label ch4:
    $ show_bg("bg_casa", "night", crop=(1240, 0, 1920, 1080))
    $ provisional()
    a "Mañana salimos a las seis. Hay que preparar la mochila esta noche."
    a "En la altura hace frío, el sol quema y uno se cansa antes. Piensa bien qué llevar."
    $ g = BackpackGame()
    $ quick_menu = False
    call screen mg_backpack(g)
    $ quick_menu = True
    $ _s = _return
    $ show_bg("bg_casa", "night", crop=(1240, 0, 1920, 1080))
    a "Agua, comida, abrigo, gorro y mapa. Lista para la montaña."
    m "No voy a poder dormir de la emoción."
    return _s

label ch5:
    $ show_bg("bg_misti", crop=(1000, 0, 1920, 1080))
    $ provisional()
    "Sábado, seis de la mañana. El grupo sube despacio por el sendero."
    a "Tres reglas: nadie se separa, si alguien se siente mal avisa, y no dejamos nada en la montaña ni nos llevamos nada de ella."
    v "¡Miren cuánta basura dejaron otros visitantes!"
    $ g = TrailGame()
    $ quick_menu = False
    call screen mg_trail(g)
    $ quick_menu = True
    $ _s = _return
    $ show_bg("bg_misti", crop=(1000, 0, 1920, 1080))
    "Más arriba, el sendero sigue hacia la cumbre."
    menu:
        "¿Qué haces?"
        "Quedarme con el grupo":
            a "Bien hecho. Llegar más alto no es más valiente: lo valiente es volver todos bien."
        "Adelantarme un poco, solo":
            a "Miguel, ven. Arriba hay menos oxígeno y el terreno está suelto. Nadie se separa."
            m "Perdón, papá. Me quedo con ustedes."
            if _s > 1:
                $ _s -= 1
    a "Hasta aquí llegamos hoy. Miren la ciudad allá abajo."
    return _s

label ch6:
    $ show_bg("bg_misti", "night", crop=(1000, 0, 1920, 1080))
    $ provisional()
    "Esa noche, Miguel sueña. Está otra vez en la montaña, y una voz profunda sale de la tierra."
    sm "Hola, Miguel. Hoy caminaste sobre mis faldas."
    m "¿Señor… Misti?"
    sm "Así me llaman. Pregúntame lo que quieras. Tenemos tiempo para tres preguntas."
    $ dream_order = []
    while len(dream_order) < 3:
        menu:
            "¿Qué le preguntas?"
            "¿Desde cuándo está aquí?" if "historia" not in dream_order:
                $ dream_order.append("historia")
                sm "Nací capa sobre capa, hace mucho tiempo. La última vez que desperté con fuerza fue hace unos cinco siglos."
            "¿Cómo es usted por dentro?" if "estructura" not in dream_order:
                $ dream_order.append("estructura")
                sm "Muy abajo guardo roca fundida. Cuando sube, busca el camino por mi chimenea hasta el cráter."
            "¿Es peligroso vivir cerca de usted?" if "peligros" not in dream_order:
                $ dream_order.append("peligros")
                sm "Si despierto, puedo lanzar ceniza, y por mis quebradas pueden bajar ríos de lodo. Pero no despierto sin avisar."
            "¿Le molesta lo que hacemos los humanos?" if "contaminacion" not in dream_order:
                $ dream_order.append("contaminacion")
                sm "A veces encuentro plásticos en mis laderas. La montaña, el agua y el aire se cuidan entre todos."
    sm "Ahora te toca a ti. Te diré algunas situaciones: dime qué harías."
    $ g = WhatIfGame()
    $ quick_menu = False
    call screen mg_whatif(g)
    $ quick_menu = True
    $ _s = _return
    scene expression Solid("#0d0b10")
    sm "No soy tu enemigo, Miguel. Soy parte de este lugar. Conóceme, respétame y cuéntale a otros lo que aprendiste."
    "La voz se apaga… y Miguel despierta."
    return _s

label ch7:
    $ show_bg("bg_sachaca", "afternoon", crop=(1500, 0, 1920, 1080))
    $ provisional()
    "Es el último día. Antes de ir al terminal, Miguel repasa con Valentina y Jair las fotos de la semana."
    v "¡Juguemos con las fotos! Hay que encontrar las parejas."
    $ g = MemoryGame()
    $ quick_menu = False
    call screen mg_memory(g)
    $ quick_menu = True
    $ _s = _return
    $ show_bg("bg_sachaca", "afternoon", crop=(1500, 0, 1920, 1080))
    j "Escríbenos desde Huaraz. Y manda fotos de los nevados."
    v "Toma: te dibujé el Misti para que no lo olvides."
    return _s

label epilogue:
    $ quick_menu = True
    $ show_bg("bg_terminal")
    a "Vuelve en las próximas vacaciones, ¿sí? Esta casa también es tuya."
    m "Te lo prometo, papá."
    "El bus arranca. Por la ventana, Miguel ve alejarse la ciudad blanca."
    if "peligros" in dream_order:
        mth "Allá se queda el Misti. No es un enemigo: es un vecino al que hay que conocer."
    else:
        mth "Allá se queda el Misti, respirando despacio, mirando crecer la ciudad."
    if total_stars() >= 18:
        "En Huaraz, Miguel será el experto en volcanes de su salón."
    else:
        "En Huaraz, Miguel tendrá muchas historias que contar."
    scene expression Solid("#0b0b0e")
    $ quick_menu = False
    centered "{size=+20}{font=fonts/Cinzel-700.ttf}Fin{/font}{/size}\n\n{size=-4}Recuerdos de mi visita al Señor Misti — prototipo{/size}"
    return
