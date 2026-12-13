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


def ajouter_plusieurs_etudiants():
    while True:
        ajouter_etudiant()
        reponse = input("Ajouter un autre étudiant ? (o/n) : ").strip().lower()
        if reponse != "o" and reponse != "oui":
            break


def afficher_etudiants():
    if len(etudiants) == 0:
        print("Aucun étudiant enregistré.")
        return
    print("Nombre total d'étudiants :", len(etudiants))
    for etudiant in etudiants:
        afficher_etudiant(etudiant)


def afficher_nombre_etudiants():
    print("Nombre total d'étudiants :", len(etudiants))


def afficher_par_indice():
    if len(etudiants) == 0:
        print("Aucun étudiant enregistré.")
        return
    print("Indice entre 0 et", len(etudiants) - 1)
    texte = input("Indice : ").strip()
    if texte.isdigit() == False:
        print("Erreur : indice invalide.")
        return
    indice = int(texte)
    if indice < 0 or indice >= len(etudiants):
        print("Erreur : indice invalide.")
        return
    afficher_etudiant(etudiants[indice])


def rechercher_etudiant():
    matricule = input("Matricule à rechercher : ").strip().upper()
    etudiant = trouver_etudiant(matricule)
    if etudiant is None:
        print("Étudiant introuvable.")
    else:
        print("Étudiant trouvé :")
        afficher_etudiant(etudiant)


def verifier_appartenance():
    matricule = input("Matricule à vérifier : ").strip().upper()
    if trouver_etudiant(matricule) is None:
        print("Cet étudiant n'est pas dans la liste.")
    else:
        print("Cet étudiant est dans la liste.")


def trier_etudiants():
    if len(etudiants) == 0:
        print("Aucun étudiant enregistré.")
        return
    print("Trier par : 1.Matricule 2.Nom 3.Âge 4.Filière")
    choix = input("Votre choix : ").strip()
    if choix == "1":
        etudiants.sort(key=lambda e: e["matricule"])
    elif choix == "2":
        etudiants.sort(key=lambda e: e["nom"])
    elif choix == "3":
        etudiants.sort(key=lambda e: e["age"])
    elif choix == "4":
        etudiants.sort(key=lambda e: e["filiere"])
    else:
        print("Choix invalide.")
        return
    afficher_etudiants()
