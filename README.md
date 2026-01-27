# 🗑️ Système de Gestion Intelligente des Déchets - IoT

> **Projet IoT IDLD** | Surveillance temps réel des poubelles avec alertes intelligentes et optimisation logistique

![Python](https://img.shields.io/badge/Python-3.4+-blue)
![Arduino](https://img.shields.io/badge/Arduino-C++-00979D)
![MQTT](https://img.shields.io/badge/Protocol-MQTT-purple)
![ThingSpeak](https://img.shields.io/badge/Platform-ThingSpeak-orange)
![Node-RED](https://img.shields.io/badge/Dashboard-Node--RED-red)

---

##  Table des matières

- [Description](#description)
- [Objectifs](#objectifs)
- [Architecture](#architecture)
- [Fonctionnalités](#fonctionnalités)
- [Installation](#installation)
- [Structure du projet](#structure-du-projet)
- [Utilisation](#utilisation)
- [Résultats et Impact](#résultats-et-impact)
- [Difficultés et Solutions](#difficultés-et-solutions)
- [Auteur](#auteur)

---

##  Description

Ce projet développe une **solution IoT complète** pour optimiser la gestion des déchets en milieu urbain.

Le système surveille en **temps réel** le niveau de remplissage des poubelles via des **capteurs ultrasoniques** et transmet les données vers **ThingSpeak Cloud** via le protocole **MQTT**.

**Architecture globale :**
```
Capteur HC-SR04 → Microcontrôleur (simulé) → MQTT Broker → ThingSpeak Cloud → Node-RED Dashboard
```

### Fonctionnalités principales :

- **Surveillance temps réel** du niveau de remplissage  
- **Transmission MQTT sécurisée** vers le cloud  
- **Système d'alertes à 3 niveaux** (Vert <50%, Orange 50-80%, Rouge >80%)  
- **Alerte critique** si distance < 10 cm (débordement imminent)  
- **Dashboard professionnel** avec visualisation interactive  
- **Calcul automatique** de l'impact environnemental (CO₂, trajets, économies)

---

##  Objectifs

### Objectif principal :
Réduire les **coûts de collecte** et l'**empreinte carbone** en optimisant les **tournées de ramassage** grâce à des données temps réel.

### Objectifs spécifiques :

| Objectif | Détail | Impact estimé |
|----------|--------|---------------|
| 🚛 **Optimiser la logistique** | Planifier les collectes uniquement quand nécessaire | -65% trajets |
| 🌍 **Réduire l'impact CO₂** | Diminuer les émissions de carburant | -15 tonnes CO₂/an |
| 💰 **Économies financières** | Réduire carburant et usure | -35 000 €/an |
| 🛡️ **Surveillance proactive** | Éviter les débordements | Zéro débordement |
| 📊 **Visualisation temps réel** | Dashboard pour gestionnaires urbains | Décisions optimisées |

**Impact attendu (100 poubelles/an) :** ~15 tonnes CO₂ évitées, ~35 000 € économisés, ~350 trajets évités

---

##  Architecture

### Composants du système :

```
┌─────────────────────────────────────────────────────────────┐
│                     INFRASTRUCTURE IoT                      │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  [Capteur HC-SR04]  ──→  [Arduino/Microcontrôleur]        │
│  (Mesure distance)        (Traitement & calcul)           │
│         ↓                           ↓                       │
│      MQTT Client  ──────────→  MQTT Broker                │
│    (Transmission)         (mqtt3.thingspeak.com)          │
│         ↓                           ↓                       │
│    ThingSpeak Cloud  ←──────  4 Fields de données         │
│    (Stockage & API)                                       │
│         ↓                           ↓                       │
│    [Node-RED Dashboard]  ←──  [HTTP REST API]            │
│    (Visualisation)           (Récupération données)      │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

### Champs de données ThingSpeak :

| Field | Nom | Description | Unité |
|-------|-----|-------------|-------|
| **Field 1** | Distance | Distance capteur → déchets | cm |
| **Field 2** | Remplissage | Pourcentage de remplissage | % |
| **Field 3** | État | Statut (0=Vert, 1=Orange, 2=Rouge) | code |
| **Field 4** | Alerte Critique | Alerte débordement (0=Non, 1=Oui) | flag |

---

##  Fonctionnalités détaillées

### 1 Surveillance en temps réel
- Mesure continue via capteur HC-SR04
- Transmission MQTT toutes les 16 secondes (respect du rate limit ThingSpeak)
- Calcul automatique du pourcentage de remplissage

### 2 Système d'alertes 3 niveaux
```python
Vert   : < 50%  → 🟢 Tout va bien
Orange : 50-80% → 🟠 Bientôt pleine
Rouge  : > 80%  → 🔴 ALERTE - Vider maintenant!
```

### 3 Alerte critique
- Détecte si distance < 10 cm (débordement imminent)
- Envoie un flag sur Field 4 vers ThingSpeak
- Génère une notification d'urgence

### 4 Calcul d'impact environnemental
- **CO₂ économisé** : Basé sur 0.8 kg CO₂/km
- **Trajets évités** : Réduction estimée à 65%
- **Économies** : Calcul du coût carburant (2.5 €/km)
- **Projections annuelles** : Pour 1 poubelle et 100 poubelles

### 5 Dashboard Node-RED professionnel
- Design moderne (GitHub Dark Theme)
- Gauges SVG circulaires animées
- Graphiques temps réel avec Chart.js
- Centre d'alertes avec historique
- Statistiques environnementales
- Système anti-spam pour les alertes

---

##  Installation

### Prérequis

```bash
# Python 3.4+
python --version

# Pip pour les dépendances Python
pip --version

# Node.js et npm (pour Node-RED)
node --version
npm --version
```

### 1. Cloner le projet

```bash
git clone https://github.com/asmarbourbia/Syst-me-de-Gestion-Intelligente-des-D-chet.git
cd Syst-me-de-Gestion-Intelligente-des-D-chet
```

### 2. Installer les dépendances Python

```bash
# Créer un environnement virtuel (recommandé)
python -m venv venv

# Activer l'environnement virtuel
# Sous Windows :
venv\Scripts\activate
# Sous Linux/Mac :
source venv/bin/activate

# Installer les dépendances
pip install -r requirements.txt
```

### 3. Configurer ThingSpeak

1. Créer un compte sur [ThingSpeak.com](https://thingspeak.com)
2. Créer un nouveau **Channel** avec 4 champs
3. Noter le **Channel ID** et les **API Keys**
4. Remplir le fichier `config.py` avec vos clés

### 4. Configurer Node-RED (optionnel)

```bash
# Installer Node-RED
npm install -g node-red

# Démarrer Node-RED
node-red

# Importer le dashboard
# Aller à http://localhost:1880
# Utiliser le fichier flows.json fourni
```

---

## 📂 Structure du projet

```
Système-de-Gestion-Intelligente-des-Déchets/
│
├── 📄 README.md                          # Documentation principale
├── 📄 rapport_projet.pdf                 # Rapport complet (3 pages max)
│
├── 📁 src/                               # Code source
│   ├── simulation_mqtt.py                # Script simulation Python
│   ├ 
│   └── requirements.txt                  # Dépendances Python
│
├── 📁 hardware/                          # Code matériel
│   ├── arduino_code.ino                  # Sketch Arduino/Tinkercad
│   
│
├── 📁 dashboard/                         # Visualisation
│   ├── flows.json                        # Configuration Node-RED
│   ├── dashboard_config.md               # Guide du dashboard
│   └── styles.css                        # Styles personnalisés (si applicable)
│
├── 📁 documentation/                     # Documentation additionnelle
│   ├── architecture.md                   # Détails de l'architecture
│   ├
│   ├── mqtt_protocol.md                  # Explication MQTT
│   └── troubleshooting.md                # Résolution de problèmes
│
└── 📁 images/                            # Images et screenshots
    ├── architecture.png
    ├── dashboard_screenshot.png
    └── dashboard_screenshot.png
```

---

##  Utilisation

### Mode 1 : Simulation Python

```bash
# Activer l'environnement virtuel
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate     # Windows

# Configurer vos clés ThingSpeak dans src/simulation_mqtt.py
# Puis lancer la simulation
python src/simulation_mqtt.py
```

**Résultat :**
- Affichage en console de chaque lecture
- Envoi MQTT vers ThingSpeak
- Calcul automatique de l'impact environnemental
- Graphiques visibles sur ThingSpeak

### Mode 2 : Simulation Arduino (Tinkercad)

1. Ouvrir [Tinkercad.com](https://tinkercad.com)
2. Créer un nouveau projet Arduino
3. Importer le fichier `hardware/arduino_code.ino`
4. Configurer les pins selon le schéma
5. Lancer la simulation

**Résultat :**
- LEDs de couleurs (Vert, Orange, Rouge)
- Affichage sur le moniteur série
- Mesures du capteur HC-SR04

### Mode 3 : Dashboard Node-RED

```bash
# Lancer Node-RED
node-red

# Importer flows.json
# Menu → Import → Select a file → flows.json

# Accéder au dashboard
# http://localhost:1880/ui
```

**Résultat :**
- Dashboard professionnel temps réel
- Graphiques animés
- Centre d'alertes
- Statistiques environnementales

---

##  Résultats et Impact

### Données générées (simulation 1h)

| Métrique | Valeur |
|----------|--------|
| Lectures effectuées | ~180 |
| Durée simulée | ~1 jour |
| Distance moyenne mesurée | 45-95 cm |
| Remplissage min/max | 5% - 95% |

### Impact environnemental (100 poubelles/an)

```
 IMPACT ENVIRONNEMENTAL
├─ CO₂ évité           : 1 500 tonnes/an
├─ Trajets économisés  : ~350 trajets/an
├─ Coûts réduits       : 35 000 €/an
└─ Équivalent          : ~2 500 arbres plantés
```

### Réduction des trajets

```
Sans IoT   : 7 collectes/semaine × 52 semaines = 364 trajets/an
Avec IoT   : 2-3 collectes/semaine × 52 semaines = 130 trajets/an
Réduction  : 234 trajets évités = 65% de réduction 
```

---

##  Difficultés rencontrées et solutions

###  Problème 1 : Rate limit ThingSpeak (429 Error)

**Problème :** Erreur 429 lors de l'envoi trop rapide de messages MQTT

**Cause :** ThingSpeak (gratuit) limite à 1 message toutes les 15 secondes

**Solution :** 
```python
# Ajouter un délai de 16 secondes
time.sleep(16)  # Entre chaque envoi MQTT
```

---

###  Problème 2 : Spam de notifications

**Problème :** Alertes multiples générées pour le même événement

**Cause :** Node-RED générait une alerte à chaque relevé, même sans changement

**Solution :**
```python
# Système anti-spam avec détection de changement d'état
alerte_deja_affichee = False

if alerte_critique == 1:
    if not alerte_deja_affichee:
        # Générer l'alerte
        alerte_deja_affichee = True
```

---

###  Problème 3 : Persistance des données

**Problème :** Anciennes statistiques restaient après relance du programme

**Cause :** Variables globales conservées en mémoire

**Solution :** 
- Bouton de réinitialisation dans Node-RED
- Effacement des données au démarrage
- Sauvegarde dans base de données (optionnel)

---

###  Problème 4 : Graphiques surchargés

**Problème :** Trop de points rendaient les graphiques illisibles

**Cause :** Stockage de tous les relevés historiques

**Solution :**
- Limitation à 20 points avec suppression automatique
- Agrégation des anciennes données
- Zoom/défilement dans Chart.js

---

###  Défi conceptuel : Calcul de l'impact environnemental

**Approche :** Recherche de données réelles sur les émissions

**Formules utilisées :**
```python
CO2_par_km = 0.8  # kg CO2/km (camion collecte)
Cout_par_km = 2.5  # €/km (essence + entretien)
Km_par_trajet = 5  # km moyens par tournée
```

---

### 💡 Défi technique : Synchronisation temps réel

**Solution :** API ThingSpeak avec polling toutes les 5 secondes

**Latence atteinte :** < 10s entre mesure et affichage

---

##  Auteur

**Asmae Bourbia**  
Filière : **IDLD** (Ingénierie de Développement Logiciel et Décisionnel)

 Email : [asmae.bourbia2@gmail.com]  
 GitHub : [https://github.com/asmarbourbia](https://github.com/asmarbourbia)  


---

##  Ressources utilisées

- **ThingSpeak API** : https://thingspeak.com/docs
- **Paho MQTT Python** : https://www.eclipse.org/paho/clients/python/
- **Node-RED** : https://nodered.org/
- **Arduino HC-SR04** : https://www.arduino.cc/
- **Chart.js** : https://www.chartjs.org/

---

##  Licence

Ce projet est fourni à titre éducatif pour le cours IoT IDLD.

---

##  Contributions

Les contributions sont bienvenues ! N'hésitez pas à :
- Signaler des bugs
- Proposer des améliorations
- Ajouter de nouvelles fonctionnalités

