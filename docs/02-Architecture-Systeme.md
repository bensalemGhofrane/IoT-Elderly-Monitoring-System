
# 02 – Architecture du système

## 1. Introduction

L'architecture de la station de surveillance repose sur une carte ESP32 qui assure la collecte, le traitement et la transmission des données provenant des différents capteurs.

Le système intègre également des dispositifs d'affichage et d'alerte permettant de signaler les situations anormales.

## 2. Architecture matérielle

Le système est composé de plusieurs éléments :

- **ESP32 :** unité centrale qui contrôle les différents composants.
- **DHT22 :** mesure la température et l'humidité.
- **Capteur de gaz :** surveille la concentration de gaz dans l'air.
- **Capteur PIR :** détecte les mouvements.
- **Écran OLED :** affiche les informations collectées.
- **LED :** assure une signalisation visuelle.
- **Buzzer :** permet de signaler une situation d'alerte.

## 3. Architecture fonctionnelle

Le fonctionnement général du système est organisé en quatre étapes :

### 3.1 Acquisition des données

Les capteurs transmettent leurs mesures à l'ESP32 :
- Température et humidité.
- Niveau de gaz.
- Présence ou absence de mouvement.

### 3.2 Traitement des données

L'ESP32 exécute le programme MicroPython afin de traiter les valeurs reçues et de les comparer aux seuils prédéfinis.

### 3.3 Déclenchement des alertes

Lorsqu'une anomalie est détectée, le système peut :
- Activer la LED.
- Activer le buzzer.
- Envoyer un e-mail d'alerte aux proches.

### 3.4 Communication et suivi

La connexion Wi-Fi permet à l'ESP32 de transmettre les notifications par e-mail et de communiquer les informations relatives à l'état du système.

## 4. Architecture globale

Le fonctionnement peut être résumé comme suit :

```text
       CAPTEURS
          |
          v
   ESP32 + MicroPython
          |
          v
   Traitement des données
          |
          v
   Vérification des seuils
          |
     +----+----+
     |         |
     v         v
  Affichage   Alertes
  OLED        LED / Buzzer
                |
                v
          Wi-Fi / Email
                |
                v
          Proches
```

## 5. Conclusion

Cette architecture permet de centraliser la collecte et le traitement des données au niveau de l'ESP32, tout en assurant la signalisation locale et l'envoi des alertes à distance.
