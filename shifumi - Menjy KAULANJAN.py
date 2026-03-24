import json
import os
import random
from datetime import datetime
import time

HISTORY_FILE = "history.json"
OPTS = ["pierre", "feuille", "ciseau"]

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def load_history():
    if not os.path.exists(HISTORY_FILE):
        return []
    with open(HISTORY_FILE, "r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []

def save_history(history):
    with open(HISTORY_FILE, "w", encoding="utf-8") as f:
        json.dump(history, f, indent=4)

def determine_winner(player, cpu):
    if player == cpu:
        return "Egalité"
    elif (player == "pierre" and cpu == "ciseau") or \
         (player == "feuille" and cpu == "pierre") or \
         (player == "ciseau" and cpu == "feuille"):
        return "Gagner"
    else:
        return "Perdre"

def play_game():
    history = load_history()
    while True:
        clear_screen()
        print("=== NOUVELLE PARTIE ===")
        print("1. pierre")
        print("2. feuille")
        print("3. ciseau")
        print("0. Annuler (retour au menu principal)")
        
        start_time = time.time()
        choice = input("\nVotre choix (0-3 ou texte) : ").strip().lower()
        end_time = time.time()
        
        if choice == "0" or choice == "annuler":
            return
            
        player_choice = None
        if choice in ["1", "pierre"]: player_choice = "pierre"
        elif choice in ["2", "feuille"]: player_choice = "feuille"
        elif choice in ["3", "ciseau"]: player_choice = "ciseau"
        else:
            input("Choix invalide. Appuyez sur Entrée...")
            continue
            
        cpu_choice = random.choice(OPTS)
        result = determine_winner(player_choice, cpu_choice)
        duration = end_time - start_time
        date_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        print(f"\nVous avez joué  : {player_choice}")
        print(f"Le CPU a joué   : {cpu_choice}")
        print(f"Résultat        : {result.upper()}")
        
        history.append({
            "date": date_str,
            "player": player_choice,
            "cpu": cpu_choice,
            "result": result,
            "duration": duration
        })
        save_history(history)
        
        print("\nQue voulez-vous faire ?")
        print("1. Relancer une nouvelle partie")
        print("2. Retourner au menu principal")
        
        while True:
            post_choice = input("Votre choix (1-2) : ").strip()
            if post_choice == "1":
                break # relancer (continue outer loop)
            elif post_choice == "2":
                return # retour menu
            else:
                print("Choix invalide.")

def show_history():
    history = load_history()
    if not history:
        clear_screen()
        print("=== HISTORIQUE ===")
        print("Aucune partie n'a été jouée.")
        input("\nAppuyez sur Entrée pour retourner au menu principal...")
        return

    # Inverser l'historique pour afficher les parties les plus récentes en premier
    history_rev = list(reversed(history))
    
    page_size = 10
    total_pages = (len(history_rev) + page_size - 1) // page_size
    current_page = 1

    while True:
        clear_screen()
        print(f"=== HISTORIQUE (Page {current_page}/{total_pages}) ===")
        print(f"{'Date':<20} | {'Joueur':<10} | {'CPU':<10} | {'Résultat':<10}")
        print("-" * 59)
        
        start_idx = (current_page - 1) * page_size
        end_idx = start_idx + page_size
        page_items = history_rev[start_idx:end_idx]
        
        for item in page_items:
            # Format display
            print(f"{item['date']:<20} | {item['player']:<10} | {item['cpu']:<10} | {item['result']:<10}")
            
        print("-" * 59)
        print("Options :")
        if current_page > 1:
            print("[P] Page précédente")
        if current_page < total_pages:
            print("[S] Page suivante")
        print("[0] Retourner au menu principal")
        
        choice = input("\nVotre choix : ").strip().lower()
        if choice == "0":
            break
        elif choice == "p" and current_page > 1:
            current_page -= 1
        elif choice == "s" and current_page < total_pages:
            current_page += 1
        elif choice not in ["p", "s"]:
            input("Choix invalide. Appuyez sur Entrée...")

def format_time(seconds):
    m, s = divmod(int(seconds), 60)
    h, m = divmod(m, 60)
    if h > 0:
        return f"{h}h {m}m {s}s"
    elif m > 0:
        return f"{m}m {s}s"
    else:
        return f"{s}s"

def show_statistics():
    history = load_history()
    clear_screen()
    print("=== STATISTIQUES ===")
    
    if not history:
        print("Aucune partie n'a été jouée pour générer des statistiques.")
        input("\nAppuyez sur Entrée pour retourner au menu principal...")
        return
        
    total_games = len(history)
    wins = sum(1 for game in history if game["result"] == "Gagner")
    win_rate = (wins / total_games) * 100
    
    hand_stats = {
        "pierre": {"played": 0, "wins": 0},
        "feuille": {"played": 0, "wins": 0},
        "ciseau": {"played": 0, "wins": 0}
    }
    
    total_duration = 0.0
    
    for game in history:
        player_hand = game["player"]
        if player_hand in hand_stats:
            hand_stats[player_hand]["played"] += 1
            if game["result"] == "Gagner":
                hand_stats[player_hand]["wins"] += 1
        if "duration" in game:
            total_duration += game["duration"]
            
    best_hand = None
    best_hand_wins = -1
    for hand, stats in hand_stats.items():
        if stats["wins"] > best_hand_wins:
            best_hand_wins = stats["wins"]
            best_hand = hand
            
    print(f"Nombre de parties jouées : {total_games}")
    print(f"Taux de victoire global  : {win_rate:.2f}%")
    if best_hand_wins > 0:
        print(f"Main la plus gagnante    : {best_hand.capitalize()} ({best_hand_wins} victoires)")
    else:
        print(f"Main la plus gagnante    : Aucune victoire pour le moment")
        
    print("\nDétail des taux de victoire par main :")
    for hand, stats in hand_stats.items():
        if stats["played"] > 0:
            rate = (stats["wins"] / stats["played"]) * 100
            print(f"  - {hand.capitalize():<8} : {rate:.2f}% ({stats['wins']}/{stats['played']})")
        else:
            print(f"  - {hand.capitalize():<8} : N/A (0 partie)")
            
    print(f"\nTemps passé à jouer      : {format_time(total_duration)}")
    
    input("\nAppuyez sur Entrée pour retourner au menu principal...")

def main():
    while True:
        clear_screen()
        print("=== JEU DE SHIFUMI ===")
        print("1. Commencer une nouvelle partie")
        print("2. Consulter l'historique des parties précédentes")
        print("3. Consulter les statistiques des parties précédentes")
        print("4. Quitter le jeu")
        
        choice = input("\nVotre choix (1-4) : ").strip()
        
        if choice == "1":
            play_game()
        elif choice == "2":
            show_history()
        elif choice == "3":
            show_statistics()
        elif choice == "4" or choice.lower() == "quitter":
            clear_screen()
            print("Merci d'avoir joué ! À bientôt.")
            break
        else:
            input("Choix invalide. Appuyez sur Entrée pour réessayer.")

if __name__ == "__main__":
    main()
