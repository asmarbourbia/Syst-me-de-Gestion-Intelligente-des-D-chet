# Configuration ThingSpeak - Guide complet

## 1. Créer un compte
1. Aller à https://thingspeak.com
2. Cliquer Sign Up
3. Remplir le formulaire
4. Confirmer l'email

## 2. Créer un Channel

### Accéder à la création
1. Connecté à ThingSpeak
2. Cliquer sur Channels → MyChannels
3. New Channel

### Configurer le Channel
```
Name: Poubelle Intelligente
Description: Système IoT de gestion des déchets

Field 1: Distance (cm)
Field 2: Remplissage (%)
Field 3: État (0=Vert, 1=Orange, 2=Rouge)
Field 4: Alerte Critique (0=Non, 1=Oui)

Metadata: Poubelle #1 - Zone Nord
```

## 3. Obtenir les clés API

### Write API Key
1. Channel → API Keys
2. Copier le "Write API Key" (32 caractères)
3. Utiliser dans config.py: WRITE_API_KEY = "..."

### Read API Key
1. Même page, copier "Read API Key"
2. Optionnel, seulement si tu lis les données

### MQTT Credentials
1. Channel → Connected Devices
2. Copier Client ID, Username, Password
3. Utiliser dans config.py: CLIENT_ID, USERNAME, PASSWORD

## 4. Configurer les graphiques

### Field 1: Distance
1. Aller à Chart → Edit Channel
2. Field 1 Chart Type: Line Chart
3. Min: 0, Max: 100
4. Axis Label: Distance (cm)
5. Save

### Field 2: Remplissage
1. Field 2 Chart Type: Line Chart
2. Min: 0, Max: 100
3. Axis Label: Remplissage (%)
4. Ajouter des alertes si > 80%

### Field 4: Alerte Critique
1. Field 4 Chart Type: Bar Chart
2. Min: 0, Max: 1
3. Axis Label: Alerte Critique

