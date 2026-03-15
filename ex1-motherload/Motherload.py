# 🚀 Projet : MotherLoad

"""
Contexte
Vous êtes chargé de développer le noyau du système de gestion de crédits d'une station
spatiale minière nommée MotherLoad. Ce programme doit permettre aux mineurs de gérer
leurs gains, de payer leurs factures et de garder une trace de chaque transaction.
"""
"""
1. Préparation des données (ceci est l’exemple en python)
Tout en haut de votre fichier motherload.py, (ou motherload.js) vous devez déclarer
exactement les variables suivantes :
"""

# ==========================================
# 1. PRÉPARATION DES DONNÉES
# ==========================================

# Données globales du système
mon_compte = {"titulaire": "Mineur-77", "solde": 100.0}  # Dictionaire
historique_operations = []

# Constantes de configuration (utilisées dans les fonctions)
FRAIS_RETRAIT_IMPORTANT = 10.0
SEUIL_FRAIS = 500.0

# puis votre code va contenir les fonctions

"""
2. Développement des fonctions
Vous devez créer 4 fonctions indépendantes pour gérer la logique
"""

# ==========================================
# 2. LES FONCTIONS (Le Moteur)
# ==========================================

"""Affiche le solde actuel avec un formatage propre."""

def afficher_etat():
    solde_actuel = f"TITULAIRE: {mon_compte["titulaire"]} | SOLDE : {mon_compte["solde"]} €"

    print("\nLe solde est:")
    print(solde_actuel)
    return 

afficher_etat()


"""Ajouter une chaîne de caractères à la liste historique_operations."""

def ajouter_historique(message):
	return historique_operations.append(message)

"""
Rôle : Créditer le compte.
● Logique :
○ Si le montant est supérieur à 0 : l'ajouter au solde et enregistrer dans l'historique :
"Dépôt : mon_compte["solde"] += montant"
○ Sinon : afficher un message d'erreur.
"""

def deposer():
    montant = float(input("Entrez le montant pour deposer: "))
    if montant > 0:
        mon_compte["solde"] += montant
        ajouter_historique(f"Dépôt : {mon_compte["solde"]-montant} += {montant} = {mon_compte["solde"]}")
        print(f"Vous avez deposé {montant} euros")
    else:
         print("erreur")
    return montant
      
      
"""
● Rôle : Débiter le compte.
● Logique :
○ Si le montant est supérieur au solde : afficher "Crédits insuffisants !".
○ Si le montant est supérieur à SEUIL_FRAIS (500€) : retirer le montant ET les
FRAIS_RETRAIT_IMPORTANT (10€).
○ En cas de succès : mettre à jour le solde et enregistrer dans l'historique : "Retrait :
-[montant]€"
"""


def retirer():
    montant= float(input("Entrer le montant pour retirer: "))
    if montant > mon_compte["solde"]:
        print("Crédits insuffisants !")
    elif montant > SEUIL_FRAIS:
        montant_augment = montant + FRAIS_RETRAIT_IMPORTANT
        mon_compte["solde"] -= montant_augment
        ajouter_historique(f"Dépôt : {mon_compte["solde"]} -= {montant_augment}")
        print(f"Votre montant à retitiré a augmenté a {FRAIS_RETRAIT_IMPORTANT}")
    else:
        mon_compte["solde"] -= montant
        ajouter_historique(f"Dépôt : {(mon_compte["solde"])+montant} -= {montant} = {mon_compte["solde"]}") 
        print(f"Vous avez retiré montant de: {montant}")
    return montant
        

# puis votre code va contenir le corps du programme

"""
3. Le Menu Interactif (Boucle Principale)
Vous devez créer une boucle while True qui affiche le menu suivant et demande un choix à
l'utilisateur :
1. Voir le solde (Appelle afficher_etat)
2. Effectuer un dépôt (Demande un montant puis appelle deposer)
3. Effectuer un retrait (Demande un montant puis appelle retirer)
4. Voir l'historique (Affiche chaque élément de la liste historique_operations avec une
boucle for)
5. Quitter (Affiche un message d'au revoir et utilise break)
cela peut-être le corps du programme, ou peut-être dans une fonction
"""

# ==========================================
# 4. LA BOUCLE PRINCIPALE (L'Interface)
# ==========================================

while True:
    print("\n========= MENU MOTHERLOAD =========")
    print("1. Voir le solde")
    print("2. Effectuer un dépôt")
    print("3. Effectuer un retrait")
    print("4. Voir l'historique")
    print("5. Quitter")
    user_choix = input("\nEntrez votre choix (1-5):\n")
    

    if user_choix == "1":
         afficher_etat()
    elif user_choix == "2":
         deposer()
    elif user_choix == "3":
         retirer()
    elif user_choix == "4":
         for val in historique_operations:
            print(val)
    elif user_choix == "5":
        print("Vous avez quité\n")
        break