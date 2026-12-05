
# 04 – Intégration des capteurs

## 1. Introduction

Les capteurs constituent une partie essentielle du système IoT. Ils permettent de collecter les informations nécessaires à la surveillance de l'environnement.

## 2. Capteur ultrasonique

Le capteur ultrasonique permet de mesurer la distance entre le capteur et un objet en utilisant des ondes ultrasonores.

Dans ce projet, il contribue à la collecte des informations de distance utilisées par le système.

## 3. Capteur DHT22

Le DHT22 permet de mesurer :
- La température ambiante.
- Le taux d'humidité.

Ces données peuvent être utilisées pour surveiller les conditions environnementales.

## 4. Acquisition des données

Les capteurs sont connectés à la carte ESP32.

Le programme MicroPython assure :
- La lecture des mesures.
- La récupération des données.
- Leur traitement par le programme principal.

## 5. Conclusion

L'intégration des capteurs permet à l'ESP32 de collecter différentes informations et de les exploiter dans le fonctionnement du système de surveillance.
