from abc import abstractmethod, ABC


class Autobus(ABC):

    def __init__(self, numero_du_bus, capacite_du_bus):
        self.__numero_du_bus = numero_du_bus
        self.__capacite_du_bus = capacite_du_bus

    def get_numero_du_bus(self):
        return self.__numero_du_bus

    def get_capacite_du_bus(self):
        return self.__capacite_du_bus

    numero_du_bus = property(fget=get_numero_du_bus)
    capacite_du_bus = property(fget=get_capacite_du_bus)

    def __str__(self):
        typeAutobus = "Autobus"
        return f"Ce bus est un {typeAutobus} ,\n" \
               f" le numéro est {self.__numero_du_bus} ,\n" \
               f" la capacité est {self.__capacite_du_bus}"

    @abstractmethod
    def tarif_annuel(self, nombre_de_personne):
        pass


class AutobusDeVille(Autobus, ABC):

    def __init__(self, numero_du_bus, ville):
        super().__init__(numero_du_bus, capacite_du_bus=50)
        self.__ville = ville

    def set_ville(self, ville):
        self.__ville = ville

    def get_ville(self):
        return self.__ville

    ville = property(fget=get_ville, fset=set_ville)

    def __str__(self):
        type = "Autobus de Ville"
        numerodubus = self.get_numero_du_bus()
        capacite = self.get_capacite_du_bus()
        return f"Ce bus est un {type} ,\n" \
               f"le numéro est {numerodubus} ,\n" \
               f"la capacité est {capacite}\n" \
               f"la ville est {self.__ville}"

    def tarif_annuel(self, nombre_de_personne):
        if nombre_de_personne <= self.capacite_du_bus and nombre_de_personne > 0:
            tarif_annuel = 12 * 100 * nombre_de_personne
            return tarif_annuel
        else:
            print("capacité erronée")
            return -1


class AutobusScolaire(Autobus, ABC):

    def __init__(self, numero_du_bus, ecole):
        super().__init__(numero_du_bus, capacite_du_bus=40)
        self.__ecole = ecole

    def set_ecole(self, ecole):
        self.__ecole = ecole

    def get_ecole(self):
        return self.__ecole

    ecole = property(fget=get_ecole, fset=set_ecole)

    def __str__(self):
        type = "Autobus Scolaire"
        numerodubus = self.get_numero_du_bus()
        capacite = self.get_capacite_du_bus()
        return f"Ce bus est un {type} ,\n" \
               f"le numéro est {numerodubus} ,\n" \
               f"la capacité est {capacite}\n" \
               f"l'école est {self.__ecole}"

    def tarif_annuel(self, nombre_de_personne):
        if nombre_de_personne <= self.capacite_du_bus and nombre_de_personne > 0:
            tarif_annuel = 1500 * nombre_de_personne
            return tarif_annuel
        else:
            print("capacité erronée")
            return -1


class AutobusVoyageur(Autobus, ABC):

    def __init__(self, numero_du_bus, ville_depart, ville_arrive):
        super().__init__(numero_du_bus, capacite_du_bus=60)
        self.__ville_depart = ville_depart
        self.__ville_arrive = ville_arrive

    def set_ville_depart(self, ville_depart):
        self.__ville_depart = ville_depart

    def get_ville_depart(self):
        return self.__ville_depart

    ville_depart = property(fget=get_ville_depart, fset=set_ville_depart)

    def set_ville_arrive(self, ville_arrive):
        self.__ville_arrive = ville_arrive

    def get_ville_arrive(self):
        return self.__ville_arrive

    ville_arrive = property(fget=get_ville_arrive, fset=set_ville_arrive)

    def __str__(self):
        type = "Autobus Voyageur"
        numerodubus = self.get_numero_du_bus()
        capacite = self.get_capacite_du_bus()
        return f"Ce bus est un {type} ,\n" \
               f"le numéro est {numerodubus} ,\n" \
               f"la capacité est {capacite}\n" \
               f"la ville de depart est {self.__ville_depart}\n" \
               f"la ville d'arrivée est {self.__ville_arrive}\n"

    def tarif_annuel(self, nombre_de_personne):
        if nombre_de_personne <= self.capacite_du_bus and nombre_de_personne > 0:
            tarif_annuel = 20 * 70 * nombre_de_personne
            return tarif_annuel
        else:
            print("capacité erronée")
            return -1


autobusDeVille = AutobusDeVille(1111, "Montreal")
autobusScolaire = AutobusScolaire(2222, "Pierre Laporte")
autobusVoyageur = AutobusVoyageur(3333, "Montreal", "Sherbrooke")

print(autobusDeVille.tarif_annuel(50))
print(autobusScolaire.tarif_annuel(50))
print(autobusVoyageur.tarif_annuel(50))

print(autobusDeVille)
print(autobusScolaire)
print(autobusVoyageur)
