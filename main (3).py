#rachad 
import pandas as pd
data = {
    "Séquence":["ATGCGTACGTA","GCTAGCTAGGCC","ATGCGCGTAAGT","TACGATCGTA","ATGAAAGGCTT","CGTACGTAGC","TTAACCGGAT"],
    "longueur":[12,12,12,10,11,10,10],
    "pourcentage GC":[50,66.67,58.33,40,45.45,60,50],
}
# la première question:  Création  et afficher le tableau des séquence et longueur et pourcentage d'ADN
#création d'un Data frame c'est a dire un tableau pandas
tableau = pd.DataFrame(data)
print("**********creation et affichage le tableau pandas**********")
#affichage du tableau
print("1/***tableau des séquences et langueur et pourcentage GC ADN***")
print(tableau,"\n")
# la deuxième  question: afficher le tableau de longueur
print("2/**********tableau de Longeur**********")
longueur=tableau["longueur"]
print(longueur,"\n")
# la troixième question:Filtrage les séquences dont la longueur est supérieure à 10
print("3/***Filtrage les séquences dont la longueur est supérieure à 10***")
filtred_tableau=tableau[tableau["longueur"]<10]
print(filtred_tableau,"\n")
#la quatrième question : Calculer le pourcentage moyen de GC avec 3 chiffres après la virgule
print("4/***la moyen du pourcentage de GC avec 3 chiffres après la virgule***")
average_gc=tableau["pourcentage GC"].mean()
print(f"pourcentage moyen de GC:{average_gc:.3f}%","\n")
#la cinquième question: Ajouter une colonne de “Catégorie GC”
print("5/***l'ajoute d'une nouvelle colonne de catégorie GC***")
tableau["catégorie GC"]=tableau["pourcentage GC"].apply(lambda x:"Riche" if x > 55 else("Moyen" if 45<= x <= 55 else "Faible" ))
print(tableau,"\n")
#la sixième question: Ajouter une colonne contenat  le nombre de G dans chaque séquence.
print("6/***colonne de nombre de G***")
tableau["nombre de G"]= tableau["Séquence"].str.count("G")
print(tableau,"\n")
#la septième question: Calcule l‟écart-type du %GC et de la longueur des séquences
print("7/***l'ecart-type et la langueur des séquences***")
average_gc=tableau["pourcentage GC"].std()
print(f"l'ecart type de GC:{average_gc:.3f}%")
average_gc=tableau["longueur"].std()
print(f"l'ecart type DE longueur:{average_gc:.3f}%")
#la huitième question: Sauvegarder le tableau final dans un fichier CSV
tableau.to_csv("tableau de séquence .csv",index=False)
