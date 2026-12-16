# Gestion des étudiants

## 1. Présentation du projet

**Nom du projet :** Gestion des étudiants

Ce projet est une application console écrite en Python. Elle permet de gérer une liste d'étudiants, de saisir leurs notes, de calculer leur moyenne générale et de générer un bulletin avec une décision finale.

L'application est organisée en plusieurs modules afin de séparer les responsabilités : le menu, la gestion des étudiants, la gestion des notes et les calculs statistiques.

## 2. Technologies utilisées

- **Python** : langage principal de l'application.
- **Git** : gestion des versions et historique des modifications.
- **GitHub** : hébergement du dépôt et publication des commits.
- **Visual Studio Code** : éditeur de code utilisé pour le développement.

## 3. Structure du projet

- `main.py` : point d'entrée de l'application. Il lance le programme, affiche le menu principal et dirige l'utilisateur vers les différentes fonctionnalités.
- `menu.py` : contient les fonctions d'affichage du menu principal et du sous-menu d'affichage des étudiants.
- `etudiants.py` : gère les étudiants : ajout, vérification du matricule, affichage, recherches, appartenance à la liste et tri.
- `notes.py` : gère la saisie des notes, le calcul de la moyenne et la génération du bulletin.
- `statistiques.py` : module local destiné aux statistiques de la classe ; il n'est pas concerné par les parties 6 et 7.

## 4. Prérequis

Python doit être installé sur l'ordinateur avant de lancer l'application.

Il est également recommandé d'utiliser un éditeur de texte comme Visual Studio Code pour consulter et modifier le code source.

## 5. Installation et lancement de l'application

1. Récupérer le dépôt depuis GitHub :

   ```bash
   git clone https://github.com/ulysseferlindacosta-glitch/Projet_fil_rouge_python1.git
   ```

2. Ouvrir le dossier du projet :

   ```bash
   cd Projet_fil_rouge_python1
   ```

3. Ouvrir un terminal dans ce dossier.

4. Lancer l'application avec Python :

   ```bash
   python main.py
   ```

   Sous Windows, si la commande `python` ne fonctionne pas, il est possible d'utiliser :

   ```bash
   py main.py
   ```

## 6. Fonctionnalités de l'application

Les fonctionnalités réalisées dans les parties 1 à 7 sont les suivantes :

- **Enregistrement des étudiants** : saisie du matricule, du nom, du prénom, de l'âge et de la filière, avec contrôle du matricule unique et de l'âge.
- **Gestion des informations** : affichage des informations principales d'un étudiant.
- **Gestion des filières** : utilisation des filières GELO, SRT et DevWeb.
- **Gestion de la liste des étudiants** : affichage de la liste complète, comptage des étudiants et affichage d'un étudiant par indice.
- **Recherche et tri** : recherche par matricule, vérification de l'appartenance et tri selon plusieurs critères.
- **Saisie et gestion des notes** : saisie des notes en Python, Mathématiques et Anglais, avec vérification que chaque note est comprise entre 0 et 20 inclus et possibilité de corriger une saisie invalide.
- **Calcul des moyennes** : calcul automatique de la moyenne des trois matières avec la formule `(Python + Mathématiques + Anglais) / 3`.
- **Génération des bulletins** : recherche d'un étudiant par matricule, affichage de ses informations, de ses trois notes et de sa moyenne générale.
- **Décisions ADMIS / AJOURNÉ** : l'étudiant est déclaré ADMIS si sa moyenne est supérieure ou égale à 10/20, sinon AJOURNÉ.

Un bulletin ne peut pas être généré si les notes de l'étudiant ne sont pas encore enregistrées.

## 7. Captures d'écran de l'application

Les emplacements ci-dessous sont réservés aux futures captures d'écran. Le dossier `captures` et les images doivent être ajoutés manuellement.

### Affichage du menu principal

![Affichage du menu principal](captures/menu_principal.png)

### Ajout d'un étudiant

![Ajout d'un étudiant](captures/ajout_etudiant.png)

### Affichage de la liste des étudiants

![Affichage de la liste des étudiants](captures/liste_etudiants.png)

### Recherche d'un étudiant

![Recherche d'un étudiant](captures/recherche_etudiant.png)

### Saisie des notes

![Saisie des notes](captures/saisie_notes.png)

### Calcul de la moyenne

![Calcul de la moyenne](captures/calcul_moyenne.png)

### Génération du bulletin

![Génération du bulletin](captures/bulletin.png)

### Affichage de la décision ADMIS / AJOURNÉ

![Affichage de la décision ADMIS / AJOURNÉ](captures/decision_admis_ajourne.png)

## 8. Auteur

**MAGANGA DACOSTA Ulysse Ferlin**

Projet réalisé dans le cadre du Projet Fil Rouge Python 1.
