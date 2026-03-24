from newgame import gameprogress
from historique import hist
from stats import statistiques


def menu():
    while True:
        print("\n" + "="*30)
        print("   MENU PRINCIPAL  ")
        print("="*30)
        print("1. Nouvelle partie")
        print("2. Historique des parties")
        print("3. Statistiques")
        print("4. Quitter")
        print("="*30)

        choix = input("  Votre choix : ").strip()

        if choix == "1":
            gameprogress()

        elif choix == "2":
            hist()

        elif choix == "3":
            statistiques()

        elif choix == "4":
            print("\n Merci d'avoir joué, à bientôt !")
            break

        else:
            print("\n Choix invalide, réessayez.")


if __name__ == "__main__":
    menu()