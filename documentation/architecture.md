# Architecture du système IoT

## Vue globale
```
[Capteur] → [Arduino] → [MQTT] → [ThingSpeak] → [Node-RED]
  HC-SR04    UNO       Paho      Cloud         Dashboard
```

## Flux de données

### 1. Mesure (Capteur → Arduino)
```
HC-SR04 envoie impulsion TRIGGER
├─ Fréquence: 40 kHz
├─ Portée: 2-400 cm
├─ Accuracy: ±3 mm
└─ Arduino reçoit ECHO et calcule distance
```

### 2. Traitement (Arduino)
```
Arduino reçoit distance
├─ Calcule pourcentage
├─ Détermine état (Vert/Orange/Rouge)
├─ Détermine alerte critique
└─ Envoie via MQTT
```

### 3. Communication (MQTT)
```
Arduino → Broker MQTT
├─ Host: mqtt3.thingspeak.com
├─ Port: 1883
├─ Topic: channels/{CHANNEL_ID}/publish
├─ Payload: field1=95&field2=5&field3=0&field4=0
└─ Interval: 16 secondes (rate limit)
```

### 4. Stockage (ThingSpeak Cloud)
```
ThingSpeak reçoit et stocke
├─ Field 1: Distance (cm)
├─ Field 2: Remplissage (%)
├─ Field 3: État (0/1/2)
└─ Field 4: Alerte critique (0/1)
```

### 5. Visualisation (Node-RED Dashboard)
```
Node-RED récupère via API ThingSpeak
├─ Polling toutes les 5 secondes
├─ Affiche gauges et graphiques
├─ Gère les alertes
└─ Calcule statistiques
```

## Interactions

### Entre Arduino et MQTT
```
Arduino
  ↓ (JSON/Texte)
Paho MQTT Client
  ↓ (TCP/IP)
mqtt3.thingspeak.com:1883
  ↓ (MQTT Protocol)
ThingSpeak Broker
```

### Entre ThingSpeak et Node-RED
```
ThingSpeak API
  ↓ (REST HTTP GET)
Node-RED nodes
  ↓ (Process & Transform)
Dashboard widgets
  ↓ (WebSocket)
Navigateur web
```

## Sécurité

### Credentials
- Username/Password → MQTT Authentication
- API Keys → ThingSpeak Access Control

### Chiffrement
- MQTT: Port 1883 (non chiffré, car gratuit)
- Optionnel: Port 8883 (avec SSL/TLS)

### Données sensibles
- JAMAIS en dur dans le code
- Utiliser .env file ou variables d'environnement