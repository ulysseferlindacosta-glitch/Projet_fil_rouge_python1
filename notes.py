from etudiants import trouver_etudiant

MATIERES = ("Python", "Mathématiques", "Anglais")

moyenne = lambda note1, note2, note3: round((note1 + note2 + note3) / 3, 2)


def calculer_moyenne(notes):
    return moyenne(notes["Python"], notes["Mathématiques"], notes["Anglais"])


def saisir_notes():
    matricule = input("Matricule de l'étudiant : ").strip().upper()
    etudiant = trouver_etudiant(matricule)
    if etudiant is None:
        print("Étudiant introuvable.")
        return

    notes = {}
    for matiere in MATIERES:
        while True:
            texte = input("Note de " + matiere + " (0-20) : ").strip().replace(",", ".")
            try:
                note = float(texte)
            except ValueError:
                print("Veuillez saisir un nombre.")
                continue
            if note < 0 or note > 20:
                print("La note doit être entre 0 et 20.")
                continue
            notes[matiere] = note
            break

    etudiant["notes"] = notes
    print("Notes enregistrées.")
    print("Moyenne :", calculer_moyenne(notes))


def generer_bulletin():
    matricule = input("Matricule de l'étudiant : ").strip().upper()
    etudiant = trouver_etudiant(matricule)
    if etudiant is None:
        print("Étudiant introuvable.")
        return
    if len(etudiant["notes"]) == 0:
        print("Aucune note enregistrée pour cet étudiant.")
        return

    moyenne_generale = calculer_moyenne(etudiant["notes"])
    if moyenne_generale >= 10:
        decision = "ADMIS"
    else:
        decision = "AJOURNÉ"

    print("=" * 50)
    print("BULLETIN DE NOTES")
    print("=" * 50)
    print("Matricule :", etudiant["matricule"])
    print("Nom :", etudiant["nom"])
    print("Prénom :", etudiant["prenom"])
    print("Âge :", etudiant["age"])
    print("Filière :", etudiant["filiere"])
    print("-" * 50)
    print("Matières                 Notes")
    print("-" * 50)
    for matiere in MATIERES:
        print(matiere, ":", etudiant["notes"][matiere])
    print("-" * 50)
    print("Moyenne générale :", moyenne_generale)
    print("Décision :", decision)
    print("=" * 50)
