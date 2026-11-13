## =============================================================================
## core/events.rpy — Registro centralizado de eventos
## =============================================================================
##
## Tres responsabilidades separadas:
##   1. Disponibilidad  -> event_status()          (no modifica nada)
##   2. Ejecución       -> label run_event (core/loop.rpy) llama al label del evento
##   3. Consecuencias   -> finish_event() / apply_effects()
##
## Condiciones (prerequisites) — tuplas:
##   ("state", s1, s2...)      estado narrativo actual entre los dados
##   ("done", eid) / ("not_done", eid)
##   ("knows", kid) / ("not_knows", kid)
##   ("has", item) / ("not_has", item)
##   ("flag", f) / ("not_flag", f)
##   ("rel", personaje, mínimo)
##   ("any", cond1, cond2...)  se cumple si se cumple alguna
##
## Efectos — tuplas:
##   ("item", id) ("remove_item", id) ("know", kid) ("rel", personaje, delta)
##   ("flag", f) ("eco", id) ("journal", id) ("memory", id) ("note", id)
##   ("unlock", location_id)

init -15 python:

    EVENTS = {}
    EVENT_CATEGORIES = ("main", "character", "exploration", "educational", "optional", "ending")
    ORIGINS = {
        "original": "Acontecimiento del cuento",
        "ampliacion": "Ampliación narrativa",
        "mecanica": "Mecánica del videojuego",
        "verificar": "Por verificar con el texto del cuento",
    }

    def register_event(event_id, title, label_id=None, location_id=None,
                       day_min=1, day_max=7, allowed_periods=("morning", "afternoon", "evening"),
                       prerequisites=(), time_cost=1, priority=50, repeatable=False,
                       completed_flag=None, effects=(), category="optional",
                       states=None, enter_state=None, excludes=(), origin="ampliacion",
                       hint=None, summary="", hotspot=None):
        if event_id in EVENTS:
            raise GameLogicError("Evento duplicado: %s" % event_id)
        if category not in EVENT_CATEGORIES:
            raise GameLogicError("Categoría desconocida en %s: %s" % (event_id, category))
        if states is None:
            states = EXPLORATION_STATES
        EVENTS[event_id] = {
            "event_id": event_id,
            "title": title,
            "label_id": label_id or ("ev_" + event_id),
            "location_id": location_id,
            "day_min": day_min,
            "day_max": day_max,
            "allowed_periods": tuple(allowed_periods),
            "prerequisites": tuple(prerequisites),
            "time_cost": time_cost,
            "priority": priority,
            "repeatable": repeatable,
            "completed_flag": completed_flag or ("done_" + event_id),
            "effects": tuple(effects),
            "category": category,
            "states": tuple(states),
            "enter_state": enter_state,
            "excludes": tuple(excludes),
            "origin": origin,
            "hint": hint,
            "summary": summary,
            ## Zona clicable de la panorámica (objeto o personaje). Ver data/scenes.rpy.
            "hotspot": (hotspot,) if isinstance(hotspot, str) else tuple(hotspot or ()),
        }

    # ------------------------------------------------------------------ condiciones

    def _rel_word(who):
        return CHAR_NAMES.get(who, who)

    def check_condition(c):
        """Devuelve (cumple, motivo_si_no)."""
        kind = c[0]
        if kind == "state":
            return (story_state in c[1:], "Todavía no es el momento")
        if kind == "done":
            return (c[1] in events_done, "Antes: «%s»" % EVENTS[c[1]]["title"])
        if kind == "not_done":
            return (c[1] not in events_done, "Ya elegiste otra opción")
        if kind == "knows":
            return (c[1] in knowledge, "Necesitas saber más sobre «%s»" % KNOWLEDGE[c[1]]["title"])
        if kind == "not_knows":
            return (c[1] not in knowledge, "Ya lo sabes")
        if kind == "has":
            return (c[1] in inventory, "Necesitas: %s" % ITEMS[c[1]]["name"])
        if kind == "not_has":
            return (c[1] not in inventory, "Ya lo tienes")
        if kind == "flag":
            return (c[1] in flags, "Todavía no")
        if kind == "not_flag":
            return (c[1] not in flags, "Ya no es posible")
        if kind == "rel":
            return (relationships.get(c[1], 0) >= c[2], "Necesitas más confianza con %s" % _rel_word(c[1]))
        if kind == "any":
            reasons = []
            for sub in c[1:]:
                ok, why = check_condition(sub)
                if ok:
                    return (True, "")
                reasons.append(why)
            return (False, reasons[0] if reasons else "No disponible")
        raise GameLogicError("Condición desconocida: %r" % (c,))

    def check_conditions(conds):
        for c in conds:
            ok, why = check_condition(c)
            if not ok:
                return (False, why)
        return (True, "")

    # ------------------------------------------------------------------ disponibilidad

    def event_status(eid):
        """
        Estado de un evento ahora mismo, sin modificar nada:
          "available" se puede hacer
          "locked"    visible pero no disponible (con motivo)
          "done"      ya realizado (no repetible)
          "hidden"    no debe mostrarse
        """
        ev = EVENTS[eid]
        if not ev["repeatable"] and eid in events_done:
            return ("done", "Realizado")
        if story_state not in ev["states"]:
            return ("hidden", "")
        if cal_day < ev["day_min"] or cal_day > ev["day_max"]:
            return ("hidden", "")
        for other in ev["excludes"]:
            if other in events_done:
                return ("hidden", "")
        if ev["category"] == "main":
            # Los eventos principales solo los lanza el calendario.
            return ("hidden", "")
        if ev["location_id"] is not None:
            lst, why = location_status(ev["location_id"])
            if lst != "open":
                return ("locked", why)
        ok, why = check_conditions(ev["prerequisites"])
        if not ok:
            return ("locked", ev["hint"] or why)
        if current_period() not in ev["allowed_periods"]:
            names = " o ".join(PERIOD_NAMES[p].lower() for p in ev["allowed_periods"])
            return ("locked", "Disponible por la %s" % names if len(ev["allowed_periods"]) == 1
                    else "Disponible: %s" % names)
        if ev["time_cost"] > 0 and slot() != "free":
            return ("locked", "No hay tiempo libre ahora")
        if ev["time_cost"] > free_periods_left():
            return ("locked", "No queda tiempo suficiente hoy")
        return ("available", "")

    def location_events(lid, hotspot=None):
        """Eventos visibles de un lugar (o de un hotspot): [(eid, status, motivo)], por prioridad."""
        out = []
        for eid, ev in EVENTS.items():
            if ev["location_id"] != lid:
                continue
            if hotspot is not None and hotspot not in ev["hotspot"]:
                continue
            st, why = event_status(eid)
            if st != "hidden":
                out.append((eid, st, why))
        order = {"available": 0, "locked": 1, "done": 2}
        out.sort(key=lambda t: (order[t[1]], -EVENTS[t[0]]["priority"], t[0]))
        return out

    def available_events(lid):
        return [eid for (eid, st, _w) in location_events(lid) if st == "available"]

    # ------------------------------------------------------------------ consecuencias

    def apply_effect(e):
        kind = e[0]
        if kind == "item":
            give_item(e[1])
        elif kind == "remove_item":
            remove_item(e[1])
        elif kind == "know":
            learn(e[1])
        elif kind == "rel":
            rel_add(e[1], e[2])
        elif kind == "flag":
            flags.add(e[1])
        elif kind == "eco":
            if e[1] not in eco_actions:
                eco_actions.append(e[1])
        elif kind == "journal":
            add_journal(e[1])
        elif kind == "memory":
            add_memory(e[1])
        elif kind == "note":
            add_note(e[1])
        elif kind == "unlock":
            unlock_location(e[1])
        else:
            raise GameLogicError("Efecto desconocido: %r" % (e,))

    def apply_effects(effects):
        for e in effects:
            apply_effect(e)

    def begin_event(eid, forced=False):
        """Comprueba y prepara la ejecución. Devuelve True si puede ejecutarse."""
        ev = EVENTS[eid]
        if forced:
            if ev["category"] != "main":
                raise GameLogicError("Solo los eventos principales se fuerzan: %s" % eid)
            if story_state not in ev["states"]:
                raise GameLogicError("%s requiere estado %s y el estado es %s"
                                     % (eid, ev["states"], story_state))
        else:
            st, why = event_status(eid)
            if st != "available":
                return False
        if ev["enter_state"]:
            set_story_state(ev["enter_state"])
        return True

    def finish_event(eid):
        """Registra las consecuencias y consume el tiempo del evento (una sola vez)."""
        ev = EVENTS[eid]
        first_time = eid not in events_done
        if first_time or ev["repeatable"]:
            if first_time:
                apply_effects(ev["effects"])
            events_done.add(eid)
            flags.add(ev["completed_flag"])
            today_log.append(eid)
            history_log.append((cal_day, current_period(), eid))
        for _i in range(ev["time_cost"]):
            consume_period()
