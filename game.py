import random

def shifumi():
    main = ["pierre", "feuille", "ciseau"]
    result = random.choice(main)
    print ("Le choix de l'ordinateur est " + result)
    return result
