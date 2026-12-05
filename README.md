
# Système IoT intelligent de détection et de prévention des chutes

## Présentation du projet

Ce projet consiste à concevoir un système intelligent basé sur l'Internet des objets (IoT), destiné à contribuer à la surveillance et à la prévention des situations de chute chez les personnes âgées.

La solution repose sur une carte ESP32 programmée en MicroPython, associée à différents capteurs et dispositifs d'affichage et d'alerte.

## Objectifs

- Collecter des données à partir de différents capteurs.
- Surveiller certaines conditions environnementales.
- Traiter les données avec une carte ESP32.
- Afficher les informations sur un écran OLED.
- Signaler les situations nécessitant une attention particulière à l'aide d'un buzzer.
- Simuler le fonctionnement du système avec Wokwi.

## Technologies et composants

- ESP32
- MicroPython
- Wokwi
- Capteur ultrasonique
- DHT22
- Écran OLED
- Buzzer

## Architecture du système

Le système repose sur une architecture centralisée autour de l'ESP32.

Les capteurs transmettent leurs mesures à la carte, qui assure le traitement des données, l'affichage des informations et la gestion des alertes.

## Structure du dépôt

```text
IoT-Fall-Detection-System/
│
├── docs/
│   ├── 01-Introduction.md
│   ├── 02-Architecture-Systeme.md
│   ├── 03-Configuration-ESP32.md
│   ├── 04-Integration-Capteurs.md
│   ├── 05-Systeme-Alerte.md
│   ├── 06-Programmation-MicroPython.md
│   ├── 07-Tests-et-Simulation.md
│   └── 08-Conclusion-et-Perspectives.md
│
└── README.md
```

## Documentation

1. [Introduction](docs/01-Introduction.md)
2. [Architecture du système](docs/02-Architecture-Systeme.md)
3. [Configuration de l'ESP32](docs/03-Configuration-ESP32.md)
4. [Intégration des capteurs](docs/04-Integration-Capteurs.md)
5. [Système d'affichage et d'alerte](docs/05-Systeme-Alerte.md)
6. [Programmation MicroPython](docs/06-Programmation-MicroPython.md)
7. [Tests et simulation](docs/07-Tests-et-Simulation.md)
8. [Conclusion et perspectives](docs/08-Conclusion-et-Perspectives.md)

## Environnement de simulation

Le projet utilise Wokwi pour la conception et la simulation du circuit électronique et le test du programme MicroPython.

## Compétences développées

- Systèmes embarqués et IoT.
- Programmation MicroPython.
- Intégration de capteurs.
- Acquisition et traitement des données.
- Gestion des alertes.
- Simulation électronique avec Wokwi.

## Contexte académique

Projet académique réalisé dans le cadre du parcours universitaire en informatique et systèmes intelligents.
