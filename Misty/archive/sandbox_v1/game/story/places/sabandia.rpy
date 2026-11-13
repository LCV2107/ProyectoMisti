## =============================================================================
## story/places/sabandia.rpy — Molino de Sabandía
## =============================================================================

label ev_e_sabandia_molino:
    $ provisional()
    "El molino de piedra está rodeado de andenes verdes y acequias que corren entre los sembríos."
    "El sonido del agua le recuerda a Miguel los ríos de Huaraz."
    "Junto a una acequia hay bolsas y botellas atascadas entre las piedras."
    menu:
        "Sacar la basura de la acequia":
            $ record_decision("sabandia_basura", "recogida")
            $ eco_actions.append("sabandia_basura") if "sabandia_basura" not in eco_actions else None
            "Miguel saca las botellas con cuidado y las lleva a un tacho. El agua vuelve a correr limpia."
        "Seguir paseando":
            $ record_decision("sabandia_basura", "ignorada")
            "Miguel sigue el camino entre los sauces."
    "Un letrero pide cuidar el agua y los andenes: llevan siglos alimentando a la ciudad."
    return
