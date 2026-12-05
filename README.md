
# 🏡 Station de surveillance pour les personnes âgées

## 📌 Présentation du projet

Ce projet consiste à concevoir et à réaliser une station intelligente de surveillance destinée aux personnes âgées, basée sur une carte **ESP32** et programmée en **MicroPython**.

Le système permet de surveiller certains paramètres de l'environnement, de détecter les situations inhabituelles et d'envoyer des notifications par e-mail afin de faciliter le suivi à distance.

Il repose sur plusieurs capteurs et composants électroniques permettant de collecter les données et de déclencher des alertes en fonction des conditions détectées.

## 🎯 Objectifs du projet

- Surveiller la température et l'humidité de l'environnement.
- Détecter la présence ou l'absence de mouvement.
- Détecter la présence de gaz.
- Afficher les informations sur un écran OLED.
- Déclencher des alertes sonores et visuelles.
- Envoyer des notifications par e-mail en cas de situation inhabituelle.
- Conserver un historique des événements détectés.

## 🛠️ Matériel utilisé

Les principaux composants utilisés dans ce projet sont :

- ESP32
- Capteur de température et d'humidité DHT22
- Capteur de gaz
- Capteur de mouvement PIR
- Écran OLED SSD1306
- Buzzer
- LED rouge

### Aperçu du matériel

![Matériel utilisé](images/materiel-utilise.png)

## 💻 Technologies utilisées

- **MicroPython** : programmation de la carte ESP32.
- **Wokwi** : simulation du circuit électronique.
- **SSD1306** : gestion de l'écran OLED.
- **uMail** : envoi des notifications par e-mail.
- **Wi-Fi** : connexion réseau pour l'envoi des alertes.

## 🏗️ Architecture du système

Le système repose sur une carte ESP32 qui collecte les informations provenant des différents capteurs.

Après le traitement des données, l'ESP32 peut afficher les informations sur l'écran OLED, activer les alertes sonores et visuelles ou envoyer une notification par e-mail.

### Schéma de câblage

![Schéma de câblage](images/schema-cablage.png)

## ⚙️ Fonctionnement du système

Le système assure plusieurs fonctions de surveillance :

1. **Surveillance de la température et de l'humidité** à l'aide du capteur DHT22.
2. **Détection de gaz** à l'aide du capteur de gaz.
3. **Détection de mouvement** grâce au capteur PIR.
4. **Affichage des informations** sur l'écran OLED.
5. **Déclenchement des alertes** sonores et visuelles selon les conditions détectées.
6. **Envoi de notifications par e-mail** en cas d'événement nécessitant une attention particulière.
7. **Enregistrement de l'historique** des événements.

### Illustration du fonctionnement

![Fonctionnement du système](images/fonctionnement-systeme.png)

### Alertes et historique

![Alertes et historique](images/alertes-et-historique.png)

## 📂 Structure du dépôt

```text
IoT-Elderly-Monitoring-System/
│
├── src/
│   ├── main.py
│   ├── ssd1306.py
│   ├── umail.py
│   ├── diagram.json
│   └── README.md
│
├── docs/
│   ├── 01-Introduction.md
│   ├── 02-Architecture-Systeme.md
│   ├── 03-Materiel-Utilise.md
│   ├── 04-Schema-de-Cablage.md
│   ├── 05-Fonctionnement.md
│   ├── 06-Programmation-MicroPython.md
│   ├── 07-Tests-et-Simulation.md
│   └── 08-Conclusion-et-Perspectives.md
│
├── images/
│
├── videos/
│   └── simulation-wokwi.mp4
│
├── README.md
└── .gitignore
```

## 📚 Documentation du projet

Les différentes étapes de conception et de réalisation sont détaillées dans les fichiers suivants :

| Fichier | Description |
|---|---|
| [01 – Introduction](docs/01-Introduction.md) | Présentation générale et objectifs du projet |
| [02 – Architecture du système](docs/02-Architecture-Systeme.md) | Architecture globale et organisation du système |
| [03 – Matériel utilisé](docs/03-Materiel-Utilise.md) | Présentation des composants électroniques |
| [04 – Schéma de câblage](docs/04-Schema-de-Cablage.md) | Connexions entre l'ESP32 et les composants |
| [05 – Fonctionnement](docs/05-Fonctionnement.md) | Description du fonctionnement du système |
| [06 – Programmation MicroPython](docs/06-Programmation-MicroPython.md) | Présentation du code et des bibliothèques |
| [07 – Tests et simulation](docs/07-Tests-et-Simulation.md) | Tests réalisés et simulation du système |
| [08 – Conclusion et perspectives](docs/08-Conclusion-et-Perspectives.md) | Bilan du projet et améliorations possibles |

## 🎥 Démonstration du projet

Une vidéo présente la simulation du système réalisée avec Wokwi.

[🎥 Télécharger la vidéo de simulation](videos/simulation-wokwi.mp4)

## 💻 Code source

Le dossier [`src/`](src/) contient les fichiers nécessaires à la programmation et à la simulation du projet.

| Fichier | Description |
|---|---|
| [main.py](src/main.py) | Programme principal du système |
| [ssd1306.py](src/ssd1306.py) | Bibliothèque de gestion de l'écran OLED |
| [umail.py](src/umail.py) | Bibliothèque d'envoi des e-mails |
| [diagram.json](src/diagram.json) | Configuration du circuit électronique dans Wokwi |
| [README.md](src/README.md) | Présentation du code source et instructions |

## 🚀 Perspectives

Plusieurs améliorations peuvent être envisagées :

- Ajouter de nouveaux capteurs pour enrichir la surveillance.
- Améliorer l'interface d'affichage.
- Développer une interface web pour consulter les données à distance.
- Ajouter une base de données pour stocker l'historique.
- Améliorer le système de notification et de suivi.

## 👩‍💻 Réalisation

Projet réalisé par :

- **Ghofrane Ben Salem**

Dans le cadre de la matière **MicroPython** à la **Faculté des Sciences de Sfax (FSS)**.

---
