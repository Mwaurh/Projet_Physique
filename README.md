# Projet Physique : Analyse d'un spectre de photoluminescence

Projet réalisé dans le cadre de l'UE **HAI7241** (session 20262027) autour de l'analyse et de la visualisation d'un spectre de photoluminescence (émission de puits quantiques de GaAs dans AlGaAs, avec un pic principal autour de 800-805 nm).

## Structure du projet

- `main.sh` : point d'entrée Bash qui valide les arguments, définit le pas par défaut (`10` nm) et enchaîne l'exécution des scripts Python.
- `intensite.py` : parcourt le spectre, regroupe les intensités par fenêtres de longueur d'onde dans un dictionnaire, calcule les statistiques globales par fenêtre, exporte un fichier récapitulatif et affiche le spectre global.
- `recherche_plot.py` : filtre un intervalle `[w_min, w_max]` saisi par l'utilisateur et affiche le spectre sur l'intervalle avec les statistiques correspondantes.
- `Spectre_Photoluminescence.txt` : exemple de fichier d'entré attendu.

## Prérequis

- **Bash**
- **Python 3**
- Bibliothèques Python : `matplotlib` et `mplcursors`

```bash
pip install matplotlib mplcursors
```
Les 3 scripts doivent être téléchargés dans le même dossier.

## Format d'entrée

Le fichier d'entrée attendu doit contenir deux colonnes : **longueur d'onde en nm** et **intensité en coups** (l'en-tête est ignoré, virgule ou point acceptés pour les nombres décimaux, valeurs NaN/inf ignorées).

**Attention** : Le fichier doit être dans le même dossier que les scripts. 

## Gestion des erreurs 

`main.sh` vérifie l'existence du fichier dans le dossier courant, refuse un pas négatif ou nul et stoppe l'exécution si une erreur survient.

## Utilisation

Pour commencer, assurez-vous de bien vous déplacer dans le terminal dans le dossier avec tous les scripts.
Ajouter la permission d'exécuter le fichier (une seule fois) :

```bash
chmod +x main.sh
```

Lancer le programme avec le nom du fichier + pas optionnel.
Si aucun pas n'est donné, par défaut il est fixé à 10 nm. 
Le pas doit être un nombre strictement positif et peut être décimal.

```bash
./main.sh <fichier.txt> [pas]
```

Exemples :

```bash
./main.sh Spectre_photoluminescence.txt 5
./main.sh Spectre_photoluminescence.txt 2,5
```

Pendant l'exécution de `recherche_plot.py`, renseignez les bornes de longueur d'onde souhaitées dans le terminal pour regarder des valeurs plus précisément (exemple: `780` puis `820`).
Le programme `main.sh` se termine une fois que les deux fenêtres de graphes sont fermées.
 
## Format des sorties

`intensite.py` génère un fichier texte nommé `Données_Pas_<pas>.txt` contenant :
- un en-tête rappelant le pas utilisé ;
- pour chaque fenêtre `(borne_inf, borne_sup)` : le nombre de mesures, le minimum, le maximum et la moyenne.
Ce fichier peut être consulté dès qu'il a fini d'enregistrer les données (il sera indiqué dans le terminal : "Données enregistrées dans Données_Pas_<pas>.txt"). Il se trouvera dans le dossier courant. 

## Visualisation

`intensite.py` génère un graphe de l'intensité en fonction de la longueur d'onde sur l'ensemble des valeurs données pour avoir une vue globale.

`recherche_plot.py` génère un graphe de l'intensité en fonction de la longueur d'onde sur l'intervalle de valeurs renseigné pour avoir une vue zoomée.
Une infobulle au survol est présente sur les deux graphes pour avoir les coordonnées de chaque point.

## Crédits

- Encadrante : Anna-Sophie Fiston-Lavier
- Encadrant : Pierre Pompidor
