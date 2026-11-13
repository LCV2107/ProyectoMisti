## =============================================================================
## core/testing.rpy — Verificación: invariantes, validación del catálogo,
##                    autojugador determinista y exportación de documentación
## =============================================================================
##
## Nada de esto se usa en una partida normal (mt_autoplay es None).
## Entradas de prueba (lanzar con RenForge: renforge_jump <label>):
##   mt_test_lazy     completa la historia sin ninguna actividad opcional
##   mt_test_explore  elige actividades de forma determinista (semilla 1)
##   mt_test_explore2 / mt_test_explore3   otras semillas
##   mt_test_greedy   prioriza actividades de personajes (relaciones altas)

default mt_autoplay = None

init -10 python:
    import zlib, json, os

    # ----------------------------------------------------------- invariantes

    def check_invariants():
        """Se ejecuta en cada vuelta del bucle. Lanza GameLogicError si algo falla."""
        problems = []
        if story_state not in STORY_STATES:
            problems.append("estado narrativo inválido: %r" % story_state)
        if not (1 <= cal_day <= CAL_DAYS):
            problems.append("día fuera de rango: %r" % cal_day)
        if not (0 <= cal_period <= len(PERIODS)):
            problems.append("periodo fuera de rango: %r" % cal_period)
        expected = (cal_day - 1) * len(PERIODS) + cal_period
        if time_token != expected:
            problems.append("reloj incoherente: token=%d esperado=%d (¿periodo consumido dos veces?)"
                            % (time_token, expected))
        here = (cal_day - 1) * len(PERIODS) + cal_period
        for d in range(1, CAL_DAYS + 1):
            for p in PERIODS:
                s = slot(d, p)
                if s in ("free", "closed"):
                    continue
                if slot_position(d, p) < here and s not in events_done:
                    problems.append("evento obligatorio %s no se ejecutó (día %d, %s)" % (s, d, p))
        for w, val in relationships.items():
            if not (0 <= val <= REL_MAX):
                problems.append("relación fuera de rango: %s=%r" % (w, val))
        for name, lst in (("inventory", inventory), ("knowledge", knowledge), ("memories", memories),
                          ("journal_entries", journal_entries), ("char_notes", char_notes),
                          ("visited", visited), ("eco_actions", eco_actions)):
            if len(lst) != len(set(lst)):
                problems.append("duplicados en %s" % name)
        for eid in events_done:
            if eid not in EVENTS:
                problems.append("evento desconocido completado: %s" % eid)
            elif not EVENTS[eid]["repeatable"]:
                n = sum(1 for h in history_log if h[2] == eid)
                if n != 1:
                    problems.append("evento no repetible %s ejecutado %d veces" % (eid, n))
        for eid, ev in EVENTS.items():
            if eid in events_done:
                for other in ev["excludes"]:
                    if other in events_done:
                        problems.append("eventos excluyentes ambos realizados: %s / %s" % (eid, other))
        if problems:
            raise GameLogicError("Invariantes rotos:\n- " + "\n- ".join(problems))
        return True

    # ----------------------------------------------------------- validación estática

    _COND_REFS = {"done": "event", "not_done": "event", "knows": "knowledge", "not_knows": "knowledge",
                  "has": "item", "not_has": "item", "flag": None, "not_flag": None,
                  "rel": "rel", "state": "state", "any": "any"}
    _EFFECT_REFS = {"item": "item", "remove_item": "item", "know": "knowledge", "rel": "rel",
                    "flag": None, "eco": None, "journal": "journal", "memory": "memory",
                    "note": "note", "unlock": "location"}

    def _ref_ok(kind, value):
        return {
            "event": lambda x: x in EVENTS, "knowledge": lambda x: x in KNOWLEDGE,
            "item": lambda x: x in ITEMS, "rel": lambda x: x in ("valentina", "jair", "agustin"),
            "state": lambda x: x in STORY_STATES, "journal": lambda x: x in JOURNAL_TEXT,
            "memory": lambda x: x in MEMORY_TEXT, "note": lambda x: x in CHAR_NOTES,
            "location": lambda x: x in LOCATIONS,
        }[kind](value)

    def _check_cond_refs(where, c, out):
        kind = c[0]
        if kind not in _COND_REFS:
            out.append("%s: condición desconocida %r" % (where, c)); return
        ref = _COND_REFS[kind]
        if ref == "any":
            for sub in c[1:]:
                _check_cond_refs(where, sub, out)
        elif ref == "state":
            for s in c[1:]:
                if s not in STORY_STATES:
                    out.append("%s: estado desconocido %r" % (where, s))
        elif ref and not _ref_ok(ref, c[1]):
            out.append("%s: referencia inexistente %r" % (where, c))

    def validate_catalog():
        """Comprobaciones estáticas. Devuelve la lista de problemas (vacía = OK)."""
        out = []
        # Etiquetas de eventos
        for eid, ev in EVENTS.items():
            if not renpy.has_label(ev["label_id"]):
                out.append("%s: el label %s no existe" % (eid, ev["label_id"]))
            if ev["location_id"] is not None and ev["location_id"] not in LOCATIONS:
                out.append("%s: lugar inexistente %s" % (eid, ev["location_id"]))
            for c in ev["prerequisites"]:
                _check_cond_refs(eid, c, out)
            for e in ev["effects"]:
                if e[0] not in _EFFECT_REFS:
                    out.append("%s: efecto desconocido %r" % (eid, e))
                elif _EFFECT_REFS[e[0]] and not _ref_ok(_EFFECT_REFS[e[0]], e[1]):
                    out.append("%s: efecto con referencia inexistente %r" % (eid, e))
            for other in ev["excludes"]:
                if other not in EVENTS:
                    out.append("%s: excluye un evento inexistente %s" % (eid, other))
                elif eid not in EVENTS[other]["excludes"]:
                    out.append("%s: exclusión no simétrica con %s" % (eid, other))
            for s in ev["states"]:
                if s not in STORY_STATES:
                    out.append("%s: estado desconocido %s" % (eid, s))
        for lid, loc in LOCATIONS.items():
            for c in (loc["unlock"] or ()):
                _check_cond_refs("lugar " + lid, c, out)

        # Calendario: cada evento principal aparece exactamente una vez
        seen = {}
        for d in range(1, CAL_DAYS + 1):
            for p in PERIODS:
                s = slot(d, p)
                if s in ("free", "closed"):
                    continue
                if s not in EVENTS:
                    out.append("calendario día %d %s: evento inexistente %s" % (d, p, s)); continue
                if EVENTS[s]["category"] != "main":
                    out.append("calendario: %s no es un evento principal" % s)
                if s in seen:
                    out.append("calendario: %s programado dos veces" % s)
                seen[s] = (d, p)
        for eid, ev in EVENTS.items():
            if ev["category"] == "main" and eid not in seen:
                out.append("evento principal %s sin hueco en el calendario" % eid)

        # Cadena de estados narrativos en el orden del calendario
        state = "arrival"
        for d in range(1, CAL_DAYS + 1):
            for p in PERIODS:
                s = slot(d, p)
                if s not in EVENTS:
                    continue
                ev = EVENTS[s]
                if state not in ev["states"]:
                    out.append("estado: %s requiere %s pero llegaría con %s" % (s, ev["states"], state))
                if ev["enter_state"]:
                    if ev["enter_state"] not in STATE_TRANSITIONS.get(state, ()):
                        out.append("estado: transición inválida %s -> %s en %s" % (state, ev["enter_state"], s))
                    state = ev["enter_state"]
        if "completed" not in STATE_TRANSITIONS.get(state, ()):
            out.append("estado: el último estado (%s) no puede pasar a completed" % state)

        # Alcanzabilidad de eventos opcionales
        for eid, ev in EVENTS.items():
            if ev["category"] == "main":
                continue
            loc = LOCATIONS.get(ev["location_id"])
            ok = False
            for d in range(ev["day_min"], ev["day_max"] + 1):
                for p in ev["allowed_periods"]:
                    if slot(d, p) != "free":
                        continue
                    if loc and (p not in loc["periods"] or not (loc["day_min"] <= d <= loc["day_max"])):
                        continue
                    ok = True
            if not ok:
                out.append("%s: inalcanzable (ningún periodo libre compatible)" % eid)
            if not loc or loc["hidden"]:
                out.append("%s: un evento opcional necesita un lugar visible" % eid)

        # Hotspots: cada actividad tiene una zona clicable que existe en su escena
        for eid, ev in EVENTS.items():
            if ev["category"] == "main":
                continue
            sc = SCENES.get(ev["location_id"])
            if sc is None:
                out.append("%s: el lugar %s no tiene escena visual" % (eid, ev["location_id"])); continue
            if not ev["hotspot"]:
                out.append("%s: sin hotspot en la panorámica" % eid)
            ids = [o["id"] for o in sc["objects"]] + list(sc["people_pos"].keys())
            for h in ev["hotspot"]:
                if h not in ids:
                    out.append("%s: hotspot %s no existe en la escena %s" % (eid, h, ev["location_id"]))
        for lid, loc in LOCATIONS.items():
            if not loc["hidden"] and lid not in MAP_POS:
                out.append("lugar %s sin posición en el mapa" % lid)
            if not loc["hidden"] and lid not in SCENES:
                out.append("lugar %s sin panorámica" % lid)

        # Cada lugar visible tiene alguna actividad
        for lid, loc in LOCATIONS.items():
            if not loc["hidden"] and not any(ev["location_id"] == lid and ev["category"] != "main"
                                             for ev in EVENTS.values()):
                out.append("lugar %s sin actividades" % lid)
        return out

    # ----------------------------------------------------------- autojugador

    def _stable_index(key, n):
        return zlib.crc32(key.encode("utf-8")) % n

    def autoplay_decide():
        """Decide la siguiente acción en modo prueba (se ejecuta en un label)."""
        ap = mt_autoplay
        ap["steps"] += 1
        if ap["steps"] > 2000:
            raise GameLogicError("Autojugador: demasiados pasos (¿bucle sin salida?)")
        if ap["policy"] == "lazy":
            return ("rest",)
        cands = []
        for lid in LOCATIONS:
            if location_status(lid)[0] != "open":
                continue
            for eid in available_events(lid):
                cands.append((lid, eid))
        if not cands:
            return ("rest",)
        if ap["policy"] == "greedy":
            def score(t):
                ev = EVENTS[t[1]]
                return (ev["category"] == "character", ev["time_cost"] == 0, ev["priority"], t[1])
            lid, eid = max(cands, key=score)
        else:
            cands.sort()
            # 1 de cada 6 veces deja pasar el tiempo, para variar los recorridos
            k = _stable_index("%s|%d|%d|%d" % (ap["seed"], time_token, len(history_log), ap["steps"]),
                              len(cands) + 1 + len(cands) // 5)
            if k >= len(cands):
                return ("rest",)
            lid, eid = cands[k]
        return ("event_at", lid, eid)

    def autoplay_choice(items):
        """Acción de la elección automática en la pantalla choice (determinista)."""
        enabled = [i for i in items if i.action is not None]
        if not enabled:
            return None
        ap = mt_autoplay
        if ap["policy"] == "lazy":
            pick = enabled[-1] if ap.get("menu") == "last" else enabled[0]
        else:
            key = "%s|%s|%d|%d" % (ap["seed"], "|".join(i.caption for i in enabled),
                                   time_token, len(decisions))
            pick = enabled[_stable_index(key, len(enabled))]
        return pick.action

    def start_test_run(name, policy, seed=0, menu="first"):
        global mt_autoplay
        mt_autoplay = {"name": name, "policy": policy, "seed": seed, "menu": menu, "steps": 0}
        _preferences.skip_unseen = True
        _preferences.skip_after_choices = True
        _preferences.transitions = 0
        renpy.config.skipping = "fast"

    def _test_label_callback(name, abnormal):
        if getattr(renpy.store, "mt_autoplay", None):
            renpy.config.skipping = "fast"

    config.label_callbacks.append(_test_label_callback)

    def _test_interact_callback():
        ## Las elecciones cancelan el avance rápido; el autojugador lo reactiva.
        if getattr(renpy.store, "mt_autoplay", None):
            renpy.config.skipping = "fast"

    config.interact_callbacks.append(_test_interact_callback)

    def test_report():
        return {
            "name": mt_autoplay["name"] if mt_autoplay else None,
            "policy": mt_autoplay["policy"] if mt_autoplay else None,
            "seed": mt_autoplay["seed"] if mt_autoplay else None,
            "completed": story_state == "completed",
            "story_state": story_state, "day": cal_day, "time_token": time_token,
            "optional_done": sorted(e for e in events_done if EVENTS[e]["category"] != "main"),
            "main_done": sorted(e for e in events_done if EVENTS[e]["category"] == "main"),
            "decisions": dict(decisions), "knowledge": list(knowledge), "inventory": list(inventory),
            "relationships": dict(relationships), "eco_actions": list(eco_actions),
            "memories": list(memories), "ending": dict(ending_summary),
            "history": [list(h) for h in history_log],
            "catalog_problems": validate_catalog(),
        }

    def finish_test_run():
        rep = test_report()
        outdir = os.path.join(config.basedir, "tests", "runs")
        if not os.path.isdir(outdir):
            os.makedirs(outdir)
        with open(os.path.join(outdir, rep["name"] + ".json"), "w", encoding="utf-8") as f:
            json.dump(rep, f, ensure_ascii=False, indent=1)
        renpy.config.skipping = None
        _preferences.transitions = 2

    # ----------------------------------------------------------- documentación

    def export_event_catalog_md(path=None):
        """Genera docs/EVENT_CATALOG.md a partir del catálogo real."""
        path = path or os.path.join(config.basedir, "docs", "EVENT_CATALOG.md")
        def fmt(xs):
            return "<br>".join("`%s`" % ", ".join(str(v) for v in x) for x in xs) or "—"
        L = ["# Matriz de eventos", "",
             "> Generado automáticamente desde `game/data/event_catalog.rpy` con "
             "`export_event_catalog_md()`. No editar a mano.", ""]
        L += ["## Calendario", "", "| Día | Fecha | Mañana | Tarde | Noche |", "|---|---|---|---|---|"]
        for d in range(1, CAL_DAYS + 1):
            cells = [slot(d, p) if slot(d, p) in ("free", "closed") else "**%s**" % slot(d, p) for p in PERIODS]
            L.append("| %d | %s | %s |" % (d, cal_date_text(d), " | ".join(cells)))
        L += ["", "## Lugares", "", "| id | Nombre | Origen | Periodos | Desbloqueo |", "|---|---|---|---|---|"]
        for lid, loc in LOCATIONS.items():
            un = "inicio" if loc["unlock"] == () else ("efecto `unlock`" if loc["unlock"] is None else fmt(loc["unlock"]))
            L.append("| `%s` | %s | %s | %s | %s |" % (lid, loc["name"], ORIGINS[loc["origin"]],
                     ", ".join(PERIOD_NAMES[p] for p in loc["periods"]), "oculto" if loc["hidden"] else un))
        for cat in EVENT_CATEGORIES:
            evs = [ev for ev in EVENTS.values() if ev["category"] == cat]
            if not evs:
                continue
            L += ["", "## Categoría `%s`" % cat, "",
                  "| event_id | Título | Lugar › zona | Días | Periodos | Coste | Requisitos | Efectos | Excluye | Origen |",
                  "|---|---|---|---|---|---|---|---|---|---|"]
            for ev in evs:
                place = ev["location_id"] or "—"
                if ev["hotspot"]:
                    place += " › " + ", ".join(ev["hotspot"])
                L.append("| `%s` | %s | %s | %d–%d | %s | %d | %s | %s | %s | %s |" % (
                    ev["event_id"], ev["title"], place, ev["day_min"], ev["day_max"],
                    ", ".join(PERIOD_NAMES[p][0] for p in ev["allowed_periods"]) if cat != "main" else "calendario",
                    ev["time_cost"], fmt(ev["prerequisites"]), fmt(ev["effects"]),
                    ", ".join(ev["excludes"]) or "—", ORIGINS[ev["origin"]]))
                if ev["summary"]:
                    L.append("| | *%s* | | | | | | | | |" % ev["summary"])
        with open(path, "w", encoding="utf-8") as f:
            f.write("\n".join(L) + "\n")
        return path


label mt_test_lazy:
    $ start_test_run("lazy", "lazy", 0, "first")
    jump start

label mt_test_lazy_last:
    $ start_test_run("lazy_last", "lazy", 0, "last")
    jump start

label mt_test_explore:
    $ start_test_run("explore_s1", "explore", 1)
    jump start

label mt_test_explore2:
    $ start_test_run("explore_s2", "explore", 2)
    jump start

label mt_test_explore3:
    $ start_test_run("explore_s3", "explore", 3)
    jump start

label mt_test_greedy:
    $ start_test_run("greedy", "greedy", 7)
    jump start
