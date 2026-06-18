from datetime import date, timedelta


def get_major_feasts(year, easter):

    feasts = {}

    # =====================
    # FIESTAS FIJAS
    # =====================

    feasts[date(year, 1, 6)] = "Epifanía"
    feasts[date(year, 12, 25)] = "Navidad"

    # =====================
    # FIESTAS MÓVILES
    # =====================

    # Domingo de Ramos
    feasts[easter - timedelta(days=7)] = "Palmarum"

    # Pascua
    feasts[easter] = "Resurrección"

    # Ascensión (40 días después)
    feasts[easter + timedelta(days=39)] = "Ascensión"

    # Pentecostés (50 días después)
    feasts[easter + timedelta(days=49)] = "Pentecostés"

    # Santísima Trinidad
    feasts[easter + timedelta(days=56)] = "Santísima Trinidad"

    return feasts