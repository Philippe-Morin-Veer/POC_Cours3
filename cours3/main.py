from compteur import Compteur
#print("Allo")
#compteur= Compteur("Le chat est tres tres gros")
#compteur.compter_les_mots()
with open("test.txt", "r", encoding="utf-8") as f:
    texte = f.read()
compteur=Compteur(texte)
print(compteur.compter_les_mots())