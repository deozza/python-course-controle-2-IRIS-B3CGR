import json

def hist():
    try:
        with open("gamehistorique.json", "r", encoding="utf-8") as f:
            donnees = [json.loads(line) for line in f if line.strip()]
    except FileNotFoundError:
        print("Aucune partie enregistrée.")
        return

    if not donnees:
        print("Historique vide.")
        return

    print("\n--- Historique des parties ---\n")
    print(f"{'Date de la partie':20} | {'Choix du Joueur':10} | {'Choix du CPU':10} | {'Résultat':10}")
    print("-" * 65)

    for g in donnees:
        print(f"{g['Date du jeu']:20} | {g['Votre main']:10} | {g['La main de lordi']:10} | {g['Resultat']:10}")

    page = 0
    par_page = 5

    while True:
        start = page * par_page
        end = start + par_page
        subset = donnees[start:end]

        if not subset:
            print("Fin de l'historique")
            break

        for g in subset:
            print(f"{g['Date du jeu']:20} | {g['Votre main']:10} | {g['La main de lordi']:10} | {g['Resultat']:10}")

        choix = input("\nEntrée=suivant | q=menu : ")
        if choix == "q":
            break

        page += 1
