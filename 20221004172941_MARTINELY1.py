"""
Entrez une date en chiffre et obtenir celle-ci reformaté et son lendemain
@auteur Ely Martin
@matricule e1690968
@version 1.1 23-09-2022

"""
jourLu = int(input("Entrez le jour\nExemple:\n   Pour le trentième du mois,"
                   " entrez la valeur \"30\"\nN.B Le programme ne verifie pas la validité de la date: "))
moisLu = int(input("Entrez le mois\nExemple:\n    Pour le mois décembre, "
                   "entrez la valeur \"12\"\nN.B Le programme ne verifie pas la validité de la date: "))
anneeLu = int(input("Entrez l'année:Exemple:\n    Pour l'année courante, "
                    "entrez la valeur \"2022\"\nN.B Le programme ne verifie pas la validité de la date: "))

nomMoisLu = None
jourDemain = None
nomMoisDemain = None
anneeDemain = None

# Le match case / selection parmi verifie le nombre entier représentant le mois donnée et le transforme
# en une chaine de charactères avec le nom du mois.
#
# Ensuite il execute le bloc de code qui est pertinant au mois.
# Note : Le bloc est different pour le mois de FÉVRIER et de DÉCEMBRE


match moisLu:
    case 1:
        nomMoisLu = "Janvier"

        if jourLu == 31:
            jourDemain = 1
            nomMoisDemain = "Février"
            anneeDemain = anneeLu
        else:
            jourDemain = jourLu + 1
            nomMoisDemain = nomMoisLu
            anneeDemain = anneeLu

    case 2:
        nomMoisLu = "Février"
        if anneeLu % 400 == 0 or (anneeLu % 4 == 0 and anneeLu % 100 != 0):
            # execute si l'année est bissextile
            if jourLu == 29:
                # vérifie si on est au dernier jour du mois pour l'année bissextile
                nomMoisDemain = "Mars"
                jourDemain = 1
                anneeDemain = anneeLu
            # si le jour est plus petit que 29 le programme rajoute un jour , ne change pas le mois ou l'année
            elif jourLu < 29:
                jourDemain = jourLu + 1
                nomMoisDemain = nomMoisLu
                anneeDemain = anneeLu
        else:
            # si l'année n'est pas bissextile
            if jourLu == 28:
                # verifie qu'on est pas le dernier jour du mois pour voir si on ajoute un jour
                jourDemain = 1
                nomMoisDemain = "Mars"
                anneeDemain = anneeLu
            else:
                # sinon le code assigne à jourDemain  la valeur de 1
                jourDemain = jourLu + 1
                nomMoisDemain = nomMoisLu
                anneeDemain = anneeLu
    case 3:
        nomMoisLu = "Mars"
        if jourLu == 31:
            jourDemain = 1
            nomMoisDemain = "Avril"
            anneeDemain = anneeLu
        else:
            jourDemain = jourLu + 1
            nomMoisDemain = nomMoisLu
            anneeDemain = anneeLu

    case 4:
        nomMoisLu = "Avril"
        if jourLu == 30:
            jourDemain = 1
            nomMoisDemain = "Mai"
            anneeDemain = anneeLu
        else:
            jourDemain = jourLu + 1
            nomMoisDemain = nomMoisLu
            anneeDemain = anneeLu

    case 5:
        nomMoisLu = "Mai"
        if jourLu == 31:
            jourDemain = 1
            nomMoisDemain = "Juin"
            anneeDemain = anneeLu
        else:
            jourDemain = jourLu + 1
            nomMoisDemain = nomMoisLu
            anneeDemain = anneeLu
    case 6:
        nomMoisLu = "Juin"
        if jourLu == 30:
            jourDemain = 1
            nomMoisDemain = "Juillet"
            anneeDemain = anneeLu
        else:
            jourDemain = jourLu + 1
            nomMoisDemain = nomMoisLu
            anneeDemain = anneeLu
    case 7:
        nomMoisLu = "Juillet"
        if jourLu == 31:
            jourDemain = 1
            nomMoisDemain = "Août"
            anneeDemain = anneeLu
        else:
            jourDemain = jourLu + 1
            nomMoisDemain = nomMoisLu
            anneeDemain = anneeLu
    case 8:
        nomMoisLu = "Août"
        if jourLu == 31:
            jourDemain = 1
            nomMoisDemain = "Septembre"
            anneeDemain = anneeLu
        else:
            jourDemain = jourLu + 1
            nomMoisDemain = nomMoisLu
            anneeDemain = anneeLu
    case 9:
        nomMoisLu = "Septembre"
        if jourLu == 30:
            jourDemain = 1
            nomMoisDemain = "Octobre"
            anneeDemain = anneeLu
        else:
            jourDemain = jourLu + 1
            nomMoisDemain = nomMoisLu
            anneeDemain = anneeLu
    case 10:
        nomMoisLu = "Octobre"
        if jourLu == 31:
            jourDemain = 1
            nomMoisDemain = "Novembre"
            anneeDemain = anneeLu
        else:
            jourDemain = jourLu + 1
            nomMoisDemain = nomMoisLu
            anneeDemain = anneeLu
    case 11:
        nomMoisLu = "Novembre"
        if jourLu == 30:
            jourDemain = 1
            nomMoisDemain = "Décembre"
            anneeDemain = anneeLu
        else:
            jourDemain = jourLu + 1
            nomMoisDemain = nomMoisLu
            anneeDemain = anneeLu
    case 12:
        nomMoisLu = "Décembre"
        if jourLu == 31:
            jourDemain = 1
            nomMoisDemain = "Janvier"
            anneeDemain = anneeLu + 1
        else:
            jourDemain = jourLu + 1
            nomMoisDemain = nomMoisLu
            anneeDemain = anneeLu
#    case other:
# j'utilisais cette case pour les dates invalide.
#       print(f"Date invalide :{jourLu} , {nomMoisLu},{jourDemain} , {nomMoisDemain} , {anneeDemain}")

print("\nLa date que vous avez entrée correspond à :", jourLu, nomMoisLu, anneeLu)
print("\nLa date du lendemain est : ", jourDemain, nomMoisDemain, anneeDemain)
