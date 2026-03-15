# Projet Python : Vending-Bot 3000

""" Contexte
La cafétéria de la station spatiale a besoin d'un nouveau logiciel pour son distributeur
automatique. Contrairement à une banque, le distributeur doit gérer un inventaire (ce qu'il
reste en machine) et un crédit utilisateur.

1. Préparation des données
Déclarez les variables globales suivantes. Notez que l'inventaire est un dictionnaire de
dictionnaires (une structure imbriquée).
# L'inventaire de la machine
# Chaque clé est un produit, la valeur est un dictionnaire {prix, quantite}
stock_machine = {
"Café": {"prix": 1.5, "quantite": 10},
"Soda": {"prix": 2.0, "quantite": 5},
"Barre-Bio": {"prix": 2.5, "quantite": 2},
"Eau": {"prix": 1.0, "quantite": 20}
}
credit_utilisateur = 0.0
historique_achats = []

2. Les Fonctions à construire:

1️⃣afficher_menu()
● Rôle : Afficher la liste des produits, leur prix et leur quantité.
● Spécificité : Si la quantité est de 0, affichez [RUPTURE DE STOCK] à la place du prix.

2️⃣inserer_monnaie(montant)
● Rôle : Ajouter de l'argent au credit_utilisateur.
● Règle : Le distributeur n'accepte que les pièces de 0.5, 1.0 et 2.0. Si l'utilisateur insère autre
chose, afficher un message d'erreur.

3️⃣acheter_produit(nom_produit)
● Rôle : Gérer la transaction.

● Logique de vérification (L'ordre est important !) :
1. Vérifier si le nom_produit existe dans le dictionnaire stock_machine.
2. Vérifier s'il reste de la quantite pour ce produit.
3. Vérifier si le credit_utilisateur est suffisant par rapport au prix.

● Action en cas de succès :
○ Soustraire le prix du crédit.
○ Diminuer la quantité de 1 dans le stock.
○ Ajouter le nom du produit à historique_achats.
○ Afficher "Distributions de [produit]... Merci !"

4️⃣rendre_monnaie()
● Rôle : Remettre le credit_utilisateur à zéro et afficher le montant rendu à l'utilisateur.

3. La Boucle Principale (Interface)
Le programme doit tourner en boucle et proposer :
1. Voir les produits (Appelle afficher_menu)
2. Insérer de la monnaie (Demande le montant et appelle inserer_monnaie)
3. Acheter un produit (Demande le nom et appelle acheter_produit)
4. Récupérer sa monnaie et Quitter (Appelle rendre_monnaie puis break)

Bonus : Le Mode Maintenance
Difficulté : ⭐⭐⭐
Ajoutez une option cachée dans le menu (par exemple le choix "admin") qui demande un mot
de passe. Si le mot de passe est "1234", le programme appelle une fonction remplir_stock() qui
remet toutes les quantités à 10. """

# ==========================================
# 1. PRÉPARATION DES DONNÉES
# ==========================================

stock_machine = {
"Café": {"prix": 1.5, "quantite": 10},
"Soda": {"prix": 2.0, "quantite": 5},
"Barre-Bio": {"prix": 2.5, "quantite": 2},
"Eau": {"prix": 1.0, "quantite": 20}
}
credit_utilisateur = 0.0
historique_achats = []

# ==========================================
# 2. LES FONCTIONS (Le Moteur)
# ==========================================

def afficher_menu():
	print("\n--- DISTRIBUTEUR AUTOMATIQUE ---\n")
	for produit, infos in stock_machine.items():
		if infos["quantite"] > 0:
			print(f"- {produit} : {infos['prix']}€ (Reste : {infos['quantite']})")
		else:
			print(f"- {produit} : [RUPTURE DE STOCK]")
			
def inserer_monnaie(montant):
	global credit_utilisateur
	if montant not in (0.5, 1.0, 2.0):
		print("Erreur! Le distributeur n'accepte que les pièces de 0.5, 1.0 et 2.0")
		return
	
	credit_utilisateur += montant
	print("Votre compte a été rechargé!")
	print(f"Votre solde est: {credit_utilisateur:.2f}")
		
def acheter_produit(nom_produit):
	global credit_utilisateur
	if nom_produit not in stock_machine:
		print("Le produit ne figure pas sur la liste")
		return
	if stock_machine[nom_produit]["quantite"] == 0:
		print("Le produit n'est pas en stock.")
		return
	if credit_utilisateur < stock_machine[nom_produit]["prix"]:
		print("Votre solde n'est pas suffisant!")
		return
	
	credit_utilisateur -= stock_machine[nom_produit]["prix"]
	stock_machine[nom_produit]["quantite"] -=1
	historique_achats.append(nom_produit)
	print(f"Distributions de {nom_produit}... Merci !\n")
	print(historique_achats)

def rendre_monnaie():
    global credit_utilisateur

    print(f"Montant rendu : {credit_utilisateur:.2f}€")
    credit_utilisateur = 0.0

# ==========================================
# 4. LA BOUCLE PRINCIPALE (L'Interface)
# ==========================================
	
while True:
	print("\n--------ACHETEZ DE BOISSON----------\n")
	print("1. Voir les produits")
	print("2. Insérer de la monnaie")
	print("3. Acheter un produit")
	print("4. Récupérer sa monnaie et Quitter")
	choix = input("\nTapez votre choix (1-4): ")
	if choix == "1":
		afficher_menu()
	if choix == "2":
		try:
			montantUser = float(input("Rechargez votre solde: "))
			inserer_monnaie(montantUser)
		except ValueError:
			print("Entrée invalide.")
	if choix == "3":
		afficher_menu()
		boissonUser = input("\nChoisissez un boisson: ").title()
		acheter_produit(boissonUser)
	if choix == "4":
		rendre_monnaie()
		print("\nfin\n")
		break