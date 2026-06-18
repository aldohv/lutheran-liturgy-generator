import json
from liturgical.liturgical_calendar import LiturgicalCalendar


def check_lectionary(year):

    # =========================
    # Cargar leccionario
    # =========================

    with open("data/lectionary.json", "r", encoding="utf-8") as f:
        lectionary = json.load(f)

    # =========================
    # Generar calendario
    # =========================

    calendar = LiturgicalCalendar(year)
    calendar_data = calendar.get_calendar()

    missing = []
    existing = []

    # =========================
    # Comparar celebraciones
    # =========================

    for fecha, nombre in calendar_data.items():

        if nombre in lectionary:
            existing.append(nombre)
        else:
            missing.append(nombre)

    # =========================
    # Resultados
    # =========================

    print("\n==============================")
    print(f"REVISIÓN DEL LECCIONARIO {year}")
    print("==============================\n")

    print(f"Celebraciones en calendario: {len(calendar_data)}")
    print(f"Entradas en leccionario: {len(lectionary)}\n")

    if missing:

        print("⚠️  FALTAN EN EL LECCIONARIO:\n")

        for nombre in sorted(set(missing)):
            print(f" - {nombre}")

    else:
        print("✅ El leccionario está completo.")

    print("\n==============================\n")


if __name__ == "__main__":
    check_lectionary(2026)