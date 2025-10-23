import pandas as pd

informatii = pd.read_csv('train.csv')

nr_randuri, nr_coloane = informatii.shape
print(f"Numarul de coloane:", nr_coloane) #afisez numarul de coloane

print("Tipul de date de pe fiecare coloana este:")
print(informatii.dtypes) #afisez tipul de date pe fiecare coloana

print("Numarul de valori nule de pe fiecare coloana este:")
print(informatii.isnull().sum()) #afisez numarul de valori lipsa de pe fiecare coloana

print("Numarul de randuri este:", nr_randuri) #afisez numarul de randuri

ok = 1 #iau o variabila sa verific daca exista randuri duplicate
randuri_duplicate = informatii.duplicated() #salvez output-ul functiei sa pot sa iterez prin el

for index in randuri_duplicate:
    if index: #daca exista un rand duplicat
        ok = 0 #marchez acest lucru cu variabila ok
        break #si ies din for pentru ca am informatia necesara
if ok: #daca ok are voloarea 1 inseamna ca nu am gasit mai devreme randuri duplicate
    print("Nu exista randuri duplicate.")
else: #altfel inseamna ca exista
    print("Exista randuri duplicate.")

