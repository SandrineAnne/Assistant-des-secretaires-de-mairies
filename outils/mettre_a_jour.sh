#!/bin/bash
# Refait toutes les fiches, puis les remplace seulement si les contrôles passent.
# Usage, depuis la racine du dépôt : bash outils/mettre_a_jour.sh DOSSIER_DE_TRAVAIL
set -euo pipefail
S=$1; N="$S/../fiches-neuves"; rm -rf "$N"; mkdir -p "$S" "$N"
cp -r donnees/complements "$N/"
python3 outils/telecharger_sources.py "$S"
python3 outils/construire_fiches.py "$S" "$N" "$(TZ=Europe/Paris date +%F)"
python3 outils/positions_carte.py "$S" "$N"
python3 outils/controler.py donnees "$N" "$N/BILAN.md"
# le mode d'emploi complet doit encore se fabriquer pour quelques communes
for f in communes intercommunalites index.json points.json BILAN.md; do rm -rf "donnees/$f"; mv "$N/$f" donnees/; done
python3 outils/personnaliser.py --communes 45035,75056,97411,2A004,48095 --sortie "$S/essai"
! grep -rl 'NON REMPLI' "$S/essai" --include='*.md'
