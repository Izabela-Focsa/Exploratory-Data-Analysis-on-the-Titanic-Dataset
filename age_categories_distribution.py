import pandas as pd
import matplotlib.pyplot as graf

informatii = pd.read_csv('train.csv')

#iau in variabila varste coloana Age din setul de date fara valorile null
varste = informatii['Age'].dropna()

#iau varsta maxima din coloana selectata
varsta_maxima = varste.max()

#salvez fiecare categorie ca tuplu care contine capetele intervalelor
#iau 4 variabile in care o sa calculez numarul de persoane care fac parte din categoria asociata 
categ1 = (0, 20)
nr_c1 = 0
categ2 = (21, 40)
nr_c2 = 0
categ3 = (41, 60)
nr_c3 = 0
categ4 = (61, varsta_maxima)
nr_c4 = 0

#parcurg varstele si calculez numarul de persoane din fiecare categorie
for i in varste:
    if i >= categ1[0] and i <= categ1[1]:
        nr_c1 += 1
    elif i >= categ2[0] and i <= categ2[1]:
        nr_c2 += 1
    elif i >= categ3[0] and i <= categ3[1]:
        nr_c3 += 1
    elif i >= categ4[0] and i <= categ4[1]:
        nr_c4 += 1

#afisez numarul de persoane din fiecare categorie
print("Numarul persoanelor cu varsta in categoria 1 este:", nr_c1)
print("Numarul persoanelor cu varsta in categoria 2 este:", nr_c2)
print("Numarul persoanelor cu varsta in categoria 3 este:", nr_c3)
print("Numarul persoanelor cu varsta in categoria 4 este:", nr_c4)

#creez o coloana noua care momentan contine varstele
informatii['Categoria de varsta'] = informatii['Age']

for i in range(len(informatii)):
    varsta = informatii.loc[i, 'Age'] #parcurg varstele din coloana Age
    if pd.notna(varsta):  #verific sa nu fie null
        if varsta >= categ1[0] and varsta <= categ1[1]: #daca varsta e in cat. 1
            informatii.loc[i, 'Categoria de varsta'] = 1 #pun numarul categoriei pe coloana noua creata
        #mai departe analog cu ce am facut mai devreme, pentru fiecare categorie
        elif varsta >= categ2[0] and varsta <= categ2[1]:
            informatii.loc[i, 'Categoria de varsta'] = 2
        elif varsta >= categ3[0] and varsta <= categ3[1]:
            informatii.loc[i, 'Categoria de varsta'] = 3
        elif varsta >= categ4[0] and varsta <= categ4[1]:
            informatii.loc[i, 'Categoria de varsta'] = 4

#creez un nou fisier in care copiez setul de date cu coloana adaugata
informatii.to_csv('train_age_categories_distribution.csv', index = False)

#salvez datele pentru grafic in liste
categories = ['0-20', '21-40', '41-60', '61+']
values = [nr_c1, nr_c2, nr_c3, nr_c4]

#creez garficul
graf.figure(figsize = (10, 10))
graf.bar(categories, values, color = ['red', 'blue', 'purple', 'gray'])
graf.xlabel('Categorii de varsta', fontsize = 15)
graf.ylabel('Numar de persoane', fontsize = 15)
graf.title('Distributia persoanelor pe categorii de varsta', fontsize = 20)

graf.savefig('./age_categories_distribution.png')
