# question 1

# numTeltest = "514-438-8888"
#
#
# def normaliserTelephone(numTel):
#     newlist = numTel.split("-")
#     newlist.insert(0, "(")
#     newlist.insert(2, ") ")
#     newlist.insert(4, "-")
#     numerofinale = ""
#     for i in newlist:
#         numerofinale += i
#     print(numerofinale)
#
# normaliserTelephone(numTeltest)

# # question 2
#
# liste1 = ["mo", "n", "es", "ja"]
# liste2 = ["n", "om", "t", "son"]
#
#
#
#
# def add_two_lists_same_size(liste1, liste2):
#     addedLists = []
#     if len(liste1) == len(liste2):
#         for i in range(len(liste1)):
#             addedLists.append(liste1[i] + liste2[i])
#
#     return addedLists
#
# print(add_two_lists_same_size(liste1,liste2))


# question 3
#
# matrice = [[10, 20, 30], [40, 50, 60], [70, 80, 90]]
# nbPourDiviser = int(input(f"Entrez un entier pour diviser la matrice suivante {matrice}\n" ))
# matriceResultat = [[None, None, None], [None, None, None], [None, None, None]]
# nbcolonne = int(len(matrice[0]))
#
# for row in range(len(matrice)):
#     for col in range(0, nbcolonne, 1):
#         col: int
#         matriceResultat[row][col] = matrice[row][col] / nbPourDiviser
#
# print(matriceResultat)
#
# #numero 4
# from array import *
#
# liste1 = [0,3,4,5,6,6,6,7,7,8]
# liste2 = [0,1,2,3,4,5]
#
# def trouver_double(liste):
#     finalArray = array('i',[])
#     firstDouble = 0
#     for i in liste :
#         finalArray.append(i)
#     listedoublon = []
#     listesinglet = []
#     for i in finalArray:
#         if i in listesinglet:
#             listedoublon.append(i)
#             firstDouble = listedoublon[0]
#         elif i not in listesinglet:
#             listesinglet.append(i)
#     if len(listedoublon) == 0 :
#         return -1
#     else:
#         return finalArray.count(firstDouble)
#
#
# print(trouver_double(liste1))

# #numero 5
#
# import numpy as np
#
# matrice = [[25,36,81],[9,49,64],[4,16,100]]
# matrice = np.array(matrice)
# matriceresultat = np.sqrt(matrice)
# print(matriceresultat)
# print(f" la matrice a les dimensions {matriceresultat.shape}")