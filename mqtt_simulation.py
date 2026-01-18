#!/usr/bin/env python3
"""
========================================
SIMULATION MQTT - POUBELLE INTELLIGENTE
========================================
Ce script simule l'envoi de données d'une poubelle intelligente
vers ThingSpeak via MQTT
"""

import time
import random
import paho.mqtt.client as mqtt

# ===== CONFIGURATION THINGSPEAK =====
# ⚠️ REMPLACE CES VALEURS PAR TES PROPRES CLÉS !
CHANNEL_ID = "3220940"
WRITE_API_KEY = "CHRJQDWRLVTVGODG"
CLIENT_ID = "NBUbLC0zNDYZKhsfFx0NBgY"
USERNAME = "NBUbLC0zNDYZKhsfFx0NBgY"
PASSWORD = "sVvuU2Yka0m5XtowZD6oUt4z"

# Configuration du broker MQTT
MQTT_HOST = "mqtt3.thingspeak.com"
MQTT_PORT = 1883
TOPIC = f"channels/{CHANNEL_ID}/publish"

# ===== PARAMÈTRES DE LA POUBELLE =====
HAUTEUR_POUBELLE = 100  # cm
SEUIL_ORANGE = 50       # %
SEUIL_ROUGE = 80        # %
SEUIL_CRITIQUE_CM = 10  # cm - ALERTE si moins de 10 cm de vide ⚠️

# ===== CALLBACKS MQTT =====
def on_connect(client, userdata, flags, rc):
    """Appelé quand on se connecte au broker"""
    if rc == 0:
        print("✅ Connecté au broker MQTT ThingSpeak!")
        print(f"📡 Topic: {TOPIC}")
        print("-" * 50)
    else:
        print(f"❌ Échec de connexion. Code: {rc}")

def on_publish(client, userdata, mid):
    """Appelé quand un message est publié"""
    print("📤 Message envoyé avec succès!")

def on_disconnect(client, userdata, rc):
    """Appelé lors de la déconnexion"""
    if rc != 0:
        print("⚠️ Déconnexion inattendue!")

# ===== FONCTIONS DE CALCUL =====
def calculer_pourcentage(distance):
    """Calcule le pourcentage de remplissage"""
    niveau_dechets = HAUTEUR_POUBELLE - distance
    pourcentage = (niveau_dechets / HAUTEUR_POUBELLE) * 100
    
    # Limiter entre 0 et 100
    if pourcentage < 0:
        pourcentage = 0
    if pourcentage > 100:
        pourcentage = 100
    
    return round(pourcentage, 2)

def determiner_etat(pourcentage):
    """Détermine l'état de la poubelle"""
    if pourcentage < SEUIL_ORANGE:
        return 0, "🟢 VERT", "Tout va bien"
    elif pourcentage < SEUIL_ROUGE:
        return 1, "🟠 ORANGE", "Bientôt pleine"
    else:
        return 2, "🔴 ROUGE", "ALERTE - Vider maintenant!"

def verifier_alerte_critique(distance):
    """
    ⚠️ NOUVELLE FONCTION - Conforme au PDF (Section 9.5.3 Point 3)
    Vérifie si niveau critique : moins de 10 cm de vide
    
    Returns:
        1 si ALERTE CRITIQUE (distance < 10 cm)
        0 sinon
    """
    if distance < SEUIL_CRITIQUE_CM:
        return 1  # ALERTE CRITIQUE !
    return 0      # Pas d'alerte

def afficher_impact_environnemental(nb_lectures):
    """
    ⚠️ NOUVELLE FONCTION - Calcul impact environnemental (PDF Objectif)
    Affiche les économies réalisées grâce au système IoT
    """
    print("\n" + "="*60)
    print("🌍 SUIVI ENVIRONNEMENTAL - IMPACT DU SYSTÈME IoT")
    print("="*60)
    
    # Hypothèses
    collectes_sans_iot = 7  # Par semaine (tous les jours)
    jours_simules = nb_lectures / 3  # 3 lectures par jour
    semaines = jours_simules / 7
    
    # Avec IoT : collecte seulement si rouge (>80%)
    # Estimation : 2-3 collectes par semaine au lieu de 7
    collectes_avec_iot = semaines * 2.5
    collectes_evitees = (semaines * collectes_sans_iot) - collectes_avec_iot
    
    # Calculs environnementaux
    km_par_trajet = 5  # km
    co2_par_km = 0.8   # kg CO2 par km
    cout_par_km = 2.5  # euros par km
    
    km_economises = collectes_evitees * km_par_trajet
    co2_economise = km_economises * co2_par_km
    cout_economise = km_economises * cout_par_km
    reduction_pct = (collectes_evitees / (semaines * collectes_sans_iot)) * 100
    
    print(f"\n📊 PÉRIODE ANALYSÉE")
    print(f"   Lectures effectuées  : {nb_lectures}")
    print(f"   Durée simulée        : {jours_simules:.1f} jours ({semaines:.1f} semaines)")
    
    print(f"\n🚛 OPTIMISATION DES COLLECTES")
    print(f"   Sans IoT             : {semaines * collectes_sans_iot:.0f} collectes")
    print(f"   Avec IoT             : {collectes_avec_iot:.0f} collectes")
    print(f"   Trajets évités       : {collectes_evitees:.0f} trajets")
    print(f"   Réduction            : {reduction_pct:.0f}%")
    
    print(f"\n💰 ÉCONOMIES RÉALISÉES")
    print(f"   Kilomètres           : {km_economises:.0f} km")
    print(f"   Coût carburant       : {cout_economise:.0f} €")
    
    print(f"\n🌱 IMPACT ENVIRONNEMENTAL")
    print(f"   CO2 évité            : {co2_economise:.1f} kg")
    print(f"   Équivalent           : {co2_economise/20:.1f} arbres plantés")
    print(f"   Voiture évitée       : {co2_economise/0.12:.0f} km")
    
    print(f"\n📈 PROJECTION ANNUELLE (pour 1 poubelle)")
    facteur_annuel = 365 / jours_simules if jours_simules > 0 else 52
    print(f"   CO2 évité/an         : {co2_economise * facteur_annuel:.0f} kg")
    print(f"   Coût économisé/an    : {cout_economise * facteur_annuel:.0f} €")
    
    print(f"\n💡 Pour 100 poubelles en ville :")
    print(f"   CO2 évité/an         : {(co2_economise * facteur_annuel * 100)/1000:.1f} tonnes")
    print(f"   Économies/an         : {(cout_economise * facteur_annuel * 100):.0f} €")
    
    print("\n" + "="*60 + "\n")

# ===== SIMULATION =====
def simuler_remplissage():
    """Simule le remplissage progressif d'une poubelle"""
    print("\n" + "="*50)
    print("🗑️  SIMULATION POUBELLE INTELLIGENTE IoT")
    print("="*50)
    print("\n⏳ Configuration du client MQTT...")
    
    # Créer le client MQTT
    client = mqtt.Client(client_id=CLIENT_ID)
    client.username_pw_set(USERNAME, PASSWORD)
    
    # Configurer les callbacks
    client.on_connect = on_connect
    client.on_publish = on_publish
    client.on_disconnect = on_disconnect
    
    # Se connecter au broker
    try:
        client.connect(MQTT_HOST, MQTT_PORT, 60)
        client.loop_start()
        time.sleep(2)  # Attendre la connexion
    except Exception as e:
        print(f"❌ Erreur de connexion: {e}")
        return
    
    print("\n🚀 Début de la simulation...\n")
    
    # Simuler le remplissage progressif
    distance = 95  # Commencer avec poubelle presque vide
    
    try:
        iteration = 1
        alerte_deja_affichee = False  # Pour éviter spam d'alertes
        
        while distance > 5:  # Jusqu'à ce que la poubelle soit presque pleine
            # Calculer les métriques
            pourcentage = calculer_pourcentage(distance)
            etat_num, etat_emoji, etat_texte = determiner_etat(pourcentage)
            
            # ⚠️ NOUVEAU - Vérifier alerte critique (PDF Section 9.5.3 Point 3)
            alerte_critique = verifier_alerte_critique(distance)
            
            # Afficher les données
            print(f"📊 Lecture #{iteration}")
            print(f"   Distance        : {distance:.1f} cm")
            print(f"   Remplissage     : {pourcentage:.1f} %")
            print(f"   État            : {etat_emoji} {etat_texte}")
            
            # ⚠️ Afficher alerte critique si détectée
            if alerte_critique == 1:
                if not alerte_deja_affichee:
                    print("\n" + "🚨"*25)
                    print("⚠️  ALERTE CRITIQUE - Moins de 10 cm de vide ! ⚠️")
                    print("   Section 9.5.3 Point 3 : Alerte générée et envoyée au cloud")
                    print("🚨"*25 + "\n")
                    alerte_deja_affichee = True
                print(f"   🚨 CRITIQUE      : Distance {distance:.1f} cm < 10 cm")
            
            # Préparer le payload pour ThingSpeak
            # ⚠️ MODIFIÉ - Ajout de field4 pour l'alerte critique
            # field1 = Distance (cm)
            # field2 = Pourcentage (%)
            # field3 = État (0=vert, 1=orange, 2=rouge)
            # field4 = Alerte critique (0=non, 1=oui) ⚠️ NOUVEAU
            payload = f"field1={distance}&field2={pourcentage}&field3={etat_num}&field4={alerte_critique}"
            
            # Publier via MQTT
            result = client.publish(TOPIC, payload)
            
            if result.rc == mqtt.MQTT_ERR_SUCCESS:
                print(f"   ✅ Données envoyées à ThingSpeak")
            else:
                print(f"   ❌ Erreur d'envoi: {result.rc}")
            
            print("-" * 50)
            
            # Simuler l'ajout de déchets (distance diminue)
            distance -= random.uniform(3, 8)  # Diminution aléatoire
            
            iteration += 1
            
            # ThingSpeak gratuit limite à 1 message toutes les 15 secondes
            time.sleep(16)
    
    except KeyboardInterrupt:
        print("\n\n⏸️  Simulation interrompue par l'utilisateur")
    
    finally:
        print("\n🛑 Arrêt de la simulation...")
        client.loop_stop()
        client.disconnect()
        print("✅ Déconnecté proprement\n")
        
        # ⚠️ NOUVEAU - Calcul impact environnemental (PDF Objectif 4)
        afficher_impact_environnemental(iteration - 1)

# ===== FONCTION PRINCIPALE =====
def main():
    """Point d'entrée du programme"""
    print("\n" + "="*50)
    print("  SYSTÈME DE GESTION INTELLIGENTE DES DÉCHETS")
    print("  Simulation MQTT vers ThingSpeak")
    print("  Conforme PDF Section 9.5")
    print("="*50)
    
    print("\n📋 Fonctionnalités implémentées :")
    print("   ✅ Surveillance temps réel")
    print("   ✅ Transmission MQTT")
    print("   ✅ Alertes intelligentes (3 niveaux)")
    print("   ✅ Alerte critique si distance < 10 cm")
    print("   ✅ Visualisation ThingSpeak")
    
    print("\n⚠️  IMPORTANT :")
    print("   Dans ThingSpeak, assure-toi d'avoir 4 champs :")
    print("   - Field 1 : Distance (cm)")
    print("   - Field 2 : Remplissage (%)")
    print("   - Field 3 : État (0/1/2)")
    print("   - Field 4 : Alerte Critique (0/1) ⚠️")
    
    # Vérifier que les clés ont été configurées
    if "XXXX" in CHANNEL_ID or "XXXX" in WRITE_API_KEY:
        print("\n⚠️  ATTENTION!")
        print("Tu dois d'abord remplacer les valeurs de configuration")
        print("dans le code avec tes propres clés ThingSpeak!\n")
        print("Lignes à modifier:")
        print("  - CHANNEL_ID")
        print("  - WRITE_API_KEY")
        print("  - CLIENT_ID")
        print("  - USERNAME")
        print("  - PASSWORD\n")
        return
    
    # Lancer la simulation
    simuler_remplissage()
    
    print("✅ Programme terminé!")
    print("\n💡 Conseil: Va voir ton canal ThingSpeak pour")
    print("   visualiser les graphiques en temps réel!")
    print("   Graphique Field 4 montrera les alertes critiques! 🚨\n")

if __name__ == "__main__":
    main()