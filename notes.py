from etudiants import trouver_etudiant

MATIERES = ("Python", "Math?matiques", "Anglais")

moyenne = lambda note1, note2, note3: round((note1 + note2 + note3) / 3, 2)


def calculer_moyenne(notes):
    return moyenne(notes["Python"], notes["Math?matiques"], notes["Anglais"])


def saisir_notes():
    matricule = input("Matricule de l'?tudiant : ").strip().upper()
    etudiant = trouver_etudiant(matricule)
    if etudiant is None:
        print("?tudiant introuvable.")
        return

    notes_saisies = {}
    for matiere in MATIERES:
        while True:
            texte = input("Note de " + matiere + " (0-20) : ").strip().replace(",", ".")
            try:
                note = float(texte)
            except ValueError:
                print("Veuillez saisir un nombre.")
                continue
            if note < 0 or note > 20:
                print("La note doit ?tre entre 0 et 20.")
                continue
            notes_saisies[matiere] = note
            break

    etudiant["notes"] = notes_saisies
    print("Notes enregistr?es.")
    print("Moyenne :", calculer_moyenne(notes_saisies))


def generer_bulletin():
    matricule = input("Matricule de l'?tudiant : ").strip().upper()
    etudiant = trouver_etudiant(matricule)
    if etudiant is None:
        print("?tudiant introuvable.")
        return
    if len(etudiant["notes"]) == 0:
        print("Aucune note enregistr?e pour cet ?tudiant.")
        return

    moyenne_generale = calculer_moyenne(etudiant["notes"])
    if moyenne_generale >= 10:
        decision = "ADMIS"
    else:
        decision = "AJOURN?"

    print("=" * 50)
    print("BULLETIN DE NOTES")
    print("=" * 50)
    print("Matricule :", etudiant["matricule"])
    print("Nom :", etudiant["nom"])
    print("Pr?nom :", etudiant["prenom"])
    print("?ge :", etudiant["age"])
    print("Fili?re :", etudiant["filiere"])
    print("-" * 50)
    print("Mati?res                 Notes")
    print("-" * 50)
    for matiere in MATIERES:
        print(matiere, ":", etudiant["notes"][matiere])
    print("-" * 50)
    print("Moyenne g?n?rale :", moyenne_generale)
    print("D?cision :", decision)
    print("=" * 50)
