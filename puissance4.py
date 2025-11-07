from copy import deepcopy
from random import choice

def creer_grille(l: int, c: int, elt: str):
    """cree une grille de l lignes et c colonnes avec elt dans chaque case

    Précondition : l >= 0 et c >= 0
    Exemple(s) :
    $$$ creer_grille(4,3," ")
    [[' ', ' ', ' ', ' '], [' ', ' ', ' ', ' '], [' ', ' ', ' ', ' ']]
    $$$ creer_grille(1,1," ")
    [[' ']]
    """
    g = [elt]*c
    for i in range(c):
        g[i] = [elt]*l
    return g

    
def saisie_joueurs():
    """Demande les noms des 2 joueurs

    Précondition : aucune
    Exemple(s) :
    $$$ 
    """
    joueur1 = input("Donner le nom du joueur 1 : ")
    joueur2 = joueur1
    while joueur2 == joueur1:
        joueur2 = input("Donner le nom du joueur 2 : ")
    return (joueur1, joueur2)


def saisie_symbole(joueur1: str, joueur2: str):
    """Demande les symboles des 2 joueurs

    Précondition : aucune
    Exemple(s) :
    $$$ 
    """
    symbolej1 = input(f"Choisi ton symbole {joueur1} : ")
    symbolej2 = symbolej1
    while symbolej2 == symbolej1:
        symbolej2 = input(f"Choisi ton symbole {joueur2}: ")
    return (symbolej1, symbolej2)


def premier_joueur(joueur1: str, joueur2: str, symbolej1: str, symbolej2: str):
    """Tire aleatoirement le premier joueur

    Précondition : aucune
    Exemple(s) :
    $$$ 
    """
    j = choice((joueur1, joueur2))
    if j == joueur1:
        return (joueur1, symbolej1)
    else:
        return (joueur2, symbolej2)


def colonne_pleine(g, c: int)->bool:
    """verifie si une colonne est pleine

    Précondition : 0 <= c < nb_colonne
    Exemple(s) :
    $$$ g = [[' ', ' ', '-', '*'], ['-', '-', '*', '*'], [' ', ' ', ' ', '*']]
    $$$ colonne_pleine(g,1)
    True
    $$$ colonne_pleine(g,0)
    False
    """
    return g[c][0] != " "

def grille_pleine(g)->bool:
    """verifie si la grille est pleine

    Précondition : 
    Exemple(s) :
    $$$ grille_pleine([['*', '*', '-', '*'], ['-', '-', '*', '*'], [' ', ' ', ' ', '*']])
    False
    $$$ grille_pleine([['*', '*', '-', '*'], ['-', '-', '*', '*'], ['-', '-', '*', '*']])
    True
    """
    est_pleine = True
    i = 0
    while est_pleine and i < len(g):
        if not(colonne_pleine(g, i)):
            est_pleine = False
        i = i + 1
    return est_pleine
        

def ajoute_pion(g, c: str, pion: str):
    """ajoute un pion dans la colonne c

    Précondition : 0 <= c < nb_colonne
    Exemple(s) :
    $$$ g = [[' ', ' ', '-', '*'], ['-', '-', '*', '*'], [' ', ' ', ' ', '*']]
    $$$ ajoute_pion(g, 0, "*")
    ([[' ', '*', '-', '*'], ['-', '-', '*', '*'], [' ', ' ', ' ', '*']], (0, 1))
    $$$ ajoute_pion(g, 1, "*")
    ([[' ', ' ', '-', '*'], ['-', '-', '*', '*'], [' ', ' ', ' ', '*']], (1, 4))
    """
    g2 = deepcopy(g)
    i = len(g2[c]) 
    if not colonne_pleine(g2, c):
        i = i - 1
        while g2[c][i] != " ":
            i = i - 1
        g2[c][i] = pion
    return (g2, (c, i))

def alterne_joueurs(courant: str, noms_joueurs, symboles)->str:
    """Permet d’alterner les joueurs en renvoyant l’autre joueur, étant donné le joueur courant et
    les noms des deux joueurs : noms_joueurs

    Précondition : courant in noms_joueurs
    Exemple(s) :
    $$$ alterne_joueurs("a",("a", "b"),("/","*"))
    ("b","*")
    $$$ alterne_joueurs("b",("a", "b"),("/","*"))
    ("a","/")
    """
    joueur1, joueur2 = noms_joueurs
    symbolej1, symbolej2 = symboles
    if courant == joueur1:
        return (joueur2, symbolej2)
    else:
        return (joueur1, symbolej1)
    
def saisie_colonne(g)->int:
    """demande au joueur l'indice de la colonne ou il veut jouer

    Précondition : aucune
    Exemple(s) :
    $$$ 
    """
    saisie_correcte = False
    while not(saisie_correcte):
        entree = (input("Dans quelle colonne voulez-vous jouer? "))
        if entree.isnumeric():
            c= int(entree)
            saisie_correcte = c >= 0 and c < len(g) and not colonne_pleine(g, c)
        elif entree == "s":
            c = "s"
            saisie_correcte = True
    return c


def affiche_grille(g)->None:
    """affiche la grille passée en parametre

    Précondition : aucune
    Exemple(s) :
    $$$ 
    """
    for i in range(len(g[0])):
        ligne = "|"
        for j in range(len(g)):
            ligne = ligne + str(g[j][i]) + "|"
        print(ligne)
    indices = ""
    for i in range(len(g)):
        indices = indices + " " + str(i)
    print(indices)
        
                       
def verifie_colonne(g, coord_pion)->bool:
    """Renvoie True si 4 pions du même joueur sont alignés dans la colonne c

    Précondition : coord_pion est dans g
    Exemple(s) :
    $$$ verifie_colonne([[' ', ' ', '-', '*'], [' ', '*', '*', '*'], [' ', ' ', ' ', '*']], (1, 1))
    False
    $$$ verifie_colonne([[' ', ' ', '-', '*'], ['*', '*', '*', '*'], [' ', ' ', ' ', '*']], (1, 0))
    True
    $$$ verifie_colonne([[' ', '-', '-', '-', '-', '*'], [' ', ' ', '*', '*', '*', '-'], [' ', ' ', ' ', ' ', ' ', '*']], (0, 1))
    True
    """
    c, l = coord_pion
    i = l
    cpt = 0
    while i < len(g[0]) and g[c][i] == g[c][l]:
        i = i + 1
        cpt = cpt + 1
    return cpt >= 4
    
def verifie_ligne(g, coord_pion)->bool:
    """Renvoie True si 4 pions du même joueur sont alignés dans la ligne l

    Précondition : coord_pion est dans g
    Exemple(s) :
    $$$ verifie_ligne([[' ', '-', '*'], ['*', '*', '*'], [' ', ' ', '*'], [' ', '-', '*']], (2, 2))
    True
    $$$ verifie_ligne([[' ', '-', '*'], ['*', '*', '*'], [' ', ' ', '-'], [' ', '-', '-']], (2, 2))
    False
    $$$ verifie_ligne([[' ', '-', '-'], ['*', '*', '*'], [' ', ' ', '*'], [' ', '-', '*'], [' ', ' ', '*'], [' ', '-', '-']], (2, 2))
    True
    """
    c, l = coord_pion
    i = c
    cpt = 0
    while i < len(g) and g[i][l] == g[c][l]:
        i = i + 1
        cpt = cpt + 1
    i = c - 1
    while i >= 0 and g[i][l] == g[c][l]:
        i = i - 1
        cpt = cpt + 1
    return cpt >= 4

def verifie_diago1(g, coord_pion)->bool:
    """Renvoie True si 4 pions du même joueur sont alignés dans la diagonale qui va du haut gauche au bas droit

    Précondition : coord_pion est dans g
    Exemple(s) :
    $$$ verifie_diago1([['*', '-', '*'], ['*', '*', '*'], [' ', ' ', '*'], [' ', '-', '-']], (1,1))
    False
    $$$ verifie_diago1([['-', '*', '-', '*'], [' ', '-', '*', '*'], [' ', ' ', '-', '*'], [' ', ' ', '-', '-']], (0,0))
    True
    $$$ verifie_diago1([['-', '*', '-', '*'], [' ', '-', '*', '*'], [' ', ' ', '-', '*'], [' ', ' ', ' ', '-']], (3,3))
    True
    """
    c, l = coord_pion
    i = c
    j = l
    cpt = 0
    while i < len(g) and j < len(g[0]) and g[i][j] == g[c][l]:
        i = i + 1
        j = j + 1
        cpt = cpt + 1
    i = c - 1
    j = l - 1
    while i >= 0 and j >= 0 and g[i][j] == g[c][l]:
        i = i - 1
        j = j - 1
        cpt = cpt + 1
    return cpt >= 4


def verifie_diago2(g, coord_pion)->bool:
    """Renvoie True si 4 pions du même joueur sont alignés dans la diagonale qui va du haut droit au bas gauche

    Précondition : coord_pion est dans g
    Exemple(s) :
    $$$ verifie_diago2([['*', '-', '*'], ['*', '*', '*'], [' ', ' ', '*'], [' ', '-', '-']], (1,1))
    False
    $$$ verifie_diago2([['-', '*', '-', '*'], [' ', ' ', '*', '*'], [' ', '*', '-', '*'], ['*', '*', '-', '-']], (1,2))
    True
    $$$ verifie_diago2([['-', '*', '-', '*'], [' ', '-', '*', '*'], [' ', '*', '-', '*'], ['*', '*', '-', '-']], (3,0))
    True
    """
    c, l = coord_pion
    i = c
    j = l
    cpt = 0
    while i >= 0 and j < len(g[0]) and g[i][j] == g[c][l]:
        i = i - 1
        j = j + 1
        cpt = cpt + 1
    i = c + 1
    j = l - 1
    while i < len(g) and j >= 0 and g[i][j] == g[c][l]:
        i = i + 1
        j = j - 1
        cpt = cpt + 1
    return cpt >= 4


def ajoute_score(gagnant: str, score: int, fichier: str)->type(None):
    """ajoute le score du gagnant au fichier fichier

    Précondition : 
    Exemple(s) :
    $$$ 
    """
    with open(fichier,"a") as f:
        f.write(f"{gagnant} : {score}\n")
        


    

if __name__ == '__main__':
    # éxécuté qd ce module n'est pas initialisé par un import.
    joueur1, joueur2 = saisie_joueurs()
    symbolej1, symbolej2 = saisie_symbole(joueur1, joueur2)
    score = 0
    courant = premier_joueur(joueur1, joueur2, symbolej1, symbolej2)
    g = creer_grille(6, 7, " ")
    fin = False
    
    while not fin:
        courant = alterne_joueurs(courant[0], (joueur1, joueur2), (symbolej1, symbolej2))
        affiche_grille(g)
        print("A ton tour " + courant[0])
        c = saisie_colonne(g)
        g, coord_pion = ajoute_pion(g, c, courant[1])
        score = score + 1
        fin = grille_pleine(g) or verifie_colonne(g, coord_pion) or verifie_ligne(g, coord_pion) or verifie_diago1(g, coord_pion) or verifie_diago2(g, coord_pion)
        
    affiche_grille(g)
    if grille_pleine(g):
        print("Match nul")
    else:
        print(courant[0] + " a gagné !")
        ajoute_score(courant[0], score//2, "scores.txt")