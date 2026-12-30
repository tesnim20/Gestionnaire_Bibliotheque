import json
from urllib.request import urlopen
from urllib.parse import quote


def rechercher_api(titre):

    url = "https://openlibrary.org/search.json?title=" + quote(titre)

    try:
        reponse = urlopen(url, timeout=10)
        donnees = json.loads(reponse.read().decode("utf-8"))
        reponse.close()

        livres = []

        for livre in donnees["docs"][:10]:

            titre_livre = livre.get("title", "Inconnu")

            auteurs = livre.get("author_name", ["Inconnu"])

            annee = livre.get("first_publish_year", "Inconnue")

            livre_info = {
                "titre": titre_livre,
                "auteur": auteurs[0],
                "annee": str(annee)
            }

            livres.append(livre_info)

        return livres

    except Exception:
        print("Erreur de connexion ou API indisponible")
        return []