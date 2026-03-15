#🕵 Projet Python : Mastermind Spatial

"""
Contexte
Le système de sécurité d'un coffre-fort de la station a été verrouillé par un code de 4 lettres.
Votre mission est de créer un programme qui permet à un utilisateur de deviner ce code. À
chaque tentative, l'ordinateur donne un indice :
1. Le nombre de lettres Bien placées (bonne lettre, bonne position).
2. Le nombre de lettres Mal placées (bonne lettre, mais mauvaise position).
"""

""" 1. Variables imposées """

"""
Pour faciliter la correction, vous devez utiliser les noms de variables suivants :
● lettres_possibles : La liste ['A', 'B', 'C', 'D'].
● code_secret : La liste de 4 lettres générée par l'ordinateur.
● tentatives : Un entier pour compter les essais.
● gagne : Un booléen initialisé à False.
"""

#lettres_possibles = ['A', 'B', 'C', 'D']
#code_secret = []
#tentatives = 5
#gagne = False

""" 2. Cahier des charges du programme """

"""
🅰 Initialisation
● Importez le module random.
● Générez le code_secret en choisissant 4 lettres au hasard dans lettres_possibles (Indice :
utilisez une boucle ou une liste en compréhension avec random.choice). """

#import random

#code_secret = [random.choice(lettres_possibles) for _ in range(4)]
#print(code_secret)

"""
🅱 La Boucle de jeu
Créez une boucle qui tourne tant que gagne est False. À chaque tour :

1. Saisie et Validation :
○ Demandez une proposition de 4 lettres à l'utilisateur.
○ Convertissez la saisie en majuscules (.upper()).
○ Validation : Si la saisie ne fait pas 4 lettres OU si elle contient des lettres interdites,
affichez une erreur et recommencez le tour (utilisez continue). """


#while not gagne and tentatives > 0:
#    devinerCode = input("Devinez un code de 4 lettres ('A', 'B', 'C', 'D'): ").upper()


"""
2. Analyse du code (La logique) :
○ Créez deux listes vides : reste_code et reste_prop. """

    # reste_code = []
    # reste_prop = []

"""
○ Étape 1 (Bien placés) : Comparez la proposition et le code secret position par
position.
■ Si les lettres sont identiques, comptez un "Bien placé".
■ Sinon, ajoutez la lettre du code dans reste_code et la lettre de l'utilisateur dans
reste_prop. """

#for i in range(4):
#    if devinerCode[i] == code_secret[i]:
#        bien_places += 1
#    else:
#        reste_code.append(code_secret[i])
#        reste_prop.append(devinerCode[i])

#print(f"Bien placés : {bien_places}")


"""
○ Étape 2 (Mal placés) : Parcourez la liste reste_prop.
■ Si une lettre est présente dans reste_code, comptez un "Mal placé" et retirez cette
lettre de reste_code (pour ne pas la compter deux fois !). """

#for lettre in reste_prop:
#    if lettre in reste_code:
#        mal_places += 1
#        reste_code.remove(lettre)

#print(f"Mal placés: {mal_places}")

"""
3. Affichage et Fin :
○ Affichez le résultat sous la forme : Résultat : [Bien placés] [Mal placés].
○ Si l'utilisateur a trouvé les 4 lettres bien placées, passez gagne à True et félicitez-le en
affichant son nombre de tentatives. """



"""
💡 Aide pour la logique des "Mal placés"
Imaginez que le code soit ['A', 'A', 'B', 'C'] et que l'utilisateur propose ['A', 'B', 'B', 'B'].
1. L'ordinateur voit que le premier 'A' est bien placé.
2. Il reste donc ['A', 'B', 'C'] dans le code et ['B', 'B', 'B'] dans la proposition.
3. En comparant les restes, on voit qu'il y a un seul 'B' en commun. Le score sera : 1 Bien
placé, 1 Mal placé. """

"""
🎁 Bonus
● Limite d'essais : Ajoutez une variable max_tentatives = 10. Si l'utilisateur dépasse ce
nombre, il a perdu et le code secret est révélé.
"""


import random

lettres_possibles = ['A', 'B', 'C', 'D']
code_secret = []
tentatives = 5
gagne = False

code_secret = [random.choice(lettres_possibles) for _ in range(4)]
print(code_secret)

while not gagne and tentatives > 0:
    devinerCode = input("Devinez un code de 4 lettres ('A', 'B', 'C', 'D'): ").upper()

    # Vérification : 4 lettres ET toutes dans lettres_possibles
    if len(devinerCode) == 4 and devinerCode.isalpha():
        lettres_valides = all(lettre in lettres_possibles for lettre in devinerCode)
        if lettres_valides:
            # Ici, devinerCode est valide et peut être utilisé
            print("Votre proposition valide :", devinerCode)
        else:
            print("Erreur : une ou plusieurs lettres ne sont pas autorisées.")
            continue
    else:
        print("Erreur : entrez exactement 4 lettres.")
        continue

    reste_code = []
    reste_prop = []
    bien_places = 0
    mal_places = 0

    for i in range(4):
        if devinerCode[i] == code_secret[i]:
            bien_places += 1
        else:
            reste_code.append(code_secret[i])
            reste_prop.append(devinerCode[i])

    print(f"Bien placés : {bien_places}")

    if bien_places == 4:
        gagne = True
        print("Vous avez bien deviné !")
    else:
        # (Ici, la logique pour les "Mal placés")
        for lettre in reste_prop:
            if lettre in reste_code:
                mal_places += 1
                reste_code.remove(lettre)

        print(f"Mal placés: {mal_places}")

        tentatives -= 1
        print(f"Tentatives restantes : {tentatives}")

if not gagne:
    print("Vous avez perdu.")
    print(f"Le code secret était : {''.join(code_secret)}")