## =============================================================================
## minigames/mg_common.rpy — Base común de los minijuegos
## =============================================================================
##
## Cada minijuego es una clase (estado) + una pantalla. La pantalla se llama con
## `call screen` y devuelve las estrellas (1..3) al terminar. Nunca se pierde:
## los fallos solo bajan estrellas y muestran una pista.
## En pruebas automáticas (mt_autoplay) cada pantalla termina sola.

init -10 python:

    class MiniGame(object):
        def __init__(self):
            self.mistakes = 0
            self.msg = None
            self.who = None

        def say(self, msg, who=None):
            self.msg = msg
            self.who = who
            renpy.restart_interaction()

        def miss(self, msg=None, who=None):
            self.mistakes += 1
            if msg:
                self.say(msg, who)

        def stars(self):
            return stars_from_mistakes(self.mistakes)
