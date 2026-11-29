# Le module json sert à convertir le résultat (slides 33 et 49).
import json


# On précise le type du paramètre et du retour (slides 40 et 41).
def B(moyenne: float) -> bool:
    # La comparaison renvoie True à partir de 10 (slide 34).
    return moyenne >= 10


def A(students: list) -> str:
    # On prépare une liste pour les résultats (slide 26).
    resultats = []

    # On parcourt les étudiants avec une boucle for (slide 38).
    for student in students:
        # La moyenne est le quatrième élément du tuple (slides 24 et 28).
        moyenne = float(student[3])

        # B vérifie la moyenne, puis on choisit la mention (slides 35 et 40).
        if B(moyenne):
            resultat = "ADMIS"
        else:
            resultat = "AJOURNE"

        # On ajoute un dictionnaire avec le matricule et la mention (slides 27 et 31).
        resultats.append({"mat": student[0], "result": resultat})

    # On retourne la liste encodée en JSON (slides 33 et 40).
    return json.dumps(resultats)


def C(students: list) -> None:
    # On appelle B pour chaque étudiant avant l'affichage (slides 38 et 40).
    for student in students:
        if B(float(student[3])):
            resultat = "ADMIS"
        else:
            resultat = "AJOURNE"

        # La f-string permet d'afficher « matricule: résultat » (slides 16 et 55).
        print(f"{student[0]}: {resultat}")


# Le programme démarre ici quand on lance le fichier (slide 55).
if __name__ == "__main__":
    # Les données sont rangées dans une liste de tuples (slides 26 et 28).
    students = [
        (1000, "JOHN", "DOE", 14, 5),
        (2000, "BOB", "CARLTON", 7, 1),
        (3000, "RAYANE", "SMITH", 13, 3),
    ]

    C(students)
