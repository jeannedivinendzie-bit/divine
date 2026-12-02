# Réservation de vol (simulation en console)

vols = [
    {"id": 1, "depart": "Douala", "arrivee": "Paris", "date": "2026-12-20", "prix": 450000, "places": 5},
    {"id": 2, "depart": "Douala", "arrivee": "Dubai", "date": "2026-12-22", "prix": 380000, "places": 3},
    {"id": 3, "depart": "Yaoundé", "arrivee": "Bruxelles", "date": "2026-12-25", "prix": 470000, "places": 0},
]

reservations = []


def afficher_vols():
    print("\n--- Vols disponibles ---")
    for v in vols:
        print(f'{v["id"]}. {v["depart"]} -> {v["arrivee"]} | {v["date"]} | '
              f'{v["prix"]} FCFA | {v["places"]} place(s)')


def reserver():
    afficher_vols()
    try:
        choix = int(input("\nNuméro du vol : "))
    except ValueError:
        print("Entrée invalide.")
        return

    vol = next((v for v in vols if v["id"] == choix), None)
    if vol is None:
        print("Vol introuvable.")
        return
    if vol["places"] == 0:
        print("Désolé, ce vol est complet.")
        return

    nom = input("Nom du passager : ").strip()
    if not nom:
        print("Le nom est obligatoire.")
        return

    vol["places"] -= 1
    reservations.append({"passager": nom, "vol": vol})
    print(f'\nRéservation confirmée pour {nom} : '
          f'{vol["depart"]} -> {vol["arrivee"]} le {vol["date"]}.')


def afficher_reservations():
    print("\n--- Mes réservations ---")
    if not reservations:
        print("Aucune réservation.")
    for r in reservations:
        v = r["vol"]
        print(f'{r["passager"]} : {v["depart"]} -> {v["arrivee"]} ({v["date"]})')


def menu():
    while True:
        print("\n1. Voir les vols")
        print("2. Réserver un vol")
        print("3. Voir les réservations")
        print("4. Quitter")
        choix = input("Votre choix : ")

        if choix == "1":
            afficher_vols()
        elif choix == "2":
            reserver()
        elif choix == "3":
            afficher_reservations()
        elif choix == "4":
            print("Au revoir !")
            break
        else:
            print("Choix invalide.")


menu()