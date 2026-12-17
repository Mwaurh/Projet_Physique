#!/usr/bin/env bash

# Vérification des arguments
if [ "$#" -lt 1 ];
then
	echo "Veuillez tapez : $0 <fichier> [pas]"
	exit 1
fi

if [ -z "${2:-}" ];
then
	PAS=10
else
	VALUE_PAS="${2//,/.}"
	if awk -v n="$VALUE_PAS" 'BEGIN { exit !(n ~ /^[0-9]+([.][0-9]+)?$/ && (n + 0) > 0) }';
	then
		PAS="$VALUE_PAS"
		echo "Valeur de pas valide : $PAS"
	else
		echo " Erreur : '$2' doit être un nombre positif." >&2
		exit 1
	fi
fi

FILE="$1"
if [ ! -f "$FILE" ];
then
	echo "Erreur : fichier $FILE introuvable"
	exit 1
fi

# Appeler les scripts python
TMPDIR_SYNC=$(mktemp -d)
READY="$TMPDIR_SYNC/ready"
trap 'rm -rf "$TMPDIR_SYNC"' EXIT

python3 intensite.py "$FILE" "$PAS" "$READY" &
PID=$!

# Attend soit la fin du calcul (fichier READY créé), soit un crash/arrêt du script
while [ ! -f "$READY" ] && kill -0 "$PID" 2>/dev/null; do
    sleep 0.2
done

if [ ! -f "$READY" ]; then
    wait "$PID"
    echo "Erreur : intensite.py a échoué, arrêt du script." >&2
    exit 1
fi

python3 recherche_plot.py "$FILE"

