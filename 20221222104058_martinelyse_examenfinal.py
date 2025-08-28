"""EXERCICE 1"""


def supprimer_occurence(ma_liste, element):
    """la fonction repond a la question 1 et 2"""
    nb_occurence = ma_liste.count(element)
    for index in range(0, nb_occurence):
        ma_liste.remove(element)
    return nb_occurence, ma_liste


def est_ce_dans_la_liste_ajout_avant_dernier(liste):
    """La fonction repond a 3. a)"""
    entree = input("Entrez un language de programmation pour savoir si il est dans la liste")
    if entree in liste:
        print("Le language est dans la liste")
    else:
        longueurliste = len(liste)
        dernierlanguage = liste[longueurliste - 1]
        liste.pop(longueurliste - 1)
        liste.append(entree)
        liste.append(dernierlanguage)
        print(f"Je n'ai pas trouver se language dans la liste\n{liste}")


def est_ce_dans_la_liste_ajout_debut(liste):
    """La fonction repond a 3. B)"""
    entree = input("Entrez un language de programmation pour savoir si il est dans la liste")
    if entree in liste:
        print("Le language est dans la liste")
    else:
        listeoriginal = liste
        nouvelleliste = [entree, ]
        nouvelleliste.extend(listeoriginal)
        liste = nouvelleliste
        print(f"Je n'ai pas truver se language dans la liste\n{liste}")


programmation = ["Java", "C#", "Python", "C++", "Python", "J2EE", "Python", "Python"]

"""Execution pour 1. 1) et 2) """
nboccurance, listesanspython = supprimer_occurence(programmation, "Python")

print("Le language python apparait", nboccurance, "fois")
print("La nouvelle liste est,", listesanspython)

"""Execution pour 1. 3)  a) et b)"""
print("Ajout a l'avant derniere position")
est_ce_dans_la_liste_ajout_avant_dernier(programmation)
print("Ajout au debut de la liste")
est_ce_dans_la_liste_ajout_debut(programmation)

"""EXERCICE 2"""

liste_initial = ["Cours", ["TECH-30705", "Systeme d'information de gestion", "45"],
                 ["TECH-10700", "Outils de productivite", "60"],
                 ["TECH-30710", "Analyse et conception des solutions TI", "90"]]


# a
def new_list_without_first(liste):
    new_list = liste
    new_list.pop(0)
    return new_list


liste2 = new_list_without_first(liste_initial)
print("a", liste2)

# b
longueurListe2 = len(liste2)
longeursousliste = len(liste2[0])
for i in range(len(liste2)):
    for j in range(longeursousliste):
        if liste2[i][j].isnumeric():
            liste2[i][j] = int(liste2[i][j])

print("B", liste2)

# C

liste2[0].reverse()
print("C", liste2[0])
liste2[0].reverse()

# D

courspython = ["IFT-1016", "Programation python", 75]
liste2.insert(0, courspython)
print("D", liste2)

# E

coursWebDesign = ["IFT-1016", "Web Design", 45]

# methode 1

liste2.append(coursWebDesign)
print("E) methode 1. ", liste2)
# methode 2

# liste2 = liste2 + [coursWebDesign, ]
# print("E) methode 2. ", liste2)

# F

longueurListe2 = len(liste2)
longeursousliste = len(liste2[0])

for i in range(len(liste2)):
    if liste2[i][2] < 70:
        print("F)", liste2[i][1])

# g

# A

liste2[4][1] = "Technologie de web design "
print("G a)", liste2)

# B
longueurListe2 = len(liste2)
longeursousliste = len(liste2[0])

for i in range(len(liste2)):
    if liste2[i][1] == "IFT-1005":
        liste2[i][2] = "Technologie de web design"
print("G b)", liste2)
