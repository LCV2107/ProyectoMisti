## =============================================================================
## core/calendar.rpy — Calendario de siete días y periodos discretos
## =============================================================================
##
## El calendario es configurable: la fecha de inicio y el plan de cada día se
## definen aquí. Las escenas nunca escriben fechas a mano: usan cal_date_text().
##
## Cada periodo de cada día es:
##   "free"     -> exploración libre (el jugador elige actividades)
##   "closed"   -> no jugable (se salta automáticamente)
##   <event_id> -> evento principal obligatorio que ocupa ese periodo

init -20 python:
    import datetime

    PERIODS = ("morning", "afternoon", "evening")
    PERIOD_NAMES = {"morning": "Mañana", "afternoon": "Tarde", "evening": "Noche"}

    ## Fecha de referencia provisional (decisión de adaptación, no del cuento).
    CAL_START = datetime.date(2027, 8, 10)
    CAL_DAYS = 7

    _WEEKDAYS = ("lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo")
    _MONTHS = ("enero", "febrero", "marzo", "abril", "mayo", "junio", "julio",
               "agosto", "septiembre", "octubre", "noviembre", "diciembre")

    DAY_PLAN = {
        1: {"title": "Llegada",
            "morning": "m_arrival", "afternoon": "free", "evening": "m_d1_dinner"},
        2: {"title": "Primer recorrido",
            "morning": "m_meet_friends", "afternoon": "free", "evening": "free"},
        3: {"title": "Amistades y aprendizaje",
            "morning": "free", "afternoon": "m_volcano_lesson", "evening": "free"},
        4: {"title": "Preparación",
            "morning": "free", "afternoon": "m_planning", "evening": "m_backpack"},
        5: {"title": "Excursión al Misti",
            "morning": "m_excursion", "afternoon": "m_excursion_return", "evening": "m_dream"},
        6: {"title": "El Señor Misti y Arequipa",
            "morning": "m_wake", "afternoon": "free", "evening": "free"},
        7: {"title": "Despedida",
            "morning": "free", "afternoon": "m_farewell", "evening": "closed"},
    }

    ## Horas de referencia del cuento, para mostrarlas en pantalla.
    SLOT_TIME_NOTES = {
        (5, "morning"): "Salida a las 6:00 a. m.",
        (7, "afternoon"): "Bus a Huaraz a las 2:00 p. m.",
    }

    def cal_date(day=None):
        if day is None:
            day = cal_day
        return CAL_START + datetime.timedelta(days=day - 1)

    def cal_date_text(day=None, short=False):
        d = cal_date(day)
        wd = _WEEKDAYS[d.weekday()]
        if short:
            return "%s %d %s" % (wd[:3].capitalize(), d.day, _MONTHS[d.month - 1][:3])
        return "%s %d de %s" % (wd.capitalize(), d.day, _MONTHS[d.month - 1])

    def current_period():
        return PERIODS[min(cal_period, len(PERIODS) - 1)]

    def period_name(period=None):
        return PERIOD_NAMES[period or current_period()]

    def slot(day=None, period=None):
        day = cal_day if day is None else day
        period = current_period() if period is None else period
        return DAY_PLAN.get(day, {}).get(period, "closed")

    def free_periods_left():
        """Periodos libres que quedan hoy, contando el actual."""
        return sum(1 for p in PERIODS[cal_period:] if slot(cal_day, p) == "free")

    def slot_position(day, period):
        return (day - 1) * len(PERIODS) + PERIODS.index(period)

    def next_main_event():
        """(día, periodo, event_id) del próximo evento principal pendiente."""
        here = slot_position(cal_day, current_period())
        for d in range(cal_day, CAL_DAYS + 1):
            for p in PERIODS:
                s = slot(d, p)
                if s not in ("free", "closed") and s not in events_done:
                    if slot_position(d, p) >= here:
                        return (d, p, s)
        return None

    ## --- Avance del tiempo (solo lo llaman los labels de core/loop.rpy) -------

    def consume_period():
        """Consume exactamente un periodo. Única función que avanza el reloj."""
        global cal_period, time_token
        if cal_period >= len(PERIODS):
            raise GameLogicError("Se intentó consumir un periodo con el día ya terminado.")
        cal_period += 1
        time_token += 1

    def take_day_snapshot():
        global day_snapshot
        day_snapshot = {
            "knowledge": list(knowledge),
            "inventory": list(inventory),
            "relationships": dict(relationships),
            "memories": list(memories),
        }

    def start_next_day():
        global cal_day, cal_period, today_log, current_location
        if cal_day >= CAL_DAYS:
            raise GameLogicError("No hay más días en el calendario.")
        cal_day += 1
        cal_period = 0
        today_log = []
        current_location = None
        take_day_snapshot()
