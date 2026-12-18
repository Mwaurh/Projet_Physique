#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys
import matplotlib.pyplot as plt
from matplotlib.widgets import RangeSlider, Button, CheckButtons
import mplcursors
from intensite import read_data

### Récupération des données
data = sys.argv[1]
wavelength, intensite = read_data(data)

### Demande de l'intervalle à l'utilisateur
try :
	w_min = float(input("Rentrez la longueur d'onde minimale (en nm) : ").replace(",","."))
	w_max = float(input("Rentrez la longueur d'onde maximale (en nm) : ").replace(",","."))
except ValueError:
	print("Erreur : veuillez entrer des nombres valides pour les longueurs d'onde.")
	sys.exit(1)

if w_min > w_max :
	print("Erreur : la longueur d'onde minimale doit être inférieur à la longueur d'onde maximale ")
	sys.exit(1)

### Sélection de l'intervalle en utilisant l'index
X = []
Y = []
for w, i in zip(wavelength, intensite):
	if w_min <= w <= w_max :
		X.append(w)
		Y.append(i)

### Si aucune valeur dans l'intervalle choisi on arrête le script
if len(X) == 0 :
	print(f"Aucune mesure trouvée entre {w_min} et {w_max}")
	sys.exit(0)

### Affichage et personnalisation du graphe
nb_val = len(X)
min_val = min(Y)
max_val = max(Y)
moy_val = sum(Y)/nb_val

fig, ax = plt.subplots()
legend_stats = (
	f"nb_valeur={nb_val}\n"
	f"min={min_val:.2f}\n"
	f"max={max_val:.2f}\n"
	f"moy={moy_val:.2f}"
)
ax.plot(X,Y,marker='.',markerfacecolor='r')
ax.set_xlabel("Longueur d'onde (nm)")
ax.set_ylabel("Intensité (coups)")
ax.set_title(f"Intensité en fonction de la Longueur d'onde sur [{w_min}-{w_max}](nm)")
ax.grid(True)
ax.legend(labels=[legend_stats], loc="best")
mplcursors.cursor(ax, hover=True)
plt.show()
