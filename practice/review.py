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

        