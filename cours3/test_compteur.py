import unittest
from compteur import Compteur

class TestCompteur(unittest.TestCase):
    def test_compter_les_mots(self):
        texte = "Test test, TEST! chat."
        compteur = Compteur(texte)
        resultat = compteur.compter_les_mots()
        attendu = {'test': 3, 'chat': 1}
        self.assertEqual(resultat, attendu)

if __name__ == '__main__':
    unittest.main()