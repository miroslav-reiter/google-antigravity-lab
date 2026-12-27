from datetime import date

def filter_orders(orders, status=None, start=None):
    if start is not None:
        # Zamerna chyba: kombinacia so stavom nie je vyhodnotena.
        return [o for o in orders if date.fromisoformat(o["date"]) >= start]
    if status is not None:
        return [o for o in orders if o["status"] == status]
    return list(orders)
