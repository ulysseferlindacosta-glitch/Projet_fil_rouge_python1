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
from menu import afficher_menu, afficher_sous_menu_affichage
from notes import generer_bulletin, saisir_notes
from statistiques import statistiques_classe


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


def main():
    print("Bienvenue dans l'application de gestion des ?tudiants.")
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


if __name__ == "__main__":
    main()
