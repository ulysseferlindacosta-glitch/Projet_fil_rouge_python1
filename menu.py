from etudiants import (
    afficher_etudiants,
    afficher_nombre_etudiants,
    afficher_par_indice,
    ajouter_etudiant,
    ajouter_plusieurs_etudiants,
    rechercher_etudiant,
    trier_etudiants,
    verifier_appartenance,
)
from notes import generer_bulletin, saisir_notes
from statistiques import statistiques_classe


def afficher_menu():
    print("=" * 40)
    print(" GESTION DES ETUDIANTS")
    print("=" * 40)
    print("1. Ajouter un ?tudiant")
    print("2. Afficher les ?tudiants")
    print("3. Rechercher un ?tudiant")
    print("4. Enregistrer les notes")
    print("5. Afficher le bulletin d'un ?tudiant")
    print("6. Afficher les statistiques")
    print("7. Quitter")
    print("=" * 40)


def afficher_sous_menu_affichage():
    print("--- AFFICHAGE DES ETUDIANTS ---")
    print("1. Liste compl?te")
    print("2. Nombre total d'?tudiants")
    print("3. ?tudiant par indice")
    print("4. V?rifier l'appartenance d'un ?tudiant")
    print("5. Trier les ?tudiants")
    print("6. Retour")
    print("-" * 40)


def gerer_affichage():
    while True:
        afficher_sous_menu_affichage()
        choix = input("Votre choix : ").strip()
        if choix == "1":
            afficher_etudiants()
        elif choix == "2":
            afficher_nombre_etudiants()
        elif choix == "3":
            afficher_par_indice()
        elif choix == "4":
            verifier_appartenance()
        elif choix == "5":
            trier_etudiants()
        elif choix == "6":
            return
        else:
            print("Choix invalide.")


def lancer_application():
    print("Enregistrement du premier ?tudiant :")
    ajouter_etudiant()

    while True:
        afficher_menu()
        choix = input("Votre choix : ").strip()
        if choix == "1":
            ajouter_plusieurs_etudiants()
        elif choix == "2":
            gerer_affichage()
        elif choix == "3":
            rechercher_etudiant()
        elif choix == "4":
            saisir_notes()
        elif choix == "5":
            generer_bulletin()
        elif choix == "6":
            statistiques_classe()
        elif choix == "7":
            print("Au revoir !")
            break
        else:
            print("Choix invalide.")
