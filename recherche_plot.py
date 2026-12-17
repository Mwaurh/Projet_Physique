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

global_min = min(wavelength)
global_max = max(wavelength)

def filtrer_intervalle(w_inf, w_sup):
    """Renvoie les points (X, Y) compris dans [w_inf, w_sup]."""
    xs, ys = [], []
    for w, val_int in zip(wavelength, intensite):
        if w_inf <= w <= w_sup:
            xs.append(w)
            ys.append(val_int)
    return xs, ys


X, Y = filtrer_intervalle(w_min, w_max)

if len(X) == 0:
    print(f"Aucune mesure trouvée entre {w_min} et {w_max} nm.")
    sys.exit(0)

# Bornes initiales ramenées aux limites du spectre pour le RangeSlider
init_min = max(w_min, global_min)
init_max = min(w_max, global_max)

### Création de la figure (marge en bas pour les widgets)
fig, ax = plt.subplots(figsize=(10, 6))
fig.subplots_adjust(bottom=0.24, top=0.92, left=0.10, right=0.96)

# Courbe principale
(line,) = ax.plot(
	X, Y,
	color="#1f77b4",
	linewidth=1.2,
	marker=".",
	markersize=3,
	markerfacecolor="r",
	label="Spectre",
)

# Référence vers l'aire sous la courbe pour la remplacer lors des mises à jour
state = {"fill": None}

# Éléments de mise en évidence (pic max + ligne de moyenne)
peak_scatter = ax.scatter([], [], color="red", zorder=5, s=40)
peak_annot = ax.annotate(
	"",
	xy=(0, 0),
	xytext=(12, 8),
	textcoords="offset points",
	arrowprops=dict(arrowstyle="->", color="red"),
	fontsize=9,
	color="red",
)
mean_line = ax.axhline(0, color="orange", linestyle="--", linewidth=1)

# Encadré fixe pour les statistiques (en haut à gauche)
stats_text = ax.text(
	0.02, 0.96, "",
	transform=ax.transAxes,
	verticalalignment="top",
	bbox=dict(boxstyle="round", facecolor="white", alpha=0.85, edgecolor="gray"),
	fontsize=9,
)

ax.set_xlabel("Longueur d'onde (nm)")
ax.set_ylabel("Intensité (coups)")
ax.grid(True)

# Infobulle interactive attachée uniquement à la courbe
cursor = mplcursors.cursor(line, hover=True)


def mettre_a_jour_graphe(w_inf, w_sup):
	xs, ys = filtrer_intervalle(w_inf, w_sup)

	# Retire d'éventuelles infobulles actives avant de changer les points
	for sel in list(cursor.selections):
		cursor.remove_selection(sel)

	if state["fill"] is not None:
		state["fill"].remove()
		state["fill"] = None

	ax.set_title(f"Intensité en fonction de la longueur d'onde sur [{w_inf:.2f} - {w_sup:.2f}] nm")

	if len(xs) == 0:
		line.set_data([], [])
		peak_scatter.set_visible(False)
		peak_annot.set_visible(False)
		mean_line.set_visible(False)
		stats_text.set_text("nb_valeur = 0\nAucune mesure dans cet intervalle")
		leg = ax.get_legend()
		if leg is not None:
			leg.set_visible(False)
		fig.canvas.draw_idle()
		return

	nb_val = len(xs)
	min_val = min(ys)
	max_val = max(ys)
	moy_val = sum(ys) / nb_val
	w_pic = xs[ys.index(max_val)]
	x_min_plot = min(xs)
	x_max_plot = max(xs)

# Courbe et remplissage léger sous la courbe
	line.set_data(xs, ys)
	state["fill"] = ax.fill_between(xs, ys, color="#1f77b4", alpha=0.1)

# Pic maximum et annotation orientée vers l'intérieur du graphique
	peak_scatter.set_offsets([[w_pic, max_val]])
	peak_scatter.set_label(f"Pic max : {max_val:.1f} à {w_pic:.2f} nm")
	peak_scatter.set_visible(True)

	a_droite = w_pic > (x_min_plot + x_max_plot) / 2
	peak_annot.xy = (w_pic, max_val)
	peak_annot.set_position((-12 if a_droite else 12, 8))
	peak_annot.set_ha("right" if a_droite else "left")
	peak_annot.set_text(f"{w_pic:.2f} nm\n({max_val:.1f})")
	peak_annot.set_visible(True)

# Ligne horizontale de moyenne
	mean_line.set_ydata([moy_val, moy_val])
	mean_line.set_label(f"Moyenne : {moy_val:.2f}")
	mean_line.set_visible(True)

# Mise à jour de l'encadré de statistiques
	stats_text.set_text(
		f"nb_valeur = {nb_val}\n"
		f"min = {min_val:.2f}\n"
		f"max = {max_val:.2f}\n"
		f"moy = {moy_val:.2f}"
	)

# Ajustement des axes avec marges pour ne rien couper
	marge_x = (x_max_plot - x_min_plot) * 0.03 or 0.5
	marge_y_bas = (max_val - min_val) * 0.08 or 1.0
	marge_y_haut = (max_val - min_val) * 0.18 or 2.0
	ax.set_xlim(x_min_plot - marge_x, x_max_plot + marge_x)
	ax.set_ylim(min_val - marge_y_bas, max_val + marge_y_haut)

	ax.legend(loc="upper right")
	fig.canvas.draw_idle()


# Affichage initial
mettre_a_jour_graphe(init_min, init_max)

### Widgets interactifs : RangeSlider + bouton Réinitialiser
ax_slider = fig.add_axes([0.16, 0.11, 0.60, 0.03])
slider = RangeSlider(
	ax_slider,
	"Intervalle (nm)",
	global_min,
	global_max,
	valinit=(init_min, init_max),
)
slider.on_changed(lambda val: mettre_a_jour_graphe(val[0], val[1]))

ax_reset = fig.add_axes([0.44, 0.03, 0.14, 0.05])
btn_reset = Button(ax_reset, "Réinitialiser")
btn_reset.on_clicked(lambda event: slider.reset())

plt.show()

