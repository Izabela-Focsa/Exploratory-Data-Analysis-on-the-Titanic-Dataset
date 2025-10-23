import pandas as pd
import matplotlib.pyplot as graf
import numpy as np

informatii = pd.read_csv('train.csv')

pers_in_viata = 0
nr_pers, nr_coloane = informatii.shape #aflu numarul de randuri care este defapt numarul de pasageri

for i in informatii['Survived']: #iterez prin coloana cu informatiile necesare
    if i: #daca coloana contine 1, atunci inseamna ca persoana a supravietuit
        pers_in_viata += 1 #calculez cate persoane au supravietuit

#calculez procentul persoanelor in viata
procent_supravietuitori = pers_in_viata / nr_pers * 100 
#daca stiu numarul de persoane si cate au supravietuit stiu si cate au decedat
#calculez procentul perosanlor decedate
procent_decese = (nr_pers - pers_in_viata) / nr_pers * 100
#afisez procentele
print(f"Procentul persoanelor care au supravietuit este: {procent_supravietuitori:.2f}")
print(f"Procentul persoanelor care nu au supravietuit este:{procent_decese:.2f}")

nr_clasa1 = 0 #aici salvez numarul persoanelor din clasa 1
nr_clasa2 = 0 #aici salvez numarul persoanelor din clasa 2
nr_clasa3 = 0 #aici salvez numarul persoanelor din clasa 3

#calculez cate persoane sunt in fiecare clasa
for i in informatii['Pclass']:
    if i == 1:
        nr_clasa1 += 1
    elif i == 2:
            nr_clasa2 += 1
    else: 
        nr_clasa3 += 1

#calculez procentul persoanelor din fiecare clasa
procent_clasa1 = nr_clasa1 / nr_pers * 100
procent_clasa2 = nr_clasa2 / nr_pers * 100
procent_clasa3 = nr_clasa3 / nr_pers * 100

#afisez procentele
print(f"Procentul persoanelor din clasa 1 este: {procent_clasa1:.2f}")
print(f"Procentul persoanelor din clasa 2 este: {procent_clasa2:.2f}")
print(f"Procentul persoanelor din clasa 3 este: {procent_clasa3:.2f}")

nr_barbati = 0 #aici salvez numarul barbatilor din setul de date
nr_femei = 0 #aici salvez numarul femeilor din setul de date

#aflu numarul fiecarui gen
for i in informatii['Sex']:
    if i == "male":
        nr_barbati += 1
    else:
        nr_femei += 1

#calculez procentele
procent_barbati = nr_barbati / nr_pers * 100
procent_femei = nr_femei / nr_pers * 100

#afisez procentele
print(f"Procentul barbatilor este: {procent_barbati:.2f}")
print(f"Procentul femeilor este: {procent_femei:.2f}")

#separ valorile pentru graficul de bare
valori1 = [procent_supravietuitori, procent_decese]
valori2 = [procent_clasa1, procent_clasa2, procent_clasa3]
valori3 = [procent_barbati, procent_femei]

#fac setarile graficului pe fiecare bara
barWidth = 0.25
categoria1 = np.arange(len(valori1))
categoria2 = np.arange(len(valori2)) + len(categoria1) + 1
categoria3 = np.arange(len(valori3)) + len(categoria1) + len(categoria2) + 2

#configurez graficul
graf.figure(figsize=(12, 8))

#desenez fiecare categorie
graf.bar(categoria1, valori1, color = 'red', width = barWidth, label = 'Rata de supravietuire')
graf.bar(categoria2, valori2, color = 'blue', width = barWidth, label = 'Distributia pe clase')
graf.bar(categoria3, valori3, color = 'purple', width = barWidth, label = 'Distributia pe gen')

#setez etichetele pe axa x
all_positions = np.concatenate([categoria1, [np.nan], categoria2, [np.nan], categoria3])
categorii = ['Supravietuitori', 'Decedati', '', 'Clasa 1', 'Clasa 2', 'Clasa 3', '', 'Barbati', 'Femei']

#setez etichetele pe axa x
#folosesc toate pozitiile calculate(cu NaN pentru a sari peste pozitiile fara date) și categoriile respective
try:
    #incerc sa setez etichetele folosind pozitiile calculate cu NaN pentru a pastra spatiile goale
    graf.xticks(all_positions[~np.isnan(all_positions)], categorii, rotation = 0)
except ValueError as e:
    #setez etichetele pentru toate pozitiile concatenate, fara spatii goale
    graf.xticks(np.concatenate([categoria1, categoria2, categoria3]), ['Supravietuitori', 'Decedati', 'Clasa 1', 'Clasa 2', 'Clasa 3', 'Barbati', 'Femei'])


#adaug titlul si categoria
graf.xlabel('Categorie', fontweight = 'bold', fontsize = 20)
graf.ylabel('Procentaj', fontweight = 'bold', fontsize = 20)

graf.legend() #creez legenda
graf.tight_layout() #ajustez layout-ul pentru a nu taia etichetele
graf.savefig('./survival_gender_class_percentages.png') #salvez graficul ca fisier png
