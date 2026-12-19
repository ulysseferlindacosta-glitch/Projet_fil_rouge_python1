from etudiants import etudiants
from notes import calculer_moyenne


def statistiques_classe():
    total = len(etudiants)
    evalues = 0
    admis = 0
    ajournes = 0
    somme = 0
    meilleure_moyenne = None
    plus_faible_moyenne = None
    meilleur_etudiant = None
    plus_faible_etudiant = None
    liste_15 = []

    if total == 0:
        print("=" * 50)
        print("STATISTIQUES DE LA CLASSE")
        print("=" * 50)
        print("Aucun ?tudiant enregistr?.")
        print("=" * 50)
        return

    for etudiant in etudiants:
        notes = etudiant["notes"]
        if len(notes) == 0:
            continue

        moy = calculer_moyenne(notes)
        evalues = evalues + 1
        somme = somme + moy

        if moy >= 10:
            admis = admis + 1
        else:
            ajournes = ajournes + 1

        if meilleure_moyenne is None or moy > meilleure_moyenne:
            meilleure_moyenne = moy
            meilleur_etudiant = etudiant

        if plus_faible_moyenne is None or moy < plus_faible_moyenne:
            plus_faible_moyenne = moy
            plus_faible_etudiant = etudiant

        if moy >= 15:
            liste_15.append((etudiant, moy))

    print("=" * 50)
    print("STATISTIQUES DE LA CLASSE")
    print("=" * 50)
    print("Nombre total d'?tudiants inscrits :", total)
    print("Nombre d'?tudiants ayant des notes :", evalues)
    print("Nombre d'?tudiants admis :", admis)
    print("Nombre d'?tudiants ajourn?s :", ajournes)

    if evalues == 0:
        print("Aucun ?tudiant n'a encore ?t? ?valu?.")
        print("=" * 50)
        return

    moyenne_classe = round(somme / evalues, 2)
    print("Moyenne g?n?rale de la classe :", moyenne_classe)
    print("Meilleure moyenne :", meilleure_moyenne, "-", meilleur_etudiant["prenom"], meilleur_etudiant["nom"])
    print("Plus faible moyenne :", plus_faible_moyenne, "-", plus_faible_etudiant["prenom"], plus_faible_etudiant["nom"])
    print("?tudiants ayant une moyenne >= 15/20 :")
    if len(liste_15) == 0:
        print("- Aucun")
    else:
        for etudiant, moy in liste_15:
            print("-", etudiant["prenom"], etudiant["nom"], ":", moy)
    print("=" * 50)
