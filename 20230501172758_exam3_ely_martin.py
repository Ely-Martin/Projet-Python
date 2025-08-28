import csv
import json

"""Question 1 """


def sauvegarder_sans_commentaire(fichiertxt):
    fichier_txt_reader = open(fichiertxt, 'r')
    sans_commentaire = []

    for ligne_fichier_texte in fichier_txt_reader:
        if ligne_fichier_texte[0] != "#":
            sans_commentaire.append(ligne_fichier_texte)

        fichier_txt_reader.close()
        print(sans_commentaire)

        fichier_txt_writer = open('sanscommentaire.txt', 'w')

        for ligne_fichier_texte in sans_commentaire:
            fichier_txt_writer.write(ligne_fichier_texte)

        fichier_txt_writer.close()


"""Question 2"""


def retourner_pays_region_4(fichiercsv):
    fichier_csv_reader = open(fichiercsv, "r")
    csv_reader = csv.reader(fichier_csv_reader, delimiter=";")
    liste_pays_region_4 = []
    next(csv_reader)
    for ligne_csv in csv_reader:
        if ligne_csv[2] == '4':
            liste_pays_region_4.append(ligne_csv[1])

    return liste_pays_region_4


"""Question 3"""


class Ville:

    def __init__(self, nom, province, code_postal, dictionnaire_population):
        self.nom = nom
        self.province = province
        self.code_postal = code_postal
        self.dictionnaire_population = dictionnaire_population

    def __str__(self):
        return f"Nom = {self.nom},Province = {self.province},Code Postal = {self.code_postal},Dictionnaire Population = {self.dictionnaire_population}"


def annees_max(nomville, fichier_json):
    fichier_json_open = open(fichier_json, 'r')
    json_reader = json.load(fichier_json_open)
    ville = Ville
    for dictionnaire in json_reader:
        if dictionnaire['nom'] == nomville:
            ville = ville(dictionnaire['nom'], dictionnaire['province'], dictionnaire['codePostal'],
                          dictionnaire['population'])

    list_years = []
    for i in ville.dictionnaire_population:
        list_years.append(i)

    liste_population = []

    for i in list_years:
        liste_population.append(int(ville.dictionnaire_population[i]))

    max_population = max(liste_population)

    for i in ville.dictionnaire_population:
        if int(ville.dictionnaire_population[i]) == max_population:
            print(i)


annees_max("Los Angeles", "villes.json")
annees_max("New York City", "villes.json ")
