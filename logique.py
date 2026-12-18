#QUESTION 2
#Écrivez un programme Python qui demande un entier n>=1, calcule v=2**n et génère, sans répétition, toutes les valuations de (p_{1},...,p_{n}) sous forme de tableau.
#Pour les petites valeurs de n, le tableau doit pouvoir être affiché intégralement ; prévoyez également une exportation au format CSV. 
#Expliquez les instructions essentielles du programme et vérifiez le résultat pour n=3.

import csv
# Extension Pour ecrire le tableau dans un fichier CSV (comma-separated values)
from itertools import product
#  Pour générer toutes les valuations de (p_{1},...,p_{n}) sous forme de tableau
#itertools module standard de la bibliotheque python
#Demander à l'utilisateur de saisir un entier n >= 1
n = int(input("Entrez un entier n >= 1: "))
if n < 1:
    raise ValueError("n doit être supérieur ou égal à 1.")
#raise sert a declencher volontairement une exception(erreur) si la condition n'est pas respectée

v= 2 ** n
print("Le nombre de valuations est:", v)

lignes = list(product(["V", "F"], repeat=n))
#product génère toutes les combinaisons possibles de "V" et "F" pour n variables, sans répétition.
#repeat=n signifie que chaque combinaison aura n éléments.
Entete = [f"p_{i+1}" for i in range(n)]
#Entete contient les noms des variables (p_1, p_2, ..., p_n)
#f"p_{i+1}" est une f-string qui permet d'insérer la valeur de i+1 dans la chaîne de caractères.
#Notons que une f-string est une chaîne de caractères qui permet d'insérer des expressions Python à l'intérieur de la chaîne en utilisant des accolades {}.
#range est une fonction qui genere une suite de nombre entiers, ici de i a n
#Afficher le tableau 
print("\t".join(Entete))
#\t est un caractère d'échappement qui représente une tabulation, ce qui permet d'aligner les colonnes du tableau.
#.join(Entete) permet de créer une seule chaîne de caractères à partir de la liste Entete, en séparant les éléments par des tabulations.
for ligne in lignes:
#La boucle for repete l'affichage pour chaque ligne du tableau, en affichant les valuations de (p_{1},...,p_{n}) sous forme de tableau.
    print("\t".join(ligne))

#Ecrire le tableau dans un fichier CSV
with open("valuations.csv", mode="w", newline="") as fichier_csv:
    writer = csv.writer(fichier_csv)
    writer.writerow(Entete)
    writer.writerows(lignes)

