import json

def load_psalter():
    with open("data/psalter.json", "r", encoding="utf-8") as f:
        return json.load(f)

def get_psalm(nombre):
    psalter = load_psalter()
    return psalter.get(nombre, [])