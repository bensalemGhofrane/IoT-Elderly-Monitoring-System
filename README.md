# 🏡 Station de surveillance pour les personnes âgées

## 📌 Présentation du projet

Ce projet consiste à développer une station de surveillance intelligente destinée aux personnes âgées vivant seules.

Basée sur une carte **ESP32** et le langage **MicroPython**, cette solution permet de surveiller différents paramètres de l'environnement et de détecter certaines situations anormales.

Le système peut déclencher des alertes par e-mail afin d'informer les proches ou les personnes responsables.

## 🎯 Objectifs

- Assurer la surveillance à distance d'une personne âgée.
- Surveiller les paramètres de l'environnement.
- Détecter les situations anormales.
- Envoyer automatiquement des alertes par e-mail.

## 🛠️ Technologies et matériel utilisés

- ESP32
- MicroPython
- Wokwi
- Capteur DHT22
- Capteur de gaz
- Capteur de mouvement PIR
- Écran OLED
- LED
- Buzzer

## 🏗️ Architecture et fonctionnement

L'ESP32 récupère les informations provenant des capteurs. Le programme MicroPython traite les données et les compare aux seuils prédéfinis.

Lorsqu'une anomalie est détectée, le système déclenche une alerte et peut envoyer un e-mail aux personnes concernées.

## 📷 Aperçu du projet

### Matériel utilisé

![Matériel utilisé](images/materiel-utilise.png)

### Schéma de câblage

![Schéma de câblage](images/schema-cablage.png)

### Fonctionnement général

![Fonctionnement du système](images/fonctionnement-systeme.png)

### Simulation Wokwi

🎥 [Voir la vidéo de simulation](videos/simulation-wokwi.mp4)

### Alertes et historique

![Alertes et historique](images/alertes-et-historique.png)

## 📂 Structure du repository

```text
IoT-Elderly-Monitoring-System/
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
│   ├── materiel-utilise.png
│   ├── schema-cablage.png
│   ├── fonctionnement-systeme.png
│   ├── simulation-wokwi.png
│   └── alertes-et-historique.png
│
├── README.md
└── .gitignore
```

## 📚 Documentation

| Fichier | Description |
|---|---|
| [Introduction](docs/01-Introduction.md) | Présentation et objectifs |
| [Architecture](docs/02-Architecture-Systeme.md) | Architecture du système |
| [Matériel utilisé](docs/03-Materiel-Utilise.md) | Composants électroniques |
| [Schéma de câblage](docs/04-Schema-de-Cablage.md) | Connexions des composants |
| [Fonctionnement](docs/05-Fonctionnement.md) | Logique de fonctionnement |
| [Programmation](docs/06-Programmation-MicroPython.md) | Développement MicroPython |
| [Tests et simulation](docs/07-Tests-et-Simulation.md) | Simulation Wokwi |
| [Conclusion](docs/08-Conclusion-et-Perspectives.md) | Bilan et améliorations |

## 🚀 Perspectives

- Ajouter de nouveaux capteurs.
- Développer une application mobile.
- Intégrer les alertes par SMS et notifications.
- Utiliser l'intelligence artificielle pour analyser les habitudes.
## 💻 Code source

Le dossier `src/` contient les fichiers nécessaires au fonctionnement et à la simulation du système.

| Fichier | Description |
|---|---|
| `main.py` | Programme principal développé en MicroPython |
| `ssd1306.py` | Bibliothèque de gestion de l'écran OLED |
| `umail.py` | Bibliothèque d'envoi des e-mails |
| `diagram.json` | Configuration du circuit électronique sur Wokwi |

[Consulter le code source](src/)

## 👩‍💻 Réalisation

Projet réalisé par **Ghofrane Ben Salem** et **Molka Hdhili** dans le cadre de la matière MicroPython à la Faculté des Sciences de Sfax (FSS).
