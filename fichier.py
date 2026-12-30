import json

def charger_livres():
    try:
        fichier = open("livres.json", "r", encoding="utf-8")
        livres = json.load(fichier)
        fichier.close()
        return livres

    except FileNotFoundError:
        return []


def sauvegarder_livres(livres):
    fichier = open("livres.json", "w", encoding="utf-8")
    json.dump(livres, fichier, ensure_ascii=False, indent=4)
    fichier.close()