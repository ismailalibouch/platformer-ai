a={"Ismail":18}
b={"Axel":14}
c={"Mohamed":16}

students=[a,b,c]

def moyenne(L):
    res=0                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    
    for D in L:
        for cle in D:
            res=res+D[cle]
    return res/3

print(moyenne(students))

def somme(L, i):
    if i == len(L):
        return 0
    else:
        return list(L[i].values())[0] + somme(L, i + 1)

print(somme(students, 0) / len(students))


class Cours:
    def __init__(self, titre, etudiants, duree):
        self.titre = titre
        self.duree = duree
        self.__etudiants = etudiants

    @property
    def etudiants(self):
        return self.__etudiants

    @etudiants.setter
    def etudiants(self, valeur):
        if valeur>=0:
            self.__etudiants = valeur
        else:
            return "Erreur : le nombre doit etre positif"

c = Cours(titre = "Anglais", duree = 60, etudiants = 15)

c.etudiants = -1

print(c.etudiants)






class Student:
    def __init__(self, nom, note):
        self.nom = nom
        self.note = note

    def afficher_note(self):
        print(f"{self.nom} a obtenu {self.note}")

eleve_1 = Student("Ismail", 20)
eleve_2 = Student("Mohamed", 18)

eleve_1.afficher_note()
eleve_2.afficher_note()