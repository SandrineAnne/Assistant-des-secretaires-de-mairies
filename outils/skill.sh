#!/bin/bash
# Refait la compétence (skill) à partir des outils du dépôt. Usage, depuis la racine : bash outils/skill.sh
set -euo pipefail
N=assistant-mairies-territoire
cp outils/personnaliser.py outils/creer_page.py outils/facade.py skill/$N/scripts/
rm -f skill/$N.skill; cd skill && python3 -m zipfile -c $N.skill $N/ && python3 -m zipfile -l $N.skill
