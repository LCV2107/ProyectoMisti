## =============================================================================
## story/places/sachaca.rpy — Mirador de Sachaca
## =============================================================================

label ev_c_jair_mirador:
    $ provisional()
    "Jair sube la escalera de la torre de dos en dos. Arriba, la ciudad se extiende hasta los cerros."
    j "Mira. Esos son los tres: el Chachani, el más alto; el Misti, en el centro; y el Pichu Pichu, el más gastado."
    m "El Misti tiene la forma más perfecta."
    j "Porque es el más joven. Los otros han perdido forma con el tiempo."
    j "Oye, ¿ya fuiste a Sabandía? Hay un molino antiguo. Deberías ir."
    return

label ev_c_jair_secreto:
    $ provisional()
    j "Te quería contar algo. Cuando era chico, me daba mucho miedo el Misti. Pensaba que iba a explotar en cualquier momento."
    if knows("riesgos_volcanicos") or knows("monitoreo_volcanico"):
        m "A mí me explicaron que lo vigilan todo el tiempo, y que un volcán avisa antes de despertar."
        j "Sí... ahora lo sé. Por eso empecé a fotografiarlo. Entenderlo me quitó el miedo."
    else:
        m "¿Y ahora?"
        j "Ahora lo fotografío. Cuanto más lo conozco, menos miedo le tengo."
    return

label ev_e_sachaca_volcanes:
    $ provisional()
    "Desde lo alto del mirador, Miguel ve la ciudad rodeada de volcanes."
    "Un panel identifica las siluetas: el Chachani, el Misti y el Pichu Pichu."
    mth "La ciudad está en medio de los tres, como en un abrazo."
    return
