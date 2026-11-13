## =============================================================================
## core/progress.rpy — Progreso de la partida (capítulos, estrellas, diario)
## =============================================================================
##
## Todo el estado guardable se declara con `default`. Un capítulo se desbloquea
## al completar el anterior; repetirlo solo puede mejorar sus estrellas.

default chapter_stars = {}      # n -> estrellas (1..3) del mejor intento
default knowledge = []          # temas aprendidos, en orden
default memories = []           # recuerdos (polaroids), en orden
default dream_order = []        # preguntas hechas al Señor Misti
default mt_autoplay = None      # solo pruebas automáticas

init -15 python:

    def chapter(n):
        return CHAPTERS[n - 1]

    def chapter_done(n):
        return n in chapter_stars

    def chapter_unlocked(n):
        return n == 1 or chapter_done(n - 1)

    def next_chapter():
        for c in CHAPTERS:
            if not chapter_done(c["n"]):
                return c["n"]
        return None

    def total_stars():
        return sum(chapter_stars.values())

    def learn(kid):
        if kid not in KNOWLEDGE:
            raise Exception("Conocimiento desconocido: %s" % kid)
        if kid not in knowledge:
            knowledge.append(kid)

    def add_memory(mid):
        if mid not in memories:
            memories.append(mid)

    def complete_chapter(n, stars):
        """Registra el resultado de un capítulo (se queda con el mejor)."""
        stars = max(1, min(3, int(stars)))
        chapter_stars[n] = max(stars, chapter_stars.get(n, 0))
        for k in chapter(n)["knowledge"]:
            learn(k)
        add_memory(chapter(n)["memory"])

    def stars_from_mistakes(mistakes, perfect=0, good=2):
        """3 estrellas sin fallos (o hasta `perfect`), 2 hasta `good`, 1 si más."""
        if mistakes <= perfect:
            return 3
        if mistakes <= good:
            return 2
        return 1

    def memory_thumb(mid, w=230, h=150):
        title, bg, x0, tint = MEMORIES[mid]
        return Transform("images/%s.png" % bg, crop=(x0, 0, 1920, 1080), size=(w, h),
                         matrixcolor=TINTS.get(tint, IdentityMatrix()))
