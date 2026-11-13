## =============================================================================
## core/state.rpy — Estado de la partida y máquina de estados narrativa
## =============================================================================
##
## Todo lo que cambia durante una partida se declara con `default`. Así Ren'Py
## lo guarda con la partida y lo restaura correctamente en el rollback.
## Los catálogos (eventos, lugares, objetos...) se definen en `init python` y
## NO se modifican durante el juego: no forman parte del guardado.
##
## Nunca se usa `persistent` para el estado normal de una partida.

## --- Estado narrativo y calendario ------------------------------------------
default story_state = "arrival"     # ver STORY_STATES
default cal_day = 1                 # 1..CAL_DAYS
default cal_period = 0              # índice en PERIODS (0 mañana, 1 tarde, 2 noche)
default time_token = 0              # nº de periodos consumidos desde el inicio

## --- Progreso -----------------------------------------------------------------
default events_done = set()         # ids de eventos completados
default flags = set()               # marcas narrativas sueltas
default decisions = {}              # decision_id -> opción elegida
default history_log = []            # [(día, periodo, event_id)] — auditoría

## --- Recursos -----------------------------------------------------------------
default inventory = []              # ids de objeto, en orden de obtención
default knowledge = []              # ids de tema, en orden de descubrimiento
default relationships = {"valentina": 0, "jair": 0, "agustin": 0}
default eco_actions = []            # decisiones de cuidado ambiental

## --- Diario -------------------------------------------------------------------
default journal_entries = []        # acontecimientos
default memories = []               # recuerdos destacados
default char_notes = []             # notas sobre personajes
default visited = []                # lugares visitados

## --- Navegación y jornada ----------------------------------------------------
default unlocked_locations = set()
default current_location = None
default today_log = []              # event_ids completados hoy (resumen)
default day_snapshot = {}           # estado al empezar el día (para el resumen)


init -20 python:

    STORY_STATES = (
        "arrival",
        "city_exploration",
        "volcano_preparation",
        "misti_excursion",
        "misti_dream",
        "post_misti",
        "farewell",
        "completed",
    )

    STATE_NAMES = {
        "arrival": "Llegada",
        "city_exploration": "Conociendo Arequipa",
        "volcano_preparation": "Preparando la excursión",
        "misti_excursion": "Excursión al Misti",
        "misti_dream": "El sueño",
        "post_misti": "Después del Misti",
        "farewell": "Despedida",
        "completed": "Fin",
    }

    ## Transiciones válidas. Cualquier otra se considera un error de diseño.
    STATE_TRANSITIONS = {
        "arrival": ("city_exploration",),
        "city_exploration": ("volcano_preparation",),
        "volcano_preparation": ("misti_excursion",),
        "misti_excursion": ("misti_dream",),
        "misti_dream": ("post_misti",),
        "post_misti": ("farewell",),
        "farewell": ("completed",),
        "completed": (),
    }

    ## Estados en los que el jugador puede explorar libremente.
    EXPLORATION_STATES = ("city_exploration", "volcano_preparation", "post_misti")

    class GameLogicError(Exception):
        """Error de diseño o de lógica detectado en tiempo de ejecución."""
        pass

    def set_story_state(new):
        global story_state
        if new == story_state:
            return
        if new not in STORY_STATES:
            raise GameLogicError("Estado narrativo desconocido: %r" % new)
        if new not in STATE_TRANSITIONS[story_state]:
            raise GameLogicError("Transición no válida: %s -> %s" % (story_state, new))
        story_state = new

    def flag(name):
        return name in flags

    def set_flag(name):
        flags.add(name)

    def record_decision(decision_id, option):
        """Registra una decisión del jugador. Una decisión solo se registra una vez."""
        if decision_id not in decisions:
            decisions[decision_id] = option

    def decision(decision_id, default=None):
        return decisions.get(decision_id, default)
