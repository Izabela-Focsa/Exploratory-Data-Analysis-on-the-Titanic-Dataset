import pandas as pd
import matplotlib.pyplot as graf

informatii = pd.read_csv('train.csv')

#extrag coloanele numerice
coloane_numerice = informatii.select_dtypes(include = ['float64', 'int64']).columns

# Generarea histogramelor pentru fiecare coloană numerică
for coloana in coloane_numerice:
    graf.figure(figsize = (10, 10))
    graf.hist(informatii[coloana].dropna(), bins = 100, edgecolor = 'black')
    graf.title(f'Histograma pentru {coloana}', fontsize = 15)
    graf.xlabel(coloana, fontsize = 15)
    graf.ylabel('Frecventa', fontsize = 15)
    graf.grid(True)
    graf.savefig(f'./histograma_{coloana}.png')
    graf.close()
