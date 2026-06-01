# Decodelabs IoT Internship — Integrated IoT Monitoring & Automation

Ce dépôt contient l'ensemble de mes travaux réalisés dans le cadre du stage IoT chez **Decodelabs**. J'ai choisi de regrouper et d'intégrer les tâches au sein d'une seule et même architecture logicielle fluide et connectée.

---

## 📋 Structure du Projet

Le projet respecte l'organisation suivante :
* **`task1_iot_intro.md`** : Synthèse écrite couvrant les fondamentaux, l'architecture à 3 couches et les protocoles de communication de l'IoT.
* **`backend/`** :
  * **`sensor_simulation.py`** : Script Python gérant la simulation de données et l'API Flask.
  * **`sensor_log.csv`** : Base de données locale au format CSV mise à jour en continu.
* **`frontend/`** :
  * **`super_dashboard_automation.html`** : Interface utilisateur web temps réel avec Chart.js.

---

## 🛠️ Alignement avec les Objectifs du Stage

Plutôt que de traiter les exercices séparément, cette solution fusionne les livrables demandés :

1. **Task 1 — Introduction to IoT** : Étude théorique de l'architecture et des flux de données.
2. **Task 2 — Sensor Data Simulation** : Génération logicielle de données réalistes (Température, Humidité, Mouvement) et enregistrement automatique dans un fichier CSV.
3. **Task 3 — IoT Data Monitoring Dashboard** : Visualisation graphique dynamique rafraîchie toutes les 2 secondes sans rechargement de page.
4. **Task 4 — IoT Automation Logic** : Évaluation autonome de seuils critiques pour piloter des actionneurs virtuels (Ventilateur, Pompe à eau, Alarme de sécurité).

---

## 🏗️ Architecture Technique & Flux

```text
[ sensor_simulation.py ] ──(Écrit localement)──> [ sensor_log.csv ]
         │
    (API REST JSON)
         ▼
 [ Flask (Port 5000) ] <──(Fetch JavaScript)──> [ super_dashboard_automation.html ]
                                                               │
                                                       (Règles de seuils)
                                                               ▼
                                                  [ Fan / Pump / Security Alarm ]

🚦 Règles d'Automatisation Embarquées (Edge Logic)
Capteur,Condition de Seuil,Actionneur Déclenché,État
Température,> 30°C,Cooling Fan,RUNNING (Refroidissement actif)
Humidité,< 45%,Water Pump,IRRIGATING (Arrosage automatique)
Mouvement,True (Détecté),Buzzer Security Alarm,ALARM TRIGGERED (Alerte intrusion)

