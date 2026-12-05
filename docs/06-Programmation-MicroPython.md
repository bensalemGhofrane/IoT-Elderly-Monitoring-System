
# 06 – Programmation avec MicroPython

## 1. Introduction

Le système est programmé en MicroPython, un langage adapté au développement sur microcontrôleurs.

Le programme est exécuté sur la carte ESP32 et assure la coordination des différents composants.

## 2. Initialisation

Au démarrage, le programme effectue les opérations suivantes :
- Initialisation des broches GPIO.
- Configuration des capteurs.
- Initialisation de l'écran OLED.
- Configuration du buzzer.
- Préparation des variables nécessaires au fonctionnement.

## 3. Acquisition des données

Le programme récupère périodiquement les mesures des capteurs :
- Distance mesurée par le capteur ultrasonique.
- Température mesurée par le DHT22.
- Humidité mesurée par le DHT22.

## 4. Traitement des données

Les données collectées sont traitées par l'ESP32 afin de vérifier les conditions définies dans le programme.

Le résultat du traitement permet de mettre à jour les informations affichées et de gérer les alertes.

## 5. Boucle principale

Le programme exécute une boucle de surveillance qui assure :
1. La lecture des capteurs.
2. Le traitement des mesures.
3. L'actualisation de l'écran OLED.
4. La vérification des conditions d'alerte.
5. Le contrôle du buzzer.

## 6. Conclusion

MicroPython permet de gérer les différents composants et de coordonner les fonctions principales du système IoT.
