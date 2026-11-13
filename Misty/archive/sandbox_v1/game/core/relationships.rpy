## =============================================================================
## core/relationships.rpy — Relaciones con Valentina, Jair y Agustín
## =============================================================================
##
## Las relaciones desbloquean conversaciones y variaciones, pero NUNCA bloquean
## la historia principal. Valores de 0 a REL_MAX.

init -15 python:

    REL_MAX = 10
    REL_LEVELS = ((0, "Recién conocidos"), (2, "Se llevan bien"), (4, "Amigos"), (6, "Grandes amigos"))

    def rel(who):
        return relationships.get(who, 0)

    def rel_add(who, delta):
        if who not in relationships:
            raise GameLogicError("Relación desconocida: %s" % who)
        relationships[who] = max(0, min(REL_MAX, relationships[who] + delta))

    def rel_level(who):
        name = REL_LEVELS[0][1]
        for (threshold, label) in REL_LEVELS:
            if rel(who) >= threshold:
                name = label
        return name
