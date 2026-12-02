import api
import donnees
import statistiques

def afficher_menu():
    print("\n=== PROJET TAUX DE CHANGE (Suivi de devises) ===")
    print("1) Convertir un montant et enregistrer")
    print("2) Afficher l'historique des conversions")
    print("3) Afficher le bilan des statistiques")
    print("4) Quitter")

def main():
    # Chargement des données au démarrage
    historique = donnees.charger()

    while True:
        afficher_menu()
        choix = input("Votre choix : ").strip()

        if choix == "1":
            try:
                montant = float(input("Montant à convertir : "))
                src = input("Devise de départ (ex: EUR) : ").strip() or "EUR"
                dest = input("Devise d'arrivée (ex: USD) : ").strip() or "USD"

                conversion = api.convertir_montant(montant, src, dest)
                if conversion:
                    print(f"\nRésultat : {conversion['montant_initial']} {conversion['source']} = "
                          f"{conversion['montant_converti']} {conversion['cible']} (Taux : {conversion['taux']})")
                    
                    # Ajout à l'historique et sauvegarde dans data.json
                    historique.append(conversion)
                    donnees.sauvegarder(historique)
                    print(" Conversion enregistrée dans le fichier JSON.")
            except ValueError:
                print(" Erreur : Veuillez saisir un nombre valide pour le montant.")

        elif choix == "2":
            if not historique:
                print("\nAucune conversion enregistrée pour l'instant.")
            else:
                print("\n--- Historique des conversions ---")
                for i, c in enumerate(historique, 1):
                    print(f"{i}. {c['montant_initial']} {c['source']} -> {c['montant_converti']} {c['cible']} (Taux : {c['taux']})")

        elif choix == "3":
            total = statistiques.calculer_total_converti(historique)
            print(f"\nNombre total de conversions : {len(historique)}")
            print(f"Montant total initial converti : {total:.2f}")

        elif choix == "4":
            print("Fin du programme. Bon travail d'équipe !")
            break
        else:
            print("Option invalide, réessayez.")
