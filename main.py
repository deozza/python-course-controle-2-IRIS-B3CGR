import random
from datetime import datetime

def menu():
    print("\n=== JEU SHIFUMI ===")
    print("1. Nouvelle partie")
    print("2. Historique des parties")
    print("3. Statistiques")
    print("4. Quitter")
    
def nouvelle_partie():
    print("Nouvelle partie lancée")

def afficher_historique():
    print("Historique affiché")

def afficher_statistiques():
    print("Statistiques affichées")
def sauvegarder_partie():
    print ("partie sauvegarder")

def main():
    while True:
        menu()
        choix = input("Votre choix : ")

        if choix == "1":
            nouvelle_partie()
        elif choix == "2":
            afficher_historique()
        elif choix == "3":
            afficher_statistiques()
        elif choix == "4":
            print("Au revoir ")
            break
        else:
            print("Choix invalide")
   
def nouvelle_partie():
    choix_possibles = ["pierre", "feuille", "ciseau"]

    print("\nNouvelle partie")
    print("0. Annuler")
    print("1. Pierre")
    print("2. Feuille")
    print("3. Ciseau")

    choix = input("Votre choix : ")

    if choix == "0":
        return

    if choix not in ["1", "2", "3"]:
        print("Choix invalide")
        return

    joueur = choix_possibles[int(choix) - 1]
    cpu = random.choice(choix_possibles)

    if joueur == cpu:
        resultat = "egalite"
    elif (
        (joueur == "pierre" and cpu == "ciseau") or
        (joueur == "feuille" and cpu == "pierre") or
        (joueur == "ciseau" and cpu == "feuille")
    ):
        resultat = "victoire"
    else:
        resultat = "defaite"

    print(f"Joueur : {joueur}")
    print(f"CPU : {cpu}")
    print(f"Résultat : {resultat}")

    sauvegarder_partie(joueur, cpu, resultat)

    input("Appuyez sur Entrée pour continuer...")

def sauvegarder_partie(joueur, cpu, resultat):
    date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("history.txt", "a") as f:
        f.write(f"{date}|{joueur}|{cpu}|{resultat}\n")
        
def afficher_historique():
    print("\n=== HISTORIQUE ===")

    try:
        with open("history.txt", "r") as f:
            lignes = f.readlines()

        if not lignes:
            print("Aucune partie enregistrée.")
        else:
            print("Date | Joueur | CPU | Résultat")
            print("--------------------------------")
            for ligne in lignes:
                print(ligne.replace("|", " | ").strip())

    except FileNotFoundError:
        print("Aucun historique trouvé.")

    input("Appuyez sur Entrée pour revenir au menu...")
    
def afficher_statistiques():
    print("\n=== STATISTIQUES ===")

    try:
        with open("history.txt", "r") as f:
            lignes = f.readlines()

        if not lignes:
            print("Aucune statistique disponible.")
            return

        total = len(lignes)
        victoires = 0
        mains = {"pierre": 0, "feuille": 0, "ciseau": 0}
        victoires_mains = {"pierre": 0, "feuille": 0, "ciseau": 0}

        for ligne in lignes:
            _, joueur, _, resultat = ligne.strip().split("|")
            mains[joueur] += 1
            if resultat == "victoire":
                victoires += 1
                victoires_mains[joueur] += 1

        print(f"Parties jouées : {total}")
        print(f"Taux de victoire : {round((victoires / total) * 100, 2)} %")

        main_gagnante = max(victoires_mains, key=victoires_mains.get)
        print(f"Main la plus gagnante : {main_gagnante}")

        print("Détail par main :")
        for main in mains:
            if mains[main] > 0:
                taux = (victoires_mains[main] / mains[main]) * 100
                print(f"{main} : {round(taux, 2)} %")

    except FileNotFoundError:
        print("Aucune statistique trouvée.")

    input("Appuyez sur Entrée pour revenir au menu...")

main()



       