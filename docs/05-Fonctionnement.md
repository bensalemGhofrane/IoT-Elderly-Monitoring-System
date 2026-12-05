
# 05 – Fonctionnement du système

## 1. Introduction

La station de surveillance fonctionne grâce à la collecte et au traitement continu des données provenant des différents capteurs connectés à l'ESP32.

Le programme MicroPython analyse les informations reçues afin de détecter les situations anormales et de déclencher les actions correspondantes.

## 2. Lecture des capteurs

L'ESP32 récupère les données provenant des différents capteurs :

- Concentration de gaz dans l'air.
- Température.
- Humidité.
- Détection de mouvement.

## 3. Traitement des données

Les valeurs reçues sont traitées par le programme MicroPython.

Le système compare les mesures avec des seuils prédéfinis afin d'identifier les éventuelles anomalies.

## 4. Actions du système

Lorsqu'une valeur dépasse le seuil défini, le système déclenche une alerte.

Les actions comprennent :
- L'activation des dispositifs de signalisation.
- L'affichage des informations sur l'écran OLED.
- L'envoi d'une notification par e-mail.

## 5. Communication et suivi

Les données et les alertes sont transmises par e-mail aux proches afin qu'ils puissent consulter l'état de la station et être informés des anomalies détectées.

## 6. Conclusion

Le fonctionnement repose sur quatre étapes principales : lecture des capteurs, traitement des données, déclenchement des alertes et communication avec les proches.
