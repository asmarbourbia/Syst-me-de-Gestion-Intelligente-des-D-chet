# Hardware - Code Arduino

## Matériel nécessaire
- Arduino UNO (ou compatible)
- Capteur HC-SR04
- 3 LEDs (rouge, orange, vert)
- 3 Résistances 220Ω
- Breadboard + câbles

## Pins utilisés
| Pin | Composant | Direction |
|-----|-----------|-----------|
| 9   | HC-SR04 (TRIGGER) | OUTPUT |
| 10  | HC-SR04 (ECHO) | INPUT |
| 2   | LED Verte | OUTPUT |
| 3   | LED Orange | OUTPUT |
| 4   | LED Rouge | OUTPUT |
| 5V  | Alimentation | +5V |
| GND | Terre | 0V |

## Fonctionnement du capteur HC-SR04
1. Envoyer impulsion TRIGGER (10 µs HIGH)
2. Capteur émet onde sonore
3. Onde rebondit
4. ECHO mesure le temps retour
5. Distance = (temps × vitesse son) / 2

## Moniteur série
Montre:
- Distance en cm
- Pourcentage de remplissage
- État (VERT/ORANGE/ROUGE)