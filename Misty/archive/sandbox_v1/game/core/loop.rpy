## =============================================================================
## core/loop.rpy — Bucle principal de juego
## =============================================================================
##
## Reglas que garantiza este archivo:
##  * El tiempo SOLO avanza aquí (consume_period / finish_event).
##  * Toda modificación de estado ocurre en labels, nunca en acciones de
##    pantalla: las pantallas devuelven una intención con Return(...) y el
##    label la procesa una sola vez. Así un clic no puede consumir dos periodos
##    y el rollback/guardado siempre ven un estado coherente.
##  * Los eventos principales se ejecutan en su periodo aunque el jugador haya
##    gastado su tiempo libre: el calendario los lanza, no el jugador.
##  * Siempre existe una salida: "Dejar pasar el tiempo" avanza el periodo.

label new_game_setup:
    $ unlock_location("casa")
    $ take_day_snapshot()
    return

label game_loop:
    while story_state != "completed":
        $ check_invariants()
        if cal_period >= len(PERIODS):
            call day_end from _call_day_end
        elif slot() == "closed":
            $ consume_period()
        elif slot() == "free":
            call exploration_turn from _call_exploration_turn
        elif slot() in events_done:
            ## Evento principal ya hecho (p. ej. partida cargada): se avanza.
            $ consume_period()
        else:
            call run_event(slot(), True) from _call_run_main
    return


## Ejecuta un evento completo: comprobación -> label del evento -> consecuencias.
label run_event(eid, forced=False):
    if not begin_event(eid, forced):
        $ renpy.notify("Esa actividad ya no está disponible.")
        return
    $ _ev_token = time_token
    hide screen provisional_tag
    call expression EVENTS[eid]["label_id"] from _call_event_label
    hide screen provisional_tag
    if time_token != _ev_token:
        $ raise GameLogicError("El evento %s modificó el reloj por su cuenta." % eid)
    $ finish_event(eid)
    return


## Un turno de exploración: mostrar mapa o lugar y procesar la intención.
label exploration_turn:
    if current_location is not None and location_status(current_location)[0] != "open":
        $ current_location = None
        $ current_hotspot = None
    $ show_place_background(current_location)
    if mt_autoplay:
        $ _act = autoplay_decide()
    else:
        ## El HUD ya ofrece Diario y Mochila; guardar sigue disponible con Esc.
        $ quick_menu = False
        if current_location is None:
            call screen city_map
        else:
            call screen location_view(current_location, current_hotspot)
        $ _act = _return
        $ quick_menu = True

    if _act[0] == "select":
        ## Solo interfaz: qué objeto o personaje está seleccionado. No consume tiempo.
        $ current_hotspot = _act[1]
    elif _act[0] == "goto":
        $ enter_location(_act[1])
    elif _act[0] == "map":
        $ current_location = None
        $ current_hotspot = None
    elif _act[0] == "event":
        $ current_hotspot = None
        call run_event(_act[1]) from _call_run_optional
    elif _act[0] == "event_at":
        $ enter_location(_act[1])
        call run_event(_act[2]) from _call_run_optional_at
    elif _act[0] == "rest":
        call pass_time from _call_pass_time
    return


label pass_time:
    $ _p = current_period()
    if _p == "morning":
        "Miguel se queda un rato en casa, ordena sus cosas y deja pasar la mañana."
    elif _p == "afternoon":
        "Miguel descansa y la tarde pasa sin prisa."
    else:
        "Miguel se acuesta temprano."
    $ consume_period()
    $ current_location = None
    $ current_hotspot = None
    return


label day_end:
    if not mt_autoplay:
        $ quick_menu = False
        call screen day_summary
        $ quick_menu = True
    $ start_next_day()
    return
