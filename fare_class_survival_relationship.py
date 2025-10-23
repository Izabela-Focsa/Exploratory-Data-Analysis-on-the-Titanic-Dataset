import pandas as pd
import matplotlib.pyplot as graf
import seaborn as sns

informatii = pd.read_csv('train.csv')

#creez o coloana care are ca valori la fiecare pasager True sau False in functie de prezenta rudelor acestuia pe vas
informatii['Fara rude'] = (informatii['SibSp'] + informatii['Parch'] == 0)

#calculez numarul persoanelor cu rude si numarul persoanelor fara, plus numarul persoanelor care au supravietuit cu rude si fara
pers_fara_rude = len(informatii[informatii['Fara rude'] == True])
pers_cu_rude = len(informatii[informatii['Fara rude'] == False])
pers_in_viata_fara_rude = len(informatii[(informatii['Fara rude'] == True) & (informatii['Survived'] == 1)])
pers_in_viata_cu_rude = len(informatii[(informatii['Fara rude'] == False) & (informatii['Survived'] == 1)])

#calculez din fiecare categorie(cu rude/fara rude) procentul de supravietuire
procent_S_pers_fara_rude = pers_in_viata_fara_rude / pers_fara_rude * 100
procent_S_pers_cu_rude = pers_in_viata_cu_rude / pers_cu_rude * 100

#salvez intr-o lista cele doua statuturi posibile si procentele
etichete = ['Singur', 'Cu rude']
procente_supravietuire = [procent_S_pers_fara_rude, procent_S_pers_cu_rude]

#creez graficul
graf.figure(figsize=(10, 6))
sns.barplot(x = etichete, y = procente_supravietuire)
graf.xlabel('Statut')
graf.ylabel('Procentaj supravietuitori')
graf.title('Procentajul supravietuitorilor in functie de rudele pe care le are pe vas')
graf.ylim(0, 100)  #am setat range-ul de valori pentru axa y
graf.savefig('./fare_class_survival_relationship_1.png')
graf.close()

#afisez cat mi-au dat procentele
print(f"Procentul persoanelor singure care au supravietuit din numarul total de persoane singure: {procent_S_pers_fara_rude:.2f}")
print(f"Procentul persoanelor cu rude pe vas care au supravietuit din numarul total de persoane cu rude: {procent_S_pers_cu_rude:.2f}")



#iau primele 100 de persoane
informatii_100 = informatii.head(100)

#creez graficului
sns.catplot(
    data = informatii_100, 
    x = 'Pclass', #axa x reprezinta clasa pasagerilor
    y = 'Fare', #axa y reprezinta costul biletelor
    hue = 'Survived', #iau valorile din coloana Survived
    kind = 'swarm',
    height = 5, 
    aspect = 2, 
    palette = {0: 'red', 1: 'green'}, #am customizat paleta de culori
    s = 5  #dimensiunea punctelor
)

#pun titlurile si etichetele
graf.subplots_adjust(top = 0.9)
graf.suptitle('Relatia dintre pretul platit, clasa si supravietuire pentru primele 100 de persoane')
graf.xlabel('Clasa pasagerului')
graf.ylabel('Pretul biletului')

#salvez
graf.savefig('./fare_class_survival_relationship_2.png')
graf.close()  #inchid
