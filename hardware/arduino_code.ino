// ===================================================
//  POUBELLE INTELLIGENTE - SIMULATION IoT (TINKERCAD)
// ===================================================

// ===== CONFIGURATION DES PINS =====
const int TRIG_PIN = 9;      
const int ECHO_PIN = 10;     

const int LED_VERTE  = 2;    
const int LED_ORANGE = 3;    
const int LED_ROUGE  = 4;    

// ===== PARAMETRES DE LA POUBELLE =====
const float HAUTEUR_POUBELLE = 100.0;  
const int SEUIL_ORANGE = 50;           
const int SEUIL_ROUGE  = 80;           

// ===== VARIABLES =====
float distance_cm = 0;
float remplissage_pct = 0;
int etat = 0;   // 0 = VERT, 1 = ORANGE, 2 = ROUGE

// ===================================================
void setup() {
  Serial.begin(9600);

  pinMode(TRIG_PIN, OUTPUT);
  pinMode(ECHO_PIN, INPUT);

  pinMode(LED_VERTE, OUTPUT);
  pinMode(LED_ORANGE, OUTPUT);
  pinMode(LED_ROUGE, OUTPUT);

  digitalWrite(LED_VERTE, LOW);
  digitalWrite(LED_ORANGE, LOW);
  digitalWrite(LED_ROUGE, LOW);

  Serial.println("=======================================");
  Serial.println(" POUBELLE INTELLIGENTE - SIMULATION IoT ");
  Serial.println("=======================================");
  Serial.println();
  delay(2000);
}

// ===================================================
void loop() {

  distance_cm = mesurer_distance();
  remplissage_pct = calculer_remplissage(distance_cm);
  etat = determiner_etat(remplissage_pct);

  controler_leds(etat);
  afficher_donnees(distance_cm, remplissage_pct, etat);
  simuler_mqtt(remplissage_pct, etat);

  delay(2000);
}

// ===================================================
//  MESURE DE DISTANCE (HC-SR04)
// ===================================================
float mesurer_distance() {

  digitalWrite(TRIG_PIN, LOW);
  delayMicroseconds(2);
  digitalWrite(TRIG_PIN, HIGH);
  delayMicroseconds(10);
  digitalWrite(TRIG_PIN, LOW);

  long duree = pulseIn(ECHO_PIN, HIGH);

  float distance = (duree * 0.034) / 2;

  if (distance < 2) distance = 2;
  if (distance > HAUTEUR_POUBELLE) distance = HAUTEUR_POUBELLE;

  return distance;
}

// ===================================================
//  CALCUL DU POURCENTAGE DE REMPLISSAGE
// ===================================================
float calculer_remplissage(float distance) {

  float niveau = HAUTEUR_POUBELLE - distance;
  float pourcentage = (niveau / HAUTEUR_POUBELLE) * 100.0;

  if (pourcentage < 0) pourcentage = 0;
  if (pourcentage > 100) pourcentage = 100;

  return pourcentage;
}

// ===================================================
//  DETERMINER L'ETAT DE LA POUBELLE
// ===================================================
int determiner_etat(float pct) {

  if (pct < SEUIL_ORANGE) {
    return 0;   // VERT
  } else if (pct < SEUIL_ROUGE) {
    return 1;   // ORANGE
  } else {
    return 2;   // ROUGE
  }
}

// ===================================================
//  CONTROLE DES LEDS
// ===================================================
void controler_leds(int etat_actuel) {

  digitalWrite(LED_VERTE, LOW);
  digitalWrite(LED_ORANGE, LOW);
  digitalWrite(LED_ROUGE, LOW);

  if (etat_actuel == 0) {
    digitalWrite(LED_VERTE, HIGH);
  } 
  else if (etat_actuel == 1) {
    digitalWrite(LED_ORANGE, HIGH);
  } 
  else {
    digitalWrite(LED_ROUGE, HIGH);
  }
}

// ===================================================
//  AFFICHAGE DES DONNEES
// ===================================================
void afficher_donnees(float dist, float pct, int etat_actuel) {

  Serial.println("---------------------------------------");
  Serial.print("Distance mesuree : ");
  Serial.print(dist);
  Serial.println(" cm");

  Serial.print("Remplissage      : ");
  Serial.print(pct);
  Serial.println(" %");

  Serial.print("Etat             : ");

  if (etat_actuel == 0) {
    Serial.println("VERT - OK");
  } 
  else if (etat_actuel == 1) {
    Serial.println("ORANGE - Presque pleine");
  } 
  else {
    Serial.println("ROUGE - ALERTE !");
  }
}

// ===================================================
//  SIMULATION MQTT (COTE ARDUINO)
// ===================================================
void simuler_mqtt(float pct, int etat_actuel) {

  Serial.println();
  Serial.println("Simulation MQTT :");
  Serial.print("  Topic poubelle/remplissage = ");
  Serial.print(pct);
  Serial.println(" %");

  Serial.print("  Topic poubelle/etat = ");
  Serial.println(etat_actuel);
  Serial.println();
}
