
# 03 – Matériel utilisé

## 1. Introduction

La réalisation de la station de surveillance repose sur une carte ESP32 et plusieurs composants électroniques permettant de collecter des données, de surveiller l'environnement et de signaler les situations anormales.

## 2. Carte ESP32

L'ESP32 constitue l'unité centrale du système. Elle assure la communication avec les capteurs, le traitement des données et le contrôle des dispositifs de sortie.

## 3. Capteurs

### 3.1 Capteur DHT22

Le DHT22 permet de mesurer :
- La température ambiante.
- Le taux d'humidité.

### 3.2 Capteur de gaz

Le capteur de gaz permet de surveiller la concentration de gaz dans l'air afin de détecter un éventuel niveau anormal.

### 3.3 Capteur PIR

Le capteur PIR permet de détecter les mouvements. Ses informations sont utilisées pour surveiller l'activité et identifier les périodes d'absence prolongée de mouvement.

## 4. Dispositifs de sortie

### 4.1 Écran OLED

Il permet d'afficher les informations et les mesures collectées par le système.

### 4.2 LED

Elle assure une signalisation visuelle lors du fonctionnement du système et des alertes.

### 4.3 Buzzer

Il permet de produire un signal sonore lorsqu'une situation nécessitant une alerte est détectée.

## 5. Conclusion

L'association de ces composants permet à l'ESP32 de collecter les données environnementales, de surveiller les mouvements et de signaler les anomalies détectées.
