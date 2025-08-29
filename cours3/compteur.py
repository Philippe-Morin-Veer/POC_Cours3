import operator
import string
class Compteur():
    def __init__(self,texte):
        self.texte = texte
    def compter_les_mots(self):
        #lowercase et retire la ponctuation lower met en lowercase et translate retire la ponctuation
        texte_sans_ponctuation = self.texte.lower().translate(str.maketrans('', '', string.punctuation))
        mots = texte_sans_ponctuation.split()
        compte_des_mots = {}
        for mot in mots:
            if mot not in compte_des_mots:
                compte_des_mots[mot] = 1
            else:
                compte_des_mots[mot] = compte_des_mots[mot] + 1
        # Retourne le dictionnaire au lieu de l'afficher
        return compte_des_mots
