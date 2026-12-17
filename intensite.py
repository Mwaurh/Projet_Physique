#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os, sys
import matplotlib.pyplot as plt
import mplcursors

### Définition pour la récupération et l'affichage des donnnées
def read_data(filepath):
	wavelength = []
	intensite = []
	with open(filepath, "r", encoding="utf-8", errors="replace") as file :
		for ligne in file:
			elements = ligne.strip().split()
			if len(elements) < 2:
				continue
			try:
				value_w = float(elements[0].replace(",", "."))
				value_int = float(elements[1].replace(",", "."))
			except ValueError:
				continue
			if value_w != value_w or value_int != value_int or abs(value_w) == float("inf") or abs(value_int) == float("inf"):
				continue
			wavelength.append(value_w)
			intensite.append(value_int)
	return wavelength, intensite

if __name__ == "__main__":

### Récupération des paramètres d'entrée
	data = sys.argv[1]
	step = float(sys.argv[2])
	file_name = f"Données_Pas_{step}.txt"

### Appel de read_data pour récupérer les données du fichier.txt
	wavelength, intensite = read_data(data)
	if len(wavelength) == 0 :
		print(f"Erreur : aucune donnée valide trouvée dans {data}")
		sys.exit(1)

### Création d'un fichier txt pour stocker les données
	with open(file_name,'w', encoding="utf-8") as newFILE:
		newFILE.write(f"##Ce fichier stocke les valeurs du spectre de photoluminescence triées par pas de {step}(nm)\n")

### Affichage des valeurs min max moy sur l'ensemble des données + plot
	nb_global = len(intensite)
	min_global = min(intensite)
	max_global = max(intensite)
	moy_global= sum(intensite)/nb_global

	with open(file_name, 'a', encoding="utf-8") as newFILE :
		newFILE.write("## fenêtre ; nb_valeur ; min ; max ; moy\n")
		newFILE.write(f"ensemble des données ; {nb_global} ; {min_global:.2f} ; {max_global:.2f} ; {moy_global:.2f}\n")

	fig, ax = plt.subplots()
	legend_stats = (
		f"nb_valeur={nb_global} \n"
		f"min={min_global:.2f} \n"
		f"max={max_global:.2f} \n"
		f"moy={moy_global:.2f}"
	)
	ax.plot(wavelength,intensite,marker='.',markerfacecolor='r')
	ax.set_xlabel("Longueur d'onde (nm)")
	ax.set_ylabel("Intensite (coups)")
	ax.set_title("Intensité en fonction de la longueur d'onde")
	ax.grid(True)
	ax.legend(labels=[legend_stats], loc="best")
	mplcursors.cursor(ax, hover=True)

### Création des fenêtres pour les longueurs d'onde par pas
	window = {}
	min_w = min(wavelength)
	max_w = max(wavelength)

	borne_debut = int(min_w//step)*step
	borne_fin = int(-(-max_w//step))*step
	nb_fenetres = int(round((borne_fin - borne_debut) / step))

	cles = []
	valeurs = []
	for i in range(nb_fenetres):
		b_inf = round(borne_debut + i * step, 6)
		b_sup = round(borne_debut + (i + 1) * step, 6)
		cles.append((b_inf, b_sup))
		valeurs.append([])

	for value_w, value_int in zip(wavelength, intensite):
		idx = int((value_w - borne_debut) // step)
		if 0 <= idx < nb_fenetres:
			valeurs[idx].append(value_int)
		elif idx == nb_fenetres and value_w == borne_fin:
			valeurs[-1].append(value_int)

	window = dict(zip(cles, valeurs))

### Renvoie de différentes valeurs pour chaque fenêtres 
	ligne_window = []
	for liste_w, liste_int in window.items():
		liste_int.sort()
		nb_val = len(liste_int)
		if nb_val == 0:
			Min = 0
			Max = 0
			Moy = 0
		else :
			Min = min(liste_int)
			Max = max(liste_int)
			Moy = sum(liste_int) / nb_val
		ligne_window.append(f"{liste_w} ; {nb_val} ; {Min} ; {Max} ; {Moy:.2f}\n")

	with open(file_name, "a", encoding="utf-8") as newFILE:
		newFILE.writelines(ligne_window)

	print(f"Données enregistrées dans {file_name}")

### Signale à main.sh que tout a réussi avant de bloquer sur l'affichage
	if len(sys.argv) >= 4:
		with open(sys.argv[3], "w", encoding="utf-8") as f:
			f.write("ok")
	plt.show()
