def pile_vers_tableau(pile, n):
    tableau = [0] * n
    etape = creer_pile()

    i = 0

    while not est_vide(pile):
        valeur = depiler(pile)
        empiler(etape, valeur)

    while not est_vide(etape):
        valeur = depiler(etape)
        tableau[i] = valeur
        empiler(pile, valeur)
        i += 1

    return tableau



def tours_vers_matrice(tours, n):
    '''
    Renvoie le tableau à deux dimensions correspondant aux tours.
    '''
    matrice = []

    for pile in tours:
        matrice.append(pile_vers_tableau(pile, n))

    return matrice     





def affichage_matrice(matrice, n):
    
    for j in range(n-1, -1, -1):
        ligne = ""
        for i in range(3):
            if matrice[i][j] == 0:
                ligne += " |"
            else:
                ligne += " " + str(matrice[i][j])
        print(ligne)






def affichage_tours(tours, n):
    matrice = tours_vers_matrice(tours, n)

    affichage_matrice(matrice, n)

    print("=======")




def resoudre(tours, n_disques, n, origine, cible, interm):
    if n == 0:
        return None

    else:
        resoudre(tours, n_disques, n-1, origine, interm, cible)

        deplacer(tours, origine, cible)

        affichage_tours(tours, n_disques)
        
        resoudre(tours, n_disques, n-1, interm, cible, origine)





def affichage_complexe(matrice, n):
    for j in range(n-1, -1, -1):
        ligne = ""

        for i in range(3):
            disque = matrice[i][j]

            if disque == 0:
                ligne += " " * n + "|" + " " * n
            else:
                espaces = n - disque
                ligne += " " * espaces + "=" * (2 * disque + 1) + " " * espaces

            ligne += "  "

        print(ligne)  


def affichage_tours(tours, n):
    matrice = tours_vers_matrice(tours, n)
    affichage_complexe(matrice, n)
    print("-" * (6*n + 5))



def resoudre(tours, n_disques, n, origine, cible, interm):
    if n == 0:
        return None
    else:
        resoudre(tours, n_disques, n-1, origine, interm, cible)

        deplacer(tours, origine, cible)
        affichage_tours(tours, n_disques)

        resoudre(tours, n_disques, n-1, interm, cible, origine)
