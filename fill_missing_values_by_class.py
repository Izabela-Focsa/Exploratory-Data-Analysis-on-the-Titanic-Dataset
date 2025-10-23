import pandas as pd

informatii = pd.read_csv('train.csv')

#aflu media de varsta pentru pasagerii care au supravietuit si care n-au supravietuit
medie_varsta = informatii.groupby('Survived')['Age'].transform('mean')
#completez valorile lipsa
informatii['Age'] = informatii['Age'].fillna(medie_varsta)

#creez o lista cu coloanele categoriale
coloane_categoriale = ['Embarked', 'Cabin']  # Adăugați alte coloane categoriale dacă este cazul

def afla_valoare(x):
    if not x.mode().empty:
        if len(x.mode()) > 0:
            return x.mode()[0].split()[0]
        else:
            return x.mode()[0]
    else:
        return 'Nu se poate afla'


#completez valorile lipsa pentru coloanele salvate in lista
#cu cea mai frecventa valoare intalnita la pasagerii cu acelasi status de sipravietuire
for col in coloane_categoriale:
    valori = informatii.groupby('Survived')[col].transform(afla_valoare)
    informatii[col] = informatii[col].fillna(valori)

#verific daca mai sunt valori lipsa
print(informatii.isnull().sum())

#salvez setul de date completat
informatii.to_csv('train_fill_missing_values_by_class.csv', index = False)
