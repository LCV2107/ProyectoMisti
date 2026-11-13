## =============================================================================
## core/navigation.rpy — Lugares de Arequipa: disponibilidad y desbloqueo
## =============================================================================
##
## Moverse entre lugares NO consume tiempo. Solo las actividades lo hacen.
## La lógica de aquí no sabe nada de cómo se dibuja el mapa: las pantallas
## (screens/) solo consultan location_status(), people_at() y location_events().

default current_hotspot = None     # zona seleccionada en la panorámica (estado de interfaz)

init -15 python:

    LOCATIONS = {}

    def register_location(location_id, name, description, origin="ampliacion",
                          day_min=1, day_max=7, periods=("morning", "afternoon", "evening"),
                          unlock=None, lock_reason="", people=(), hidden=False,
                          closed_reason="Cerrado a esta hora"):
        """
        unlock = None  -> solo se abre con el efecto ("unlock", id)
        unlock = ()    -> abierto desde el principio
        unlock = (condiciones...) -> se abre al cumplirlas (o con el efecto)
        people = [(personaje, día_min, día_max, (periodos...)), ...]
        """
        if location_id in LOCATIONS:
            raise GameLogicError("Lugar duplicado: %s" % location_id)
        LOCATIONS[location_id] = {
            "location_id": location_id, "name": name, "description": description,
            "origin": origin, "day_min": day_min, "day_max": day_max,
            "periods": tuple(periods), "unlock": unlock, "lock_reason": lock_reason,
            "people": tuple(people), "hidden": hidden, "closed_reason": closed_reason,
        }

    def location_unlocked(lid):
        loc = LOCATIONS[lid]
        if lid in unlocked_locations:
            return True
        if loc["unlock"] is None:
            return False
        return check_conditions(loc["unlock"])[0]

    def location_status(lid):
        """("open" | "locked" | "hidden", motivo)."""
        loc = LOCATIONS[lid]
        if loc["hidden"]:
            return ("hidden", "")
        if not location_unlocked(lid):
            return ("locked", loc["lock_reason"] or "Todavía no conoces este lugar")
        if cal_day < loc["day_min"]:
            return ("locked", "Disponible desde el %s" % cal_date_text(loc["day_min"]).lower())
        if cal_day > loc["day_max"]:
            return ("locked", "Ya no es posible ir")
        if current_period() not in loc["periods"]:
            return ("locked", loc["closed_reason"])
        return ("open", "")

    def map_locations():
        return [lid for lid in LOCATIONS if location_status(lid)[0] != "hidden"]

    def people_at(lid):
        out = []
        for (who, dmin, dmax, periods) in LOCATIONS[lid]["people"]:
            if dmin <= cal_day <= dmax and current_period() in periods:
                out.append(who)
        return out

    def unlock_location(lid):
        if lid not in LOCATIONS:
            raise GameLogicError("Lugar desconocido: %s" % lid)
        unlocked_locations.add(lid)

    def enter_location(lid):
        """Entrar en un lugar (sin coste de tiempo). Valida el acceso."""
        global current_location, current_hotspot
        st, why = location_status(lid)
        if st != "open":
            raise GameLogicError("Acceso indebido a %s (%s)" % (lid, why))
        current_location = lid
        current_hotspot = None
        reset_panorama(lid)
        if lid not in visited:
            visited.append(lid)

    # ------------------------------------------------------------- escena visual

    def scene_people(lid):
        """
        Personajes visibles en la panorámica: los que están por horario y los
        que tienen alguna actividad visible aquí (así nunca queda una actividad
        de personaje sin nadie a quien hacer clic).
        """
        pos = SCENES.get(lid, {}).get("people_pos", {})
        out = [w for w in people_at(lid) if w in pos]
        for eid, st, _why in location_events(lid):
            for h in EVENTS[eid]["hotspot"]:
                if h in pos and h not in out and st != "done":
                    out.append(h)
        return out

    def hotspot_info(lid, hid):
        """Datos de un hotspot (objeto, personaje o transeúnte "amb:<n>")."""
        sc = SCENES.get(lid, {})
        if hid.startswith("amb:"):
            amb = sc["ambient"][int(hid[4:])]
            return {"label": amb["name"], "flavor": amb["line"], "kind": "ambient"}
        if hid in CHAR_NAMES:
            return {"label": CHAR_NAMES[hid], "flavor": None, "kind": "person"}
        for o in sc.get("objects", []):
            if o["id"] == hid:
                return {"label": o["label"], "flavor": o.get("flavor"), "kind": "object"}
        return {"label": hid, "flavor": None, "kind": "object"}

    def hotspot_marker(lid, hid):
        """"available" si hay algo que hacer, "locked" si solo hay bloqueadas, None si nada."""
        sts = [st for (_e, st, _w) in location_events(lid, hid)]
        if "available" in sts:
            return "available"
        if "locked" in sts:
            return "locked"
        return None

    def pano_scroll(lid, delta):
        """Desplaza la panorámica (solo interfaz)."""
        adj = PANO_ADJ[lid]
        adj.change(max(0, min(adj.range, adj.value + delta)))

    def reset_panorama(lid):
        adj = PANO_ADJ.get(lid)
        if adj is not None:
            adj.change(SCENES[lid]["initial"] * (PANO_W - config.screen_width))


init -11 python:
    ## Posición de desplazamiento de cada panorámica. Es estado de interfaz,
    ## no de partida: se crea al iniciar y no se guarda.
    PANO_ADJ = {}
    for _lid, _sc in SCENES.items():
        PANO_ADJ[_lid] = ui.adjustment(range=PANO_W - config.screen_width,
                                       value=_sc["initial"] * (PANO_W - config.screen_width),
                                       step=240, page=600)
