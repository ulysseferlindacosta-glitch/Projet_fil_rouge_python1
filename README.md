# Gestion des ?tudiants

## 1. Pr?sentation

Ce projet est une petite application en Python que j'ai r?alis?e dans le cadre du Projet Fil Rouge Python 1.

Elle permet de g?rer une classe d'?tudiants. Avec ce programme, on peut enregistrer des ?tudiants, garder leurs informations, saisir leurs notes, calculer leurs moyennes et voir les r?sultats de la classe.

## 2. Les fonctionnalit?s

Le programme permet de faire les actions suivantes :

- Ajouter un ?tudiant.
- Afficher la liste des ?tudiants.
- Rechercher un ?tudiant avec son matricule.
- G?rer les fili?res (GELO, SRT, DevWeb).
- G?rer la liste des ?tudiants (nombre, affichage par indice, v?rification, tri).
- Enregistrer les notes d'un ?tudiant.
- Calculer la moyenne d'un ?tudiant.
- G?n?rer le bulletin d'un ?tudiant avec la d?cision (admis ou ajourn?).
- Afficher les statistiques de la classe.

## 3. Les fichiers du projet

- `main.py` : c'est le fichier qui lance l'application.
- `menu.py` : il contient le menu et g?re les choix de l'utilisateur.
- `etudiants.py` : il g?re les informations des ?tudiants et la liste.
- `notes.py` : il g?re la saisie des notes, le calcul des moyennes et les bulletins.
- `statistiques.py` : il calcule et affiche les statistiques de la classe.

## 4. Ce qu'il faut pour lancer le projet

Il faut avoir Python install? sur l'ordinateur.

Un ?diteur comme VS Code peut aider ? ouvrir le projet, mais ce n'est pas obligatoire.

## 5. Comment lancer l'application

1. T?l?charger ou cloner le projet.
2. Ouvrir le dossier du projet dans VS Code.
3. Ouvrir le terminal dans ce dossier.
4. Lancer la commande :

```bash
python main.py
```

Sur Windows, si la commande `python` ne fonctionne pas, on peut aussi essayer :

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
