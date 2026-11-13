## =============================================================================
## core/inventory.rpy — Inventario sencillo (sin peso, volumen ni economía)
## =============================================================================

init -15 python:

    def has_item(item_id):
        return item_id in inventory

    def give_item(item_id):
        if item_id not in ITEMS:
            raise GameLogicError("Objeto desconocido: %s" % item_id)
        if item_id not in inventory:
            inventory.append(item_id)
            notify_discovery(ITEMS[item_id]["name"], "images/icons/item_%s.png" % item_id)

    def remove_item(item_id):
        if item_id in inventory:
            inventory.remove(item_id)

    def essentials_missing():
        return [i for i in ESSENTIAL_ITEMS if i not in inventory]
