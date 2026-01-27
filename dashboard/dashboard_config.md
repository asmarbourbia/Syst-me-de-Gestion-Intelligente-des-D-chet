# Dashboard Node-RED - Guide complet

## Accès
http://localhost:1880/ui

## Widgets principaux

### 1. Gauges (Cadrans circulaires)
- Distance (cm): 0-100 cm
  - Vert: > 10 cm (ok)
  - Rouge: < 10 cm (alerte)
  
- Remplissage (%): 0-100%
  - Vert: < 50%
  - Orange: 50-80%
  - Rouge: > 80%

- État: Texte avec emoji
  - 🟢 VERT
  - 🟠 ORANGE
  - 🔴 ROUGE

### 2. Graphiques temps réel (Chart.js)
- Max 20 points affichés
- Mise à jour toutes les secondes
- Scroll horizontal si plus de 20 points

### 3. Centre d'alertes
- Affiche l'historique des alertes
- Filtrer par type
- Supprimer historique

### 4. Statistiques
- Nombre de lectures
- Distance min/max/moyenne
- Remplissage min/max/moyenne

### 5. Impact environnemental
- CO2 évité (kg)
- Trajets économisés
- Coûts réalisés
- Projection annuelle

## Personnalisation

### Changer les couleurs
1. Menu Edit → Cliquer sur le gauge
2. Appearance → Changer la couleur
3. Deploy

### Changer les seuils
1. Modifier dans Node-RED
2. Redéployer

### Ajouter un nouveau widget
1. Menu Add → Dashboard
2. Choisir le type (Gauge, Chart, Text, etc.)
3. Configurer
4. Deploy

## Troubleshooting

### Le dashboard ne se met pas à jour
→ F5 pour recharger
→ Vérifier que la simulation est lancée
→ Vérifier la connexion MQTT

### Les données semblent figées
→ Vérifier que simulation_mqtt.py est en cours d'exécution
→ Attendre 16 secondes (rate limit ThingSpeak)

### Les graphiques sont vides
→ Attendre 1-2 minutes (temps de remplissage)
→ Vérifier que ThingSpeak reçoit les données