## =============================================================================
## core/journal.rpy — Diario: acontecimientos, personajes, lugares,
##                    conocimientos y recuerdos
## =============================================================================
##
## Nada se añade desde el inicio: cada entrada se desbloquea con un efecto.

init -15 python:

    _TOAST = {"n": 0}

    def notify_discovery(text, icon=None):
        """Aviso breve con icono (etiqueta de papel). Solo presentación."""
        if getattr(renpy.store, "mt_autoplay", None):
            return
        if icon is None:
            renpy.notify(text)
            return
        slot = _TOAST["n"] % 3
        _TOAST["n"] += 1
        renpy.show_screen("discovery_toast", text, icon, slot, _tag="toast%d" % slot)

    def learn(kid):
        if kid not in KNOWLEDGE:
            raise GameLogicError("Conocimiento desconocido: %s" % kid)
        if kid not in knowledge:
            knowledge.append(kid)
            notify_discovery(KNOWLEDGE[kid]["title"], "images/icons/knowledge.png")

    def knows(kid):
        return kid in knowledge

    def add_journal(jid):
        if jid not in JOURNAL_TEXT:
            raise GameLogicError("Entrada de diario desconocida: %s" % jid)
        if jid not in journal_entries:
            journal_entries.append(jid)

    def add_memory(mid):
        if mid not in MEMORY_TEXT:
            raise GameLogicError("Recuerdo desconocido: %s" % mid)
        if mid not in memories:
            memories.append(mid)
            notify_discovery(MEMORY_TEXT[mid][0], "images/icons/memory.png")

    def add_note(nid):
        if nid not in CHAR_NOTES:
            raise GameLogicError("Nota de personaje desconocida: %s" % nid)
        if nid not in char_notes:
            char_notes.append(nid)
