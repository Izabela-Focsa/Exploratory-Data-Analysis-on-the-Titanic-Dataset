import pandas as pd
import matplotlib.pyplot as graf

informatii = pd.read_csv('train.csv')

copii = 0
adulti = 0

#verific daca varstele care nu sunt nule sunt sub 18
for i in informatii['Age']:
    if pd.notna(i):
        if i < 18.0:
            copii += 1 #daca da, incrementez variabila care retine numarul de copii
        else:
            adulti += 1 #altfel, incrementez variabila care retine numarul de adulti

#calculez procentul de copii din totalul de persoane care nu au varsta nula
procent_copii = copii / (copii + adulti) * 100

#afisez procentul calculat
print(f"Procentul copiilor de la bord este: {procent_copii:.2f}")

copii_in_viata = 0
adulti_in_viata = 0

#parcurg coloanele age si survived 
for i in range(len(informatii)):
    varsta = informatii.loc[i, 'Age']
    in_viata = informatii.loc[i, 'Survived']
    if pd.notna(varsta) and pd.notna(in_viata): #daca nici valoarea din coloana Age si nici aia din Survived nu sunt null
        if varsta < 18.0 and in_viata == 1: #verific daca persoana este copil si a supravietuit
            copii_in_viata += 1
        elif in_viata == 1 and varsta >= 18.0: #verific daca persoana este adult si a supravietuit
            adulti_in_viata += 1

#calculez procentul copiilor care au supravietuit
proc_copii_in_viata = copii_in_viata / copii * 100
#calculez procentul adultilor care au supravietuit
proc_adulti_in_viata = adulti_in_viata / adulti * 100

#afisez procentele
print(f"Procentul copiilor care au supravietuit este: {proc_copii_in_viata:.2f}")
print(f"Procentul adultilor care au supravietuit este: {proc_adulti_in_viata:.2f}")

#creez graficul
etichete = ['Copii', 'Adulti']
procente_supravietuire = [proc_copii_in_viata, proc_adulti_in_viata]

graf.figure(figsize=(10, 10))
graf.bar(etichete, procente_supravietuire, color = ['red', 'blue'])
graf.xlabel('Categorie', fontsize = 15)
graf.ylabel('Rata de supravietuire', fontsize = 15)
graf.title('Rata de supravietuire pentru copii si adulti', fontsize = 20)

graf.savefig('./children_vs_adults_survival.png')
