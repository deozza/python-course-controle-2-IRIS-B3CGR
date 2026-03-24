import json
import os
from datetime import datetime
import time
from game import shifumi

file_name = "gamehistorique.json"

if os.path.exists(file_name):
    with open(file_name, "r") as f:
        lines = f.readlines()
        if lines:
            last_game = json.loads(lines[-1])
            game_number = last_game["Game"] + 1
        else:
            game_number = 1
else:
    game_number = 1

def gameprogress():
    while True:
        print('\n--- Nouvelle partie ---')
        print("Tape 'q' pour revenir au menu")

        choix = input('Choix (pierre/feuille/ciseau): ').lower().strip()

        if choix == "q":
            return  

        if choix not in ["pierre", "feuille", "ciseau"]:
            print("Choix invalide")
            continue

        choixordi = shifumi()

        if choix == choixordi:
            print("Egalité!")
            result = "egalite"

        elif (choix == 'pierre' and choixordi == 'ciseau') or \
             (choix == 'feuille' and choixordi == 'pierre') or \
             (choix == 'ciseau' and choixordi == 'feuille'):
            print("Super, Vous avez gagné!")
            result = "victoire"

        else:
            print("Perdu, réessayer")
            result = "defaite"

        global game_number

        data = {
            "Game": game_number,
            "Date du jeu": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "Votre main": choix,
            "La main de lordi": choixordi,
            "Resultat": result,
            "Temps": time.time()
        }

        with open("gamehistorique.json", "a") as f:
            f.write(json.dumps(data) + "\n")

        game_number += 1

        replay = input("1: Rejouer | 2: Menu : ")
        if replay != "1":
            return