"""
Fait par : Ely Martin (seul)
date-time est là parce que le menu affiche l'heure
sys pour la fonction sys.exit()
"""
import datetime
import sys

# liste d'achat est une variable qui est une liste de liste contenant les produit
# ainsi que la quantité commander, le prix, les taxes et le total.
listedachat = []


def verification_input(message, typedentree):
    """Input Sanitization"""
    answer = None
    # le loop permet de rester là jusqu'à temps que l'utilisateur entre
    # une valeur valide
    while True:
        # le programme essaie de transformer
        # les valeurs en int ou en float apres l'input
        try:
            essai = input(message + "\n")
            if typedentree == "int":
                answer = int(essai)
            elif typedentree == "float":
                answer = float(essai)
            else:
                print("erreur : valeur entree dans la fonction invalide contacter le developeur")
        # si le block précedent retourne l'erreur "ValueError" , au lieu de
        # faire fermer le programme au complet il fait le block suivant
        except ValueError:

            if typedentree == "int":
                print("Mauvais type de valeur veuillez entrer un entier")
            elif typedentree == "float":
                print("Mauvais type de valeur veuillez entrer un entier ou "
                      "un chiffre a virgule")
        else:
            # Donne un message d'erreur personnalisée selon si c'est un int ou un float
            return answer


def calcul_total(quantite, prix):
    """Calcul le total des item non taxable"""
    total = float(quantite * prix)
    return total


def total_avec_taxe(total_sans_taxe):
    """Calcul le total des item taxable"""
    taxe_tps = 1.05
    taxe_tvq = 1.09975
    total = total_sans_taxe * taxe_tps * taxe_tvq
    return total


def message_de_bienvenue():
    """Message de Bienvenue lorsqu'un employee rentre a la caisse , ne se repette pas"""
    # Montre l'heure quand l'employé entre
    nom_employer = input("Bonjour , bienvenue dans votre système de caisse \n"
                         "Veuillez entrez votre nom afin de commencer votre quart")

    print(f"Bonjour {nom_employer} , bon quart de travail :) , n'oubliez pas de boire de l'eau\n")
    return nom_employer


def creation_liste_item_non_taxable(liste):
    """Pour l'ajout d'item non taxable"""
    item = input("Entrez le nom de l'item acheter\n")
    prix = verification_input("Entrez le prix de cet article", "float")
    quantite = verification_input("Entrez la quantité de fois que cet item est acheter", "int")
    total = calcul_total(quantite, prix)
    # création d'un dictionnaire pour contenir les données rentrer dans les fonctions d'entrée
    item = {
        "Nom": item,
        "Quantité": quantite,
        "Prix": prix,
        "Total": total,
    }
    liste.append(item)
    return liste


def creation_liste_item_taxable(liste):
    """Pour l'ajout d'item taxable"""
    item = input("Entrez le nom de l'item acheter\n")
    prix = verification_input("Entrez le prix de cet article", "float")
    quantite = verification_input("Entrez la quantité de fois que cet item est acheter", "int")
    total = calcul_total(quantite, prix)
    totalavectaxe = total_avec_taxe(total)
    item = {
        "Nom": item,
        "Quantité": quantite,
        "Prix": prix,
        "TotalSansTaxe": total,
        "Total": totalavectaxe,
    }
    liste.append(item)
    return liste


def enlever_item_par_nom(liste):
    """Pour enlever un item de la liste de dictionnaire lorsque
     l'utilisateur ecrit sont nom"""
    item_trouver = False
    item_a_enlever = input("Quel item voulez vous retirer\n")
    for dico in liste:
        if dico["Nom"] == item_a_enlever:
            liste.remove(dico)
            item_trouver = True
    if item_trouver:
        print("Item retirer avec succès\n\n")
    else:
        print("l'Item que vous avez tenter d'enlever n'existe pas\n\n")


def print_receipt_exit(liste):
    """Imprime un recu formatter"""
    print("██╗░░░██╗░█████╗░████████╗██████╗░███████╗░░░██████╗░███████╗░█████╗░██╗░░░██╗\n"
          "██║░░░██║██╔══██╗╚══██╔══╝██╔══██╗██╔════╝░░░██╔══██╗██╔════╝██╔══██╗██║░░░██║\n"
          "╚██╗░██╔╝██║░░██║░░░██║░░░██████╔╝█████╗░░░░░██████╔╝█████╗░░██║░░╚═╝██║░░░██║\n"
          "░╚████╔╝░██║░░██║░░░██║░░░██╔══██╗██╔══╝░░░░░██╔══██╗██╔══╝░░██║░░██╗██║░░░██║\n"
          "░░╚██╔╝░░╚█████╔╝░░░██║░░░██║░░██║███████╗░░░██║░░██║███████╗╚█████╔╝╚██████╔╝\n"
          "░░░╚═╝░░░░╚════╝░░░░╚═╝░░░╚═╝░░╚═╝╚══════╝░░░╚═╝░░╚═╝╚══════╝░╚════╝░░╚═════╝░\n")
    # Les < ^ > servent a aligner le texte d'un certain nombre de caractere pour que le recu
    # finale soit beau a regarder
    print(f"{'Article' : <15}{'Quantité' : ^10}{'Prix-Unitaire': ^10}{'Total': ^10}")
    prix_total = 0
    prix_total_formatter = ""
    for i in range(len(liste)):
        # le loop va chercher dans les liste les items
        # des dictionnaires pour les placer un a un dans la facture
        article = liste[i]["Nom"]
        quantite = liste[i]["Quantité"]
        prix_unitaire = f'{liste[i]["Prix"]:.2f}'
        total = float(liste[i]["Total"])
        total_formatter = f'{total:.2f}'
        prix_total += total
        prix_total_formatter = f'{prix_total:.2f}'
        print(f"{article : <15}{quantite : ^10}{prix_unitaire: >10}${total_formatter: >8}$")
    print(f"\nVotre total est de {prix_total_formatter : >25}$")
    sys.exit()


def menu():
    """Fonction principal , elle montre le menu et laisse les utilisateurs choisir entre les
    differente fonction"""
    ison = True

    while ison:
        maintenant = datetime.datetime.now()
        print("Il est présentement", maintenant.strftime("%H:%M:%S"))
        print("-" * 25 + "Menu" + "-" * 30, "\n")
        answer = verification_input("Entrez l'un des quatre code suivant pour faire votre choix:\n\n"
                                    "\t1.Ajouter un article non-taxable\n\t2.Ajouter un article taxable\n"
                                    "\t3.Supprimer un article de la liste d'achat\n\t4.Générer le recu et quitter\n\n",
                                    "int")
        if answer == 1:
            creation_liste_item_non_taxable(listedachat)
        elif answer == 2:
            creation_liste_item_taxable(listedachat)
        elif answer == 3:
            enlever_item_par_nom(listedachat)
        elif answer == 4:
            print_receipt_exit(listedachat)
        else:
            print("Erreur veuillez entrez un chiffre de 1 a 4")


message_de_bienvenue()
menu()
