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
