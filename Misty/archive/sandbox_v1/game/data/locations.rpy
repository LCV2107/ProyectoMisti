## =============================================================================
## data/locations.rpy — Lugares de Arequipa
## =============================================================================
##
## origin: "original"   lugar documentado en el cuento
##         "verificar"  previsto por la instrucción; confirmar si aparece en el cuento
##         "ampliacion" espacio creado para la adaptación
## Descripciones provisionales.

init -14 python:

    register_location("casa", "Casa de Agustín",
        "La casa de tu papá: un patio pequeño, macetas y una ventana desde la que se ve el Misti. "
        "Aquí se conversa, se descansa y se prepara la excursión.",
        origin="original", unlock=None,
        people=[("agustin", 1, 7, ("afternoon", "evening")),
                ("agustin", 4, 4, ("morning",)), ("agustin", 7, 7, ("morning",))])

    register_location("plaza", "Plaza de Armas",
        "El corazón de la ciudad. Portales, palomas, la catedral de piedra blanca y, al fondo, "
        "el volcán vigilando.",
        origin="verificar", unlock=None,
        lock_reason="Todavía no has salido a la ciudad",
        people=[("jair", 2, 4, ("afternoon",)), ("valentina", 4, 7, ("morning", "afternoon", "evening")),
                ("jair", 6, 7, ("morning", "afternoon"))])

    register_location("santa_catalina", "Monasterio de Santa Catalina",
        "Calles estrechas, muros pintados de colores intensos y patios silenciosos construidos con sillar.",
        origin="verificar", unlock=None, periods=("morning", "afternoon"),
        lock_reason="Alguien tendrá que mostrarte el camino",
        closed_reason="El monasterio ya cerró por hoy",
        people=[("valentina", 3, 3, ("morning",))])

    register_location("sachaca", "Mirador de Sachaca",
        "Una torre de sillar sobre la campiña. Desde arriba se ve toda la ciudad y los volcanes que la rodean.",
        origin="verificar", unlock=None, periods=("morning", "afternoon"),
        lock_reason="Alguien tendrá que mostrarte el camino",
        closed_reason="Ya oscureció; desde el mirador no se vería nada",
        people=[("jair", 3, 3, ("morning",)), ("jair", 4, 7, ("morning", "afternoon"))])

    register_location("tienda", "Mercado del barrio",
        "Puestos de frutas, panes, ropa de abrigo y un quiosco lleno de mapas y revistas.",
        origin="ampliacion", unlock=None, periods=("morning", "afternoon"),
        lock_reason="Todavía no conoces el barrio",
        closed_reason="Los puestos ya cerraron")

    register_location("sabandia", "Molino de Sabandía",
        "Un antiguo molino de piedra entre andenes verdes, acequias y sauces, a las afueras de la ciudad.",
        origin="verificar", unlock=(("flag", "sabandia_invite"),), periods=("morning", "afternoon"),
        lock_reason="Queda lejos. Quizá alguien te proponga ir",
        closed_reason="Es tarde para ir hasta la campiña")

    register_location("picanteria", "Picantería",
        "Una picantería tradicional: mesas largas, cocina a leña y platos para compartir.",
        origin="verificar", unlock=None, periods=("afternoon", "evening"),
        lock_reason="Nadie te ha invitado todavía",
        closed_reason="Las picanterías abren a partir del mediodía")

    register_location("misti", "Volcán Misti",
        "Escenario especial de la excursión. Solo se visita con Agustín durante su capítulo.",
        origin="original", unlock=None, hidden=True)
