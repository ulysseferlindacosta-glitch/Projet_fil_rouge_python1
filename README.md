# Gestion des étudiants

## 1. Présentation

Ce projet est une petite application en Python que j'ai réalisée dans le cadre du Projet Fil Rouge Python 1.

Elle permet de gérer une classe d'étudiants. Avec ce programme, on peut enregistrer des étudiants, conserver leurs informations, saisir leurs notes, calculer leurs moyennes et consulter les résultats de la classe.

## 2. Les fonctionnalités

Le programme permet d'effectuer les actions suivantes :

- Ajouter un étudiant.
- Afficher la liste des étudiants.
- Rechercher un étudiant à l'aide de son matricule.
- Gérer les filières (GELO, SRT, DevWeb).
- Gérer la liste des étudiants (nombre, affichage par indice, vérification de présence et tri).
- Enregistrer les notes d'un étudiant.
- Calculer la moyenne d'un étudiant.
- Générer le bulletin d'un étudiant avec sa décision (admis ou ajourné).
- Afficher les statistiques de la classe.

## 3. Les fichiers du projet

- `main.py` : lance l'application.
- `menu.py` : contient le menu et gère les choix de l'utilisateur.
- `etudiants.py` : gère les informations des étudiants et la liste des étudiants.
- `notes.py` : gère la saisie des notes, le calcul des moyennes et la génération des bulletins.
- `statistiques.py` : calcule et affiche les statistiques de la classe.

## 4. Ce qu'il faut pour lancer le projet

Il faut avoir Python installé sur l'ordinateur.

Un éditeur de code comme VS Code peut aider à ouvrir et à modifier le projet, mais il n'est pas obligatoire.

## 5. Comment lancer l'application

1. Télécharger ou cloner le projet.
2. Ouvrir le dossier du projet dans VS Code.
3. Ouvrir le terminal dans ce dossier.
4. Exécuter la commande suivante :

```bash
python main.py
```

Sur Windows, si la commande `python` ne fonctionne pas, on peut également essayer :

```bash
py main.py
```
## 6. Captures d'?cran

Les images ci-dessous correspondent aux emplacements pr?vus pour les captures d'?cran du projet.

### Affichage du menu principal

![Affichage du menu principal](captures/menu_principal.png)

### Ajout d'un ?tudiant

![Ajout d'un ?tudiant](captures/ajout_etudiant.png)

### Affichage de la liste des ?tudiants

![Affichage de la liste des ?tudiants](captures/liste_etudiants.png)

### Recherche d'un ?tudiant

![Recherche d'un ?tudiant](captures/recherche_etudiant.png)

### Saisie des notes

![Saisie des notes](captures/saisie_notes.png)

### Calcul de la moyenne

![Calcul de la moyenne](captures/calcul_moyenne.png)

### G?n?ration du bulletin

![G?n?ration du bulletin](captures/bulletin.png)

### Affichage de la d?cision ADMIS / AJOURN?

![Affichage de la d?cision ADMIS / AJOURN?](captures/decision_admis_ajourne.png)

## 7. Auteur

MAGANGA DACOSTA Ulysse Ferlin

Projet Fil Rouge Python 1
