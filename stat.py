def calculer_total_converti(historique):
    """Calcule la somme totale des montants vertus/convertis."""
    if not historique:
        return 0.0
    return sum(item["montant_initial"] for item in historique)

def filtrer_par_devise_cible(historique, devise):
    """Renvoie la liste des conversions enregistrées vers une devise spécifique."""
    return [c for c in historique if c["cible"] == devise.upper()]