
# 02 – Architecture du système

## 1. Introduction

L'architecture du système repose sur une carte ESP32 qui assure la collecte des données provenant des différents capteurs, leur traitement et le déclenchement des dispositifs d'alerte.

## 2. Composants matériels

Les principaux composants utilisés sont :

- **ESP32 :** unité centrale de traitement et de contrôle.
- **Capteur ultrasonique :** mesure la distance avec les objets environnants.
- **DHT22 :** mesure la température et l'humidité.
- **Écran OLED :** affiche les informations collectées et l'état du système.
- **Buzzer :** émet un signal sonore lors du déclenchement d'une alerte.

## 3. Architecture fonctionnelle

Le fonctionnement général suit les étapes suivantes :

1. Acquisition des données à partir des capteurs.
2. Transmission des mesures à l'ESP32.
3. Traitement des données avec MicroPython.
4. Vérification des conditions de surveillance.
5. Affichage des informations sur l'écran OLED.
6. Déclenchement d'une alerte sonore si une condition d'alerte est détectée.

## 4. Environnement de développement

Le système est développé en MicroPython et simulé à l'aide de la plateforme Wokwi, qui permet de tester le comportement des composants électroniques sans matériel physique.

## 5. Conclusion

Cette architecture permet de regrouper les fonctions de mesure, de traitement, d'affichage et d'alerte au sein d'un système IoT basé sur ESP32.
