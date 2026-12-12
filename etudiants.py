FILIERES = ("GELO", "SRT", "DevWeb")

etudiants = []


def afficher_filieres():
    print("Filières disponibles :")
    for filiere in FILIERES:
        print("-", filiere)
    print("Nombre de filières :", len(FILIERES))


def trouver_etudiant(matricule):
    for etudiant in etudiants:
        if etudiant["matricule"] == matricule:
            return etudiant
    return None


def afficher_etudiant(etudiant):
    print("Matricule :", etudiant["matricule"])
    print("Nom :", etudiant["nom"])
    print("Prénom :", etudiant["prenom"])
    print("Âge :", etudiant["age"])
    print("Filière :", etudiant["filiere"])
    print("------------------------------")


def ajouter_etudiant():
    print("\n--- Ajouter un étudiant ---")
    matricule = input("Matricule : ").strip().upper()

    if trouver_etudiant(matricule) is not None:
        print("Erreur : ce matricule existe déjà.")
        return

    nom = input("Nom : ").strip().upper()
    prenom = input("Prénom : ").strip().capitalize()

    age_texte = input("Âge : ").strip()
    if age_texte.isdigit() == False:
        print("Erreur : l'âge doit être un nombre.")
        return
    age = int(age_texte)
    if age < 16:
        print("Erreur : l'âge doit être au moins 16 ans.")
        return

    afficher_filieres()
    filiere = input("Filière : ").strip()
    if filiere not in FILIERES:
        print("Erreur : cette filière n'existe pas.")
        return

    etudiant = {
        "matricule": matricule,
        "nom": nom,
        "prenom": prenom,
        "age": age,
        "filiere": filiere,
        "notes": {},
    }
    etudiants.append(etudiant)
    print("Étudiant ajouté avec succès :")
    afficher_etudiant(etudiant)


def afficher_etudiants():
    if len(etudiants) == 0:
        print("Aucun étudiant enregistré.")
        return
    print("Nombre total d'étudiants :", len(etudiants))
    for etudiant in etudiants:
        afficher_etudiant(etudiant)


def rechercher_etudiant():
    matricule = input("Matricule à rechercher : ").strip().upper()
    etudiant = trouver_etudiant(matricule)
    if etudiant is None:
        print("Étudiant introuvable.")
    else:
        print("Étudiant trouvé :")
        afficher_etudiant(etudiant)
