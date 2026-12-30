# Gestionnaire de Bibliothèque

## Présentation
Ce projet est un gestionnaire de bibliothèque développé en Python.

Il utilise l'API Open Library pour rechercher des livres sur Internet et permet de gérer une collection de livres.

## Fonctionnalités
- Afficher les livres.
- Ajouter un livre.
- Rechercher un livre avec l'API Open Library.
- Enregistrer les livres dans un fichier JSON.
- Charger les données au démarrage.
- Quitter le programme.

## Organisation des fichiers
- `main.py` : programme principal et menu.
- `api.py` : connexion à l'API Open Library.
- `fichier.py` : lecture et sauvegarde des données.
- `livres.json` : stockage des livres.

## Technologies utilisées
- Python
- Open Library API
- JSON
- Visual Studio Code
- Git et GitHub

## Exécution du projet

Dans le terminal, exécuter la commande :

```bash
python main.py
```

## Stockage des données
Les livres sont sauvegardés dans le fichier `livres.json` afin de conserver les données entre les exécutions du programme.