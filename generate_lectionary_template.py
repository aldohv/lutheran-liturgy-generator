import json
from liturgical.liturgical_calendar import LiturgicalCalendar


def generate_template(year):

    # =========================
    # cargar leccionario actual
    # =========================

    with open("data/lectionary.json", "r", encoding="utf-8") as f:
        lectionary = json.load(f)

    # =========================
    # generar calendario
    # =========================

    calendar = LiturgicalCalendar(year)
    calendar_data = calendar.get_calendar()

    missing = {}

    # =========================
    # detectar faltantes
    # =========================

    for fecha, nombre in calendar_data.items():

        if nombre not in lectionary:

            missing[nombre] = {
                "color": "",
                "lecturas": {
                    "antiguo_testamento": "",
                    "epistola": "",
                    "evangelio": ""
                }
            }

    # =========================
    # guardar template
    # =========================

    with open("lectionary_template.json", "w", encoding="utf-8") as f:
        json.dump(missing, f, indent=2, ensure_ascii=False)

    # =========================
    # resumen
    # =========================

    print("\n==============================")
    print("TEMPLATE DEL LECCIONARIO")
    print("==============================\n")

    print(f"Entradas faltantes generadas: {len(missing)}")

    print("\nArchivo creado:")
    print("lectionary_template.json\n")

    print("Ahora puedes copiar estas entradas a:")
    print("data/lectionary.json")

    print("\n==============================\n")


if __name__ == "__main__":
    generate_template(2026)