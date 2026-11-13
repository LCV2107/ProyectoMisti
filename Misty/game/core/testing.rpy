## =============================================================================
## core/testing.rpy — Validación y recorrido automático de los 7 capítulos
## =============================================================================
## Entrada de prueba (RenForge: renforge_jump mt_test_all): juega los 7
## capítulos seguidos; cada minijuego termina solo y las elecciones se toman
## automáticamente. El informe se guarda en tests/runs/chapters.json.

init -10 python:
    import json, os

    MG_SCREENS = ("mg_find_dad", "mg_postcards", "mg_volcano", "mg_backpack",
                  "mg_trail", "mg_whatif", "mg_memory")

    def validate_game():
        out = []
        if len(CHAPTERS) != 7:
            out.append("Debe haber 7 capítulos")
        for c in CHAPTERS:
            if not renpy.has_label(c["label"]):
                out.append("Falta el label %s" % c["label"])
            if c["memory"] not in MEMORIES:
                out.append("Capítulo %d: recuerdo inexistente" % c["n"])
            for k in c["knowledge"]:
                if k not in KNOWLEDGE:
                    out.append("Capítulo %d: conocimiento inexistente %s" % (c["n"], k))
        for scr in MG_SCREENS + ("chapter_book", "chapter_result", "mg_hud"):
            if not renpy.has_screen(scr):
                out.append("Falta la pantalla %s" % scr)
        for mid, (t, bg, x0, tint) in MEMORIES.items():
            if not renpy.loadable("images/%s.png" % bg):
                out.append("Falta la imagen %s" % bg)
        return out

    def autoplay_choice(items):
        enabled = [i for i in items if i.action is not None]
        return enabled[0].action if enabled else None

    def start_test_run(name):
        global mt_autoplay
        mt_autoplay = {"name": name}
        _preferences.skip_unseen = True
        _preferences.skip_after_choices = True
        _preferences.transitions = 0
        renpy.config.skipping = "fast"

    def _test_label_callback(name, abnormal):
        if getattr(renpy.store, "mt_autoplay", None):
            renpy.config.skipping = "fast"

    def _test_interact_callback():
        if getattr(renpy.store, "mt_autoplay", None):
            renpy.config.skipping = "fast"

    config.label_callbacks.append(_test_label_callback)
    config.interact_callbacks.append(_test_interact_callback)

    def finish_test_run():
        rep = {"chapter_stars": dict((str(k), v) for k, v in chapter_stars.items()),
               "knowledge": list(knowledge), "memories": list(memories),
               "dream_order": list(dream_order), "problems": validate_game(),
               "all_done": all(chapter_done(c["n"]) for c in CHAPTERS)}
        outdir = os.path.join(config.basedir, "tests", "runs")
        if not os.path.isdir(outdir):
            os.makedirs(outdir)
        with open(os.path.join(outdir, mt_autoplay["name"] + ".json"), "w", encoding="utf-8") as f:
            json.dump(rep, f, ensure_ascii=False, indent=1)
        renpy.config.skipping = None
        _preferences.transitions = 2


label mt_test_all:
    $ start_test_run("chapters")
    $ _n = 1
    while _n <= len(CHAPTERS):
        call play_chapter(_n) from _call_test_chapter
        $ _n += 1
    $ finish_test_run()
    return
