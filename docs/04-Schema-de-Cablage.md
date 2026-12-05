
# 04 – Schéma de câblage

## 1. Introduction

Le schéma de câblage présente les connexions entre la carte ESP32 et les différents composants électroniques utilisés dans la station de surveillance.

Il permet de visualiser l'organisation matérielle du système et les liaisons entre les composants.

## 2. Connexion des composants

Les composants intégrés au montage sont :

- Carte ESP32.
- Capteur DHT22.
- Capteur de gaz.
- Capteur de mouvement PIR.
- Écran OLED.
- LED.
- Buzzer.

Chaque composant est relié à la carte ESP32 à travers les connexions nécessaires à son fonctionnement.

## 3. Organisation du câblage

Le câblage est organisé autour de l'ESP32 :

- Les capteurs sont connectés aux broches d'entrée de la carte.
- L'écran OLED communique avec l'ESP32 via une interface I2C.
- La LED et le buzzer sont commandés par les sorties de la carte.
- L'ESP32 assure la coordination de l'ensemble des composants.

## 4. Schéma de câblage

Le schéma présenté dans le projet illustre les connexions entre l'ESP32, les capteurs et les dispositifs de sortie.

Une capture du montage sera ajoutée dans le dossier `images/` afin de faciliter la compréhension de l'architecture matérielle.

## 5. Conclusion

Le câblage permet d'assurer la communication entre l'ESP32 et les différents composants nécessaires à la surveillance de l'environnement et à la gestion des alertes.
