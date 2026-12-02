FICHIER = "historique_conversions.json"

def charger():
    """Lit le fichier JSON ou renvoie une liste vide si le fichier n'existe pas encore."""
    try:
        with open(FICHIER, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def sauvegarder(elements):
    """Enregistre la liste des conversions dans le fichier JSON."""
    with open(FICHIER, "w", encoding="utf-8") as f:
        json.dump(elements, f, ensure_ascii=False, indent=2)