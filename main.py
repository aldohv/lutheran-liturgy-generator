import json
from liturgical.liturgical_calendar import LiturgicalCalendar
from generator.docx_generator import generate_liturgy_doc


def main():

    # =========================
    # Cargar leccionario JSON
    # =========================
    with open("data/lectionary.json", "r", encoding="utf-8") as f:
        lectionary = json.load(f)

    # =========================
    # Crear calendario del año
    # =========================
    year = 2026
    calendar = LiturgicalCalendar(year)

    # =========================
    # Generar documento de prueba
    # =========================
    for fecha, nombre in calendar.get_calendar().items():

        if nombre == "Invocabit":  # domingo de prueba

            datos = lectionary.get(nombre)

            if not datos:
                print(f"No hay datos en el leccionario para {nombre}")
                return

            generate_liturgy_doc(fecha, nombre, datos)
            break


if __name__ == "__main__":
    main()