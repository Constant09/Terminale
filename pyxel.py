import pyxel

class Jeu:
    def __init__(self):
        # 1. Creer la fenetre
        pyxel.init(160, 120, title="Mon premier programme")
        # 2. Les variables du jeu deviennent des ATTRIBUTS de l'objet Jeu
        self.x = 0
        self.couleur = 1
        self.vitesse = 1
        # 3. Lancer la boucle : Pyxel appellera self.update puis self.draw, 30 fois par seconde
        pyxel.run(self.update, self.draw)

    def update(self):
        # plus besoin de global : self.x appartient au jeu
        if self.x > 135:
            self.vitesse = -self.vitesse
        elif self.x < 0 :
            self.vitesse = -self.vitesse
        self.x = self.x + self.vitesse
        if pyxel.btnp(pyxel.KEY_SPACE) :
            if self.couleur == 15 :
                self.couleur = 1
            self.couleur = self.couleur + 1
    def draw(self):
        pyxel.cls(0)
        pyxel.text(self.x, 56, "BONJOUR", self.couleur)

# creer l'objet Jeu suffit a tout lancer
Jeu()
import pyxel

class Objet:
    """Un objet du jeu dessine avec UN caractere : 4 pixels de large, 6 pixels de haut."""

    def __init__(self, x, y, caractere, couleur=7):
        self.x = x
        self.y = y
        self.caractere = caractere
        self.couleur = couleur

    def draw(self):
        pyxel.text(self.x, self.y, self.caractere, self.couleur)

    def centrer(self):
        self.x = (pyxel.width - 4) // 2


class Jeu:
    def __init__(self):
        pyxel.init(160, 120, title="Un objet, un caractere")

        # L'ecran est une grille de 40 colonnes et 20 lignes
        self.colonnes = pyxel.width // 4
        self.lignes = pyxel.height // 6

        self.objets = []

        # Premiere rangee d'envahisseurs
        for colonne in range(10, 30, 2):
            self.objets.append(Objet(4 * colonne, 6 * 3, "M", 8))

        # Deuxieme rangee d'envahisseurs, decalee d'une case
        for colonne in range(11, 30, 2):
            self.objets.append(Objet(4 * colonne, 6 * 4, "M", 9))

        self.objets.append(Objet(4 * 14, 6 * 8, "*", 10))
        self.objets.append(Objet(4 * 19, 6 * 13, "|", 10))

        # Le vaisseau
        vaisseau = Objet(4 * 19, 6 * (self.lignes - 2), "A", 11)

        # Centrer le vaisseau horizontalement
        vaisseau.centrer()
        self.objets.append(vaisseau)

        pyxel.run(self.update, self.draw)

    def update(self):
        pass

    def draw(self):
        pyxel.cls(0)

        for objet in self.objets:
            objet.draw()

        pyxel.text(2, 2, str(self.colonnes) + " colonnes x " + str(self.lignes) + " lignes", 7)


Jeu()
