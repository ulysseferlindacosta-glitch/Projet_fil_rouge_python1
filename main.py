from etudiants import ajouter_etudiant, afficher_etudiants, rechercher_etudiant
from menu import afficher_menu


def main():
    print("Bienvenue dans l'application de gestion des étudiants.")

    while True:
        afficher_menu()
        choix = input("Votre choix : ").strip()
        if choix == "1":
            ajouter_etudiant()
        elif choix == "2":
            afficher_etudiants()
        elif choix == "3":
            rechercher_etudiant()
        elif choix == "4":
            print("Fonctionnalité à venir.")
        elif choix == "5":
            print("Fonctionnalité à venir.")
        elif choix == "6":
            print("Fonctionnalité à venir.")
        elif choix == "7":
            print("Au revoir !")
            break
        else:
            print("Choix invalide.")


if __name__ == "__main__":
    main()
