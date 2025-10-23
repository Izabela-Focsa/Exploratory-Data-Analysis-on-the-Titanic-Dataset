import pandas as pd
import matplotlib.pyplot as graf

informatii = pd.read_csv('train.csv')

#extrag titlurile din coloana cu nume
informatii['Titlu'] = informatii['Name'].str.extract(' ([A-Za-z]+)\.', expand = False)

#pun intr-ul dictionar fircare titlu si sexul corect
titluri_valide = {
    'Mr': 'male',
    'Mrs': 'female',
    'Miss': 'female',
    'Master': 'male',
    'Don': 'male',
    'Rev': 'male',
    'Dr': None,  #poate fi asociat si cu gen masculin si cu gen feminin
    'Mme': 'female',
    'Ms': 'female',
    'Major': 'male',
    'Lady': 'female',
    'Sir': 'male',
    'Mlle': 'female',
    'Col': 'male',
    'Capt': 'male',
    'Countess': 'female',
    'Jonkheer': 'male'
}

#verific daca titlurile se potrivesc cu genul, exceptie fiind titlul Dr.
def verifica_corespundenta(row):
    titlu = row['Titlu']
    sex = row['Sex']
    if titlu in titluri_valide:
        if titluri_valide[titlu] is not None:
            return titluri_valide[titlu] == sex
        else:
            return True
    else:
        return False

informatii['Titlu_corespunde'] = informatii.apply(verifica_corespundenta, axis = 1)

#verific daca titlurule corespund
titluri_invalide = informatii[informatii['Titlu_corespunde'] == False]
#afisez titlurile care nu corespund
#sau un mesaj care sa indice ca toate sunt corecte in caz ca nu exista
if not titluri_invalide.empty:
    print("Persoane cu titluri care nu corespund sexului:", titluri_invalide[['Name', 'Sex', 'Titlu']])
else:
    print("Nu exista titluri care nu corespund sexului")

#calculez frecventa fiecarui titlu
frecventa_titluri = informatii['Titlu'].value_counts()

#reprezint grafic fiecare titlu
graf.figure(figsize = (10, 10))
frecventa_titluri.plot(kind = 'bar', color = 'purple')
graf.xlabel('Titlu', fontsize = 15)
graf.ylabel('Numarul de persoane', fontsize = 15)
graf.title('Distributia titlurilor de noblete', fontsize = 20)
graf.tight_layout()

graf.savefig('./title_gender_consistency.png')
