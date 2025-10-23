import pandas as pd
import matplotlib.pyplot as graf

# citire date
informatii = pd.read_csv('train_task5.csv')

# filtram doar barbatii si inregistrarile valide
df_m = informatii[
    (informatii['Sex'] == 'male')
    & informatii['Survived'].notna()
    & informatii['Categoria de varsta'].notna()
].copy()

# ne asiguram ca "Categoria de varsta" este int si ordonata 1..4
cat_order = [1, 2, 3, 4]
df_m['Categoria de varsta'] = pd.Categorical(
    df_m['Categoria de varsta'].astype(int),
    categories=cat_order,
    ordered=True
)

# tabel cu numar de decedati(0)/supravietuitori(1) pe categorie
tab = pd.crosstab(df_m['Categoria de varsta'], df_m['Survived']).reindex(index=cat_order, columns=[0, 1], fill_value=0)

# extragem numerotarile exact ca variabilele tale
nr_c1_S = int(tab.loc[1, 1]) if 1 in tab.index else 0
nr_c2_S = int(tab.loc[2, 1]) if 2 in tab.index else 0
nr_c3_S = int(tab.loc[3, 1]) if 3 in tab.index else 0
nr_c4_S = int(tab.loc[4, 1]) if 4 in tab.index else 0

nr_c1_D = int(tab.loc[1, 0]) if 1 in tab.index else 0
nr_c2_D = int(tab.loc[2, 0]) if 2 in tab.index else 0
nr_c3_D = int(tab.loc[3, 0]) if 3 in tab.index else 0
nr_c4_D = int(tab.loc[4, 0]) if 4 in tab.index else 0

# afisez cati barbati din fiecare categorie au supravietuit (exact aceleasi mesaje)
print("Numarul barbatilor din categoria 1 de varsta care au supravietuit este:", nr_c1_S)
print("Numarul barbatilor din categoria 2 de varsta care au supravietuit este:", nr_c2_S)
print("Numarul barbatilor din categoria 3 de varsta care au supravietuit este:", nr_c3_S)
print("Numarul barbatilor din categoria 4 de varsta care au supravietuit este:", nr_c4_S)

print()

# calculez procentul barbatilor care au supravietuit din fiecare categorie (exact ca la tine)
rate_supravietuire_c1 = (nr_c1_S / (nr_c1_S + nr_c1_D) * 100) if (nr_c1_S + nr_c1_D) > 0 else 0
rate_supravietuire_c2 = (nr_c2_S / (nr_c2_S + nr_c2_D) * 100) if (nr_c2_S + nr_c2_D) > 0 else 0
rate_supravietuire_c3 = (nr_c3_S / (nr_c3_S + nr_c3_D) * 100) if (nr_c3_S + nr_c3_D) > 0 else 0
rate_supravietuire_c4 = (nr_c4_S / (nr_c4_S + nr_c4_D) * 100) if (nr_c4_S + nr_c4_D) > 0 else 0

print(f"Procentul barbatilor din categoria 1 de varsta care au supravietuit este: {rate_supravietuire_c1:.2f}")
print(f"Procentul barbatilor din categoria 2 de varsta care au supravietuit este: {rate_supravietuire_c2:.2f}")
print(f"Procentul barbatilor din categoria 3 de varsta care au supravietuit este: {rate_supravietuire_c3:.2f}")
print(f"Procentul barbatilor din categoria 4 de varsta care au supravietuit este: {rate_supravietuire_c4:.2f}")

# creez lista cu procentele si etichetele exact ca in varianta ta
rate_supravietuire = [rate_supravietuire_c1, rate_supravietuire_c2, rate_supravietuire_c3, rate_supravietuire_c4]
categorii = ['0-20', '21-40', '41-60', '61+']

# creez graficul (aceleasi setari: figsize, culoare, fontsize, titlu, fisier)
graf.figure(figsize=(10, 10))
graf.bar(categorii, rate_supravietuire, color='red')
graf.xlabel('Categorie de varsta', fontsize=15)
graf.ylabel('Rata de supravietuire', fontsize=15)
graf.title('Rata de supravietuire pentru barbati in functie de varsta', fontsize=20)

graf.savefig('./male_survival_by_age.png')
# graf.show()
