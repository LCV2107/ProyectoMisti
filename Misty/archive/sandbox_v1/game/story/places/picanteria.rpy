## =============================================================================
## story/places/picanteria.rpy — Picantería
## =============================================================================

label ev_e_picanteria:
    $ provisional()
    "La picantería está llena. Huele a leña y a ají."
    if cal_date().weekday() == 6:
        a "Hoy es domingo, así que toca adobo. Es tradición en Arequipa."
        "El plato llega humeante, con pan para mojar en el caldo."
    else:
        a "Tienes que probar el rocoto relleno. Pica, ¿eh?"
        m "¡Pica muchísimo!"
    a "Las picanterías son parte de la historia de la ciudad. Aquí se juntan las familias a conversar durante horas."
    return

label ev_c_picanteria_amigos:
    $ provisional()
    "Miguel invita a Valentina y Jair a la picantería. Agustín se encarga de la cuenta."
    v "¡Yo quiero probar de todo!"
    j "Yo no pienso tocar el rocoto."
    "Comparten platos, risas y planes. Por un rato, nadie piensa en la hora."
    return
