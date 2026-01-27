# Protocole MQTT - Guide complet

## Qu'est-ce que MQTT?
MQTT = Message Queuing Telemetry Transport
- Protocole léger pour l'IoT
- Basé sur Publish/Subscribe
- Parfait pour les connexions limitées
- Bas débit de données

## Concept Publish/Subscribe
```
Arduino (Publisher)
    │
    ├─ Envoie message
    │  Topic: channels/3220940/publish
    │  Message: field1=95&field2=5
    │
    ↓
MQTT Broker (ThingSpeak)
    │
    ├─ Reçoit message
    │
    ↓
Node-RED (Subscriber)
    │
    └─ Reçoit les données mises à jour
```

## Topics

Un topic est une **adresse** où envoyer les messages.
```
Exemple: channels/3220940/publish

Format: channels/{CHANNEL_ID}/publish
        channels/{CHANNEL_ID}/subscribe
```

## Payloads

Un payload est le **contenu** du message.
```
Format: field1=value&field2=value&field3=value&...

Exemple:
field1=95.5&field2=4.5&field3=0&field4=0

Où:
- field1 = Distance (cm)
- field2 = Remplissage (%)
- field3 = État (0/1/2)
- field4 = Alerte critique (0/1)
```

## QoS (Quality of Service)
```
QoS 0: Au maximum une fois
  - Rapide mais peut perdre le message
  - Utilisé pour: données non critiques

QoS 1: Au moins une fois
  - Plus lent mais garantit la livraison
  - Utilisé pour: données importantes

QoS 2: Exactement une fois
  - Plus lent, garantit unicité
  - Utilisé pour: transactions
```




## Dépannage MQTT

| Erreur | Cause | Solution |
|--------|-------|----------|
| MQTT_ERR_CONN_REFUSED | Broker indisponible | Vérifier connexion internet |
| MQTT_ERR_INVALID_UTF8 | Caractères spéciaux | Utiliser ASCII uniquement |
| MQTT_ERR_PAYLOAD_SIZE | Message trop gros | Réduire le nombre de fields |
| MQTT_ERR_NO_CONN | Pas connecté avant publish | Attendre le callback on_connect |