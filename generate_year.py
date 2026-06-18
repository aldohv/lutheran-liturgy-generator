import json
from liturgical.liturgical_calendar import LiturgicalCalendar
from generator.docx_generator import generate_liturgy_doc


def generate_year(year):

    # cargar leccionario
    with open("data/lectionary.json", "r", encoding="utf-8") as f:
        lectionary = json.load(f)

    calendar = LiturgicalCalendar(year)

    for fecha, nombre in calendar.get_calendar().items():

        datos = lectionary.get(nombre)

        if not datos:
            print(f"⚠️  Sin datos de leccionario para: {nombre}")
            continue

        generate_liturgy_doc(fecha, nombre, datos)


if __name__ == "__main__":
    generate_year(2026)