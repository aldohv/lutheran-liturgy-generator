import json

def load_propers():
    with open("data/propers.json", "r", encoding="utf-8") as f:
        return json.load(f)

def get_propers(nombre_domingo):
    propers = load_propers()
    return propers.get(nombre_domingo, {})