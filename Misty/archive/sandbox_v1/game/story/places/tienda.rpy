## =============================================================================
## story/places/tienda.rpy — Mercado del barrio (espacio de la adaptación)
## =============================================================================

label ev_e_tienda_provisiones:
    $ provisional()
    "Miguel recorre los puestos con una lista: agua y algo de comer para el sábado."
    "La señora del puesto le ofrece frutas secas, pan y chocolate."
    menu:
        "¿Cómo llevas el agua?"
        "Comprar una botella reutilizable y llenarla":
            $ record_decision("water_bottle", "reutilizable")
            $ eco_actions.append("botella_reutilizable") if "botella_reutilizable" not in eco_actions else None
            "La señora sonríe: «Así no queda plástico en el cerro»."
        "Comprar varias botellas de plástico":
            $ record_decision("water_bottle", "plastico")
            "Las botellas pesan, pero cumplen. Habrá que bajarlas vacías de la montaña."
    return

label ev_e_tienda_abrigo:
    $ provisional()
    "En un puesto de ropa, el vendedor le muestra casacas y gorros."
    "«¿Al Misti? Lleva abrigo aunque aquí haga calor. Allá arriba el frío llega de golpe, y el sol quema más de lo que parece»."
    "«Y sube despacio, tomando agua. Con la altura, el cuerpo se cansa antes»."
    return

label ev_o_tienda_mapa:
    $ provisional()
    "En el quiosco hay un mapa de la ciudad y los volcanes cercanos. Miguel lo compra con sus ahorros."
    return
