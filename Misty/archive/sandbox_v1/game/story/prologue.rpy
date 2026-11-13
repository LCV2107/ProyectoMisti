## =============================================================================
## story/prologue.rpy — Inicio de la partida
## =============================================================================
## Sustituye al script.rpy de la plantilla (copia en script.rpy.plantilla.bak).

label start:
    call new_game_setup from _call_new_game_setup
    call game_loop from _call_game_loop
    if mt_autoplay:
        $ finish_test_run()
    return
