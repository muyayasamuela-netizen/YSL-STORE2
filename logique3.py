#QUESTION 3

#Considérez n\in\{3,5,10,20,30,40\}. Calculez v dans chaque cas. Adaptez votre programme pour produire les lignes progressivement, sans conserver toute la table en mémoire.
#  Lorsque l'affichage intégral est impraticable, présentez les dix premières et les dix dernières valuations, sans parcourir toutes les lignes intermédiaires. 
# Expliquez pourquoi le calcul de v, l'affichage d'un extrait et l'écriture intégrale du tableau constituent trois opérations distinctes. 
# Ne tentez pas d'exporter intégralement les cas les plus volumineux.

def valuation(i, n):
#def a definir une fonction auquel on donne un nom et qu'on pourra utiliser plus tard
    #Cette fonction génère la i-ème valuation de (p_{1},...,p_{n}) sous forme de tableau.
    #Elle utilise la fonction product pour générer toutes les valuations, mais ne conserve pas toutes les lignes en mémoire.
    #Elle retourne la i-ème valuation sous forme de liste.

    binaire = format(i, f'0{n}b')
    #La fonction format convertit l'entier i en une chaîne binaire de longueur n, en ajoutant des zéros à gauche si nécessaire.
    return binaire.replace('0', 'V').replace('1', 'F')
for n in [3, 5, 10, 20, 30, 40]:
    v = 2 ** n
    print(f"Pour n={n}, le nombre de valuations est: {v}")

    if v <= 20:
        #Si le nombre de valuations est inférieur ou égal à 20, on affiche toutes les valuations.
        for i in range(v):
            print(i,valuation(i, n))
            #cette boucle affiche toutes les valuations de (p_{1},...,p_{n}) sous forme de tableau.
    else:
        #Si le nombre de valuations est supérieur à 20, on affiche seulement les dix premières et les dix dernières valuations.
        print("Les dix premières valuations:")
        for i in range(10):
            print(i,valuation(i, n))
        print("...")
        print("Les dix dernières valuations:")
        for i in range(v-10, v):
            print(i,valuation(i, n))

#Le calcul de v = 2ⁿ est une simple opération arithmétique, indépendante du contenu du tableau.
#  L'affichage d'un extrait ne nécessite de produire que 20 lignes, quelle que soit la valeur de n. 
# L'écriture intégrale exige en revanche de générer et d'enregistrer les 2ⁿ lignes, ce qui devient irréalisable pour n = 30 et n = 40. 