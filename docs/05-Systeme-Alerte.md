
# 05 – Système d'affichage et d'alerte

## 1. Introduction

Le système d'affichage et d'alerte permet de communiquer les informations collectées et de signaler les situations nécessitant une attention particulière.

## 2. Écran OLED

L'écran OLED est utilisé pour afficher les informations du système, notamment :
- Les mesures des capteurs.
- La température et l'humidité.
- L'état général du système.
- Les messages d'alerte.

## 3. Buzzer

Le buzzer constitue un dispositif d'alerte sonore.

Il est commandé par l'ESP32 et permet de signaler une condition d'alerte détectée par le programme.

## 4. Gestion des alertes

Le programme MicroPython assure la vérification des conditions de surveillance.

Lorsqu'une condition d'alerte est détectée :
1. Le système identifie la situation.
2. Un message peut être affiché sur l'écran OLED.
3. Le buzzer est activé selon la logique programmée.

## 5. Conclusion

L'association de l'écran OLED et du buzzer permet de fournir des informations visuelles et sonores à l'utilisateur.
