def creer_pile():
    '''Renvoie une pile vide'''
    return []

def est_vide(pile):
    '''Renvoie un booléen, True si la pile est vide et False sinon'''
    return pile == []

def empiler(pile, element):
    '''Empile element au sommet de pile'''
    pile.append(element)
    
def depiler(pile):
    '''Renvoie et enlève la valeur du sommet de pile'''
    assert not est_vide(pile), "Pile vide"
    return pile.pop()



def sommet(pile):
    
    ''' Renvoie la valeur au sommet de la pile mais sans la supprimer de la pile '''
    if est_vide(pile):
        raise IndexError('pile vide')
    else :
        valeur = depiler(pile)
        empiler(pile,valeur)
        return valeur



def mettre_disques(pile, n):
    '''met des disques de taille n à 1 sur la pile'''
    for i in range(n,0,-1):
        empiler(pile,i)


def creation_tours(n):
    ''' renvoie une liste de 3 piles,
    la première correspond à la pile des n disques,
    les autres étant vides.'''
    p1 = creer_pile()
    p2 = creer_pile()
    p3 = creer_pile()
    mettre_disques(p1, n)
    return [p1,p2,p3]

def deplacer(tours, origine, cible):
    '''
    déplace la valeur au sommet de la pile d’indice origine vers le sommet de la pile d’indice cible.
    Si le déplacement n’est pas possible, parce qu’il ne respecte pas les règles du jeu, les piles ne sont pas modifiées.
    '''
    origine = tours[origine]
    cible = tours[cible]
    if not est_vide(origine) and (est_vide(cible) or sommet(origine) < sommet(cible)) :
        empiler(cible,depiler(origine))





def resoudre(tours, n, origine, cible, interm):
    if n == 0 : 
        return None
    else :
        resoudre(tours,n-1,origine,interm,cible)
        deplacer(tours,origine,cible)
        resoudre(tours,n-1,interm,cible,origine)





def nb_etapes(n):
    if n == 1 :
        return 1
    else:
        return 2* nb_etapes(n-1) +1
    
    
