# EXERCICE 1


class Cours:

    def __init__(self, nom, code):
        self._nom = nom
        self._code = code
        self._liste_chapitre = []

    def get_nom(self):
        return self._nom

    def set_nom(self, nom):
        self._nom = nom

    def get_code(self):
        return self._code

    def set_code(self, code):
        self._code = code

    def get_liste_chapitre(self):
        return self._liste_chapitre

    nom = property(fget=get_nom, fset=set_nom)
    code = property(fget=get_code, fset=set_code)
    liste_chapitre = property(fget=get_liste_chapitre)

    def ajouter_chapitre(self, chapitre):
        self._liste_chapitre.append(chapitre)

    def __str__(self):
        string_chapitre = ""
        for i in self._liste_chapitre:
            string_chapitre += "\'" + i + "\',"
        return f'Nom :{self._nom} , Code :{self._code} ,Liste de chapitre : {string_chapitre}'


print("EXERCICE 1\n\n")

coursProgrammation = Cours("Intro a la programmation", "IC3")
coursProgrammation.ajouter_chapitre("Les Listes")
coursProgrammation.ajouter_chapitre("Les Dictionnaires")
print(coursProgrammation)
print(coursProgrammation.nom)
print(coursProgrammation.code)
print(coursProgrammation.liste_chapitre)

# EXERCICE 2

print("EXERCICE 2\n\n")

listeOriginal = [12, 0, None, 23, None, -55, 234, 89, None, 0, 6, -12]

print(listeOriginal)

isNotNone = lambda x: x is not None

newlist = list(filter(isNotNone, listeOriginal))

print(newlist)
