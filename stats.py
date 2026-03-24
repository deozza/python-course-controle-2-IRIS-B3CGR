import json

def statistiques():
    try:
        with open("gamehistorique.json", "r") as f:
            games = [json.loads(line) for line in f if line.strip()]
    except FileNotFoundError:
        print("Aucune donnée.")
        input("\nAppuie sur Entrée pour revenir au menu...")
        return

    if not games:
        print("Aucune partie jouée.")
        input("\nAppuie sur Entrée pour revenir au menu...")
        return

    total = len(games)
    print(f"\nTotal parties : {total}")

    totalwin = sum(1 for g in games if g["Resultat"] == "victoire")
    winpercent = (totalwin / total) * 100

    print(f"Taux de victoire : {winpercent:.1f}%")

    stats = {}

    for g in games:
        main = g["Votre main"]
        result = g["Resultat"]

        if main not in stats:
            stats[main] = {"total": 0, "victoire": 0}

        stats[main]["total"] += 1

        if result == "victoire":
            stats[main]["victoire"] += 1

    print("\n--- Détail par main ---")

    best_main = None
    best_rate = 0

    for main, data in stats.items():
        total = data["total"]
        vic = data["victoire"]
        taux = (vic / total) * 100 if total > 0 else 0

        print(f"{main} : {taux:.1f}% ({vic}/{total})")

        if taux > best_rate:
            best_rate = taux
            best_main = main

    print(f"\nMain la plus gagnante : {best_main}")

    if "Temps" in games[0]:
        temps_total = games[-1]["Temps"] - games[0]["Temps"]
        print(f"Temps joué : {temps_total:.1f} secondes")

    input("\nAppuie sur Entrée pour revenir au menu...")