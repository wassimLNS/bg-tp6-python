# On utilise json pour les valeurs retournées (slides 33 et 49).
import json


# Les paramètres et le retour sont typés (slides 40 et 41).
def deposer(c: dict, somme: float) -> str:
    # Le montant doit être positif et fini (slides 34 et 35).
    if not 0 < somme < float("inf"):
        return json.dumps({"erreur": "Montant invalide"})

    # On ajoute la somme au solde du dictionnaire (slides 31 et 34).
    c["solde"] += somme
    return json.dumps({"compte": c["nom"], "solde": c["solde"]})


def retirer(c: dict, somme: float) -> str:
    # Même vérification que pour un dépôt (slides 34 et 35).
    if not 0 < somme < float("inf"):
        return json.dumps({"erreur": "Montant invalide"})

    # On refuse le retrait si le compte n'a pas assez d'argent (slide 35).
    if somme > c["solde"]:
        return json.dumps({"erreur": "Solde insuffisant"})

    c["solde"] -= somme
    return json.dumps({"compte": c["nom"], "solde": c["solde"]})


def afficher(c: list) -> str:
    # On additionne les soldes avec une boucle (slides 24, 34 et 38).
    total = 0
    for compte in c:
        total += compte["solde"]

    # On affiche le total et on le retourne en JSON (slides 16, 33 et 40).
    print("Solde total :", total)
    return json.dumps({"total": total})


def filtre1000(c: list) -> str:
    # On garde les comptes qui ont au moins 1000 (slides 26, 35 et 38).
    comptes = []
    for compte in c:
        if compte["solde"] >= 1000:
            # Chaque résultat contient le nom du compte et son solde (slides 27 et 31).
            comptes.append({"compte": compte["nom"], "solde": compte["solde"]})

    return json.dumps(comptes)


def trier(c: list) -> str:
    # On trie une copie pour garder l'ordre de C (slide 27).
    comptes = c.copy()
    # La lambda donne le solde comme critère, du plus grand au plus petit (slides 27 et 42).
    comptes.sort(key=lambda compte: compte["solde"], reverse=True)

    # On prépare la liste de dictionnaires à retourner en JSON (slides 32 et 39).
    resultats = [{"compte": compte["nom"], "solde": compte["solde"]} for compte in comptes]
    return json.dumps(resultats)


# Les exemples s'exécutent seulement quand on lance ce fichier (slide 55).
if __name__ == "__main__":
    # C est une liste de comptes, chaque compte est un dictionnaire (slides 26 et 32).
    C = [
        {"nom": "compte1", "solde": 1000},
        {"nom": "compte2", "solde": 500},
        {"nom": "compte3", "solde": 3000},
    ]

    # On appelle les fonctions et on affiche leurs résultats (slides 16 et 40).
    print("Dépôt :", deposer(C[0], 500.0))
    print("Retrait :", retirer(C[1], 200.0))
    afficher(C)
    print("Comptes avec au moins 1000 :", filtre1000(C))
    print("Comptes triés :", trier(C))
