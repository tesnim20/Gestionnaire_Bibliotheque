from fichier import charger_livres, sauvegarder_livres
from api import rechercher_api


def afficher_livres(livres):
    if len(livres) == 0:
        print("Aucun livre disponible")
    else:
        for livre in livres:
            print(livre["titre"], "-", livre["auteur"], "-", livre["annee"])


def ajouter_livre(livres):
    titre = input("Donner le titre du livre : ")

    resultats = rechercher_api(titre)

    if len(resultats) == 0:
        print("Aucun livre trouve")
    else:
        for livre in resultats:
            print(livre["titre"], "-", livre["auteur"])

        livre = resultats[0]
        livres.append(livre)
        sauvegarder_livres(livres)

        print("Livre ajoute avec succes")


def rechercher_livre(livres):
    titre = input("Donner le titre a rechercher : ")

    trouve = False

    for livre in livres:
        if titre.lower() in livre["titre"].lower():
            print(livre)
            trouve = True

    if trouve == False:
        print("Livre introuvable")


def menu():
    livres = charger_livres()

    while True:
        print("\n===== GESTIONNAIRE DE BIBLIOTHEQUE =====")
        print("1. Afficher les livres")
        print("2. Ajouter un livre")
        print("3. Rechercher un livre")
        print("4. Quitter")

        choix = input("Votre choix : ")

        if choix == "1":
            afficher_livres(livres)

        elif choix == "2":
            ajouter_livre(livres)

        elif choix == "3":
            rechercher_livre(livres)

        elif choix == "4":
            print("Au revoir")
            break

        else:
            print("Choix invalide")


menu()