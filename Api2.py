def obtenir_taux(devise_source="EUR", devise_cible="USD"):
    """Récupère le taux de change entre deux devises via l'API REST."""
    url = f"https://api.frankfurter.app/latest"
    params = {"from": devise_source.upper(), "to": devise_cible.upper()}
    
    try:
        # Requête GET avec gestion du timeout
        reponse = requests.get(url, params=params, timeout=10)
        
        # Vérification du code de statut HTTP
        if reponse.status_code != 200:
            print(f"Erreur serveur (Code {reponse.status_code})")
            return None
            
        data = reponse.json()
        taux = data.get("rates", {}).get(devise_cible.upper())
        if taux is None:
            print("Devise non trouvée dans la réponse de l'API.")
            return None
            
        return taux

    except requests.exceptions.RequestException:
        print("Pas de connexion au réseau ou serveur injoignable.")
        return None

def convertir_montant(montant, devise_source="EUR", devise_cible="USD"):
    """Effectue la conversion d'un montant et renvoie un dictionnaire d'informations."""
    taux = obtenir_taux(devise_source, devise_cible)
    if taux is not None:
        resultat = montant * taux
        return {
            "source": devise_source.upper(),
            "cible": devise_cible.upper(),
            "montant_initial": montant,
            "taux": taux,
            "montant_converti": round(resultat, 2)
        }
    return None
