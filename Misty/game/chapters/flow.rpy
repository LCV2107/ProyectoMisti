## =============================================================================
## chapters/flow.rpy — Inicio, libro-índice y ejecución de capítulos
## =============================================================================

label start:
    $ quick_menu = False
    $ show_bg("bg_casa", "afternoon", crop=(1240, 0, 1920, 1080))
    "Este es el diario de Miguel. Cada página guarda un recuerdo de su visita a Arequipa."
    "Completa los capítulos para llenarlo."
    jump hub

label hub:
    $ _hub_tab = "chapters"
    $ _hub_sel = None
    while True:
        $ quick_menu = False
        $ show_bg("bg_casa", "afternoon", crop=(1240, 0, 1920, 1080))
        call screen chapter_book(mode="hub", tab=_hub_tab, sel=_hub_sel)
        $ _r = _return
        if _r == "menu":
            return
        elif _r[0] == "tab":
            $ _hub_tab = _r[1]
        elif _r[0] == "sel":
            $ _hub_sel = _r[1]
        elif _r[0] == "play":
            call play_chapter(_r[1]) from _call_play_chapter
            $ _hub_tab = "chapters"
            $ _hub_sel = next_chapter() or _r[1]
    return

label play_chapter(n):
    if not chapter_unlocked(n):
        return
    $ quick_menu = True
    call expression chapter(n)["label"] from _call_chapter_label
    $ _stars = _return
    $ complete_chapter(n, _stars)
    $ quick_menu = False
    call screen chapter_result(n, chapter_stars[n])
    if n == len(CHAPTERS):
        call epilogue from _call_epilogue
    return
