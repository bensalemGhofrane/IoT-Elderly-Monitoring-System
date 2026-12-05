# 06 – Programmation avec MicroPython

## 1. Introduction

La programmation du système est réalisée avec **MicroPython**, un langage adapté aux cartes électroniques comme l'ESP32.

Le programme permet de récupérer les informations provenant des capteurs, de les traiter et de déclencher une alerte lorsque certaines valeurs dépassent les seuils définis.

## 2. Organisation du programme

Le programme présenté dans le projet repose sur plusieurs parties :

- **Importation des bibliothèques :** préparation des bibliothèques nécessaires au fonctionnement des composants.
- **Configuration Wi-Fi et e-mail :** préparation de la connexion réseau et du mécanisme d'envoi des alertes.
- **Fonctions de contrôle et d'affichage :** gestion des composants et affichage des informations.
- **Initialisation des composants :** préparation des capteurs et des autres éléments du système.
- **Surveillance continue :** lecture et traitement des données pour détecter les situations nécessitant une alerte.

## 3. Traitement des données

L'ESP32 récupère les données des capteurs connectés. Le programme traite ensuite ces informations et les compare aux seuils prédéfinis.

Cette étape permet d'identifier les situations anormales et de déclencher le mécanisme d'alerte prévu dans le système.

## 4. Envoi des alertes

Lorsque le programme détecte une valeur dépassant un seuil défini, le système déclenche une alerte.

Le projet prévoit notamment l'envoi d'un e-mail aux proches ou aux personnes responsables afin de les informer de la situation.

## 5. Sécurité de la configuration

Les informations confidentielles utilisées pour la connexion Wi-Fi et l'envoi des e-mails ne doivent pas être publiées dans le dépôt GitHub.

Les mots de passe et les clés d'accès doivent être remplacés par des valeurs fictives dans les exemples de code.

## 6. Conclusion

Le programme MicroPython assure la coordination entre les différents composants du système. Il permet à l'ESP32 de surveiller les données reçues, de les traiter et de déclencher les alertes nécessaires.

## 7. Fichiers source du projet

L'implémentation du système est organisée dans le dossier `src/` :

- `main.py` : programme principal et gestion des capteurs.
- `ssd1306.py` : gestion de l'écran OLED.
- `umail.py` : gestion de l'envoi des e-mails.
- `diagram.json` : configuration du circuit de simulation Wokwi.

[Accéder au dossier source](../src/)

**Remarque :** Les identifiants Wi-Fi et e-mail doivent être configurés avant l'exécution du programme. Les mots de passe personnels ne doivent jamais être publiés sur GitHub.
