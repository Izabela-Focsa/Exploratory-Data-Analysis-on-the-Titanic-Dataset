import pandas as pd

informatii = pd.read_csv('train.csv')

nr_randuri, nr_coloane = informatii.shape

#aflu coloanele cu valori lipsa
coloane_valori_lipsa = informatii.columns[informatii.isnull().any()]

#determin numarul si proportia valorilor lipsa pentru fiecare coloana identificata
for coloana in coloane_valori_lipsa:
    numar_valori_lipsa = informatii[coloana].isnull().sum()
    procent_valori_lipsa = numar_valori_lipsa / nr_randuri * 100
    print(f"{coloana} are {numar_valori_lipsa} valori lipsa, care sunt in procent de: {procent_valori_lipsa:.2f}")

print("")

#functia calculeaza numarul si procentul valorilor lipsa de pe o coloana data pe randurile date
def calculeaza_valori_lipsa(info, coloana):
    numar_valori_lipsa = info[coloana].isnull().sum()
    procent_valori_lipsa = numar_valori_lipsa / len(info) * 100
    return numar_valori_lipsa, procent_valori_lipsa

#iterez prin fiecare coloana cu valori lipsa si calculez numarul si
#procentul de valori lipsa pentru fiecare clasa ceruta
for coloana in coloane_valori_lipsa:
    #numarul total de valori lipsa pentru fiecare coloana
    numar_total_valori_lipsa = informatii[coloana].isnull().sum()

    #grupez randurile cu decedati
    pasageri_dec = informatii[informatii['Survived'] == 0]
    numar_lipsa_dec = pasageri_dec[coloana].isnull().sum()
    procent_decese = numar_lipsa_dec / numar_total_valori_lipsa * 100
    
    #grupez supravietuitorii
    pasageri_surv = informatii[informatii['Survived'] == 1]
    numar_lipsa_surv = pasageri_surv[coloana].isnull().sum()
    procent_supravietuitori = numar_lipsa_surv / numar_total_valori_lipsa * 100
    
    #afisez rezultatele
    print(f"{coloana} are {numar_lipsa_dec} valori lipsa pentru persoanele decedate, in procent de: {procent_decese:.2f}")
    print(f"{coloana} are {numar_lipsa_surv} valori lipsa pentru persoanele care au supravietuit, in procent de: {procent_supravietuitori:.2f}")
    print("")
