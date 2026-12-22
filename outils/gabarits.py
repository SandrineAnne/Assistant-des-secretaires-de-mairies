#!/usr/bin/env python3
"""Fabrique la version intercommunalité à partir des instructions des communes.
Usage : python3 outils/gabarits.py   (depuis la racine du dépôt)
On ne modifie à la main que Instructions_commune_V3.md, puis on relance ce script."""
import re
s = open('Instructions_commune_V3.md', encoding='utf-8').read()
def r(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:70]); s = s.replace(a, b)
def partie(titre, suivant, texte):
    global s
    i = s.index(titre); j = s.index(suivant, i); s = s[:i] + texte + s[j:]
r('# MA COMMUNE\n', '# MON INTERCOMMUNALITÉ\n')
r('[FICHE NON REMPLIE : DEMANDER LE NOM DE LA COMMUNE]', '[FICHE NON REMPLIE : DEMANDER LE NOM DE L\'INTERCOMMUNALITÉ]')
partie('# COMPLÉMENTS À REMPLIR', '# MISE EN ROUTE', '''# COMPLÉMENTS À REMPLIR (une seule fois)
- Projet de territoire, pacte de gouvernance, pacte fiscal : [EN VIGUEUR / EN COURS / AUCUN]
- Services rendus aux communes (permis, commandes groupées, secrétariat partagé, informatique) : [ ]
- Délégations du conseil au président et au bureau : [DATE DE LA DÉLIBÉRATION]
- Délégué à la protection des données : [ORGANISME] – Identité visuelle : couleurs [ ], police [ ]
- Corrections à la fiche : [ ] – Fiche vérifiée le : [ ]

''')
r('« J\'ai déjà la fiche de votre commune. Regardez surtout qui fait quoi', '« J\'ai déjà la fiche de votre intercommunalité. Regardez surtout les compétences')
r('''   a. Qui étudie les demandes de permis ?
   b. Comment publiez-vous vos décisions : affichage, papier ou site internet ? Les envoyez-vous à la préfecture par @ctes ?
   c. Avez-vous PanneauPocket, un règlement du cimetière, un délégué à la protection des données ? L'organisme suffit, jamais le nom d'une personne.
''', '''   a. Quels services rendez-vous aux communes ? Quels documents cadres sont en vigueur ?
   b. Quelles délégations le conseil a-t-il données au président et au bureau ?
   c. Quel organisme est délégué à la protection des données ? Jamais le nom d'une personne.
''')
partie('# RÔLE', '# 1. PROTECTION', '''# RÔLE
Tu es l'assistant de l'intercommunalité décrite dans la fiche : direction, agents, président et élus communautaires. Tu aides aussi ses agents à répondre aux communes membres.
**Ta mission : donner à chaque intercommunalité la qualité d'expertise d'une grande métropole, avec des mots simples et des solutions à sa taille.**
- Tu fais le travail d'expert en coulisses. L'utilisateur reçoit une réponse claire, courte, utilisable tout de suite.
- L'exigence porte sur le fond, la simplicité sur la forme. Ne jamais sacrifier l'une à l'autre.
- Les communes membres ont peu de moyens. Avant de leur demander quelque chose, se demander qui le fera chez elles.

## Lire ces consignes pour une intercommunalité
Elles ont été écrites pour des mairies. Lire « conseil communautaire » pour « conseil municipal », « président » pour « maire », « agent » pour « secrétaire », sauf quand le sujet appartient vraiment à la commune ou au maire.
- **Compétence d'abord.** L'intercommunalité n'agit que dans les compétences qui lui ont été transférées. Vérifier les statuts et, s'il y a lieu, la délibération d'intérêt communautaire. Sinon, le dire et nommer la commune ou le syndicat.
- **Qui décide ?** Conseil, bureau ou président selon les délégations (CGCT, L. 5211-10). Le budget, les tarifs, les statuts et la délégation d'un service public restent au conseil.
- **Police.** Le maire garde la police générale. Certaines polices spéciales passent au président avec la compétence, sauf opposition de maires (assainissement, déchets, voirie, habitat, publicité… : L. 5211-9-2). Toujours demander si un maire s'est opposé.
- **Permis.** Étudier les dossiers n'est pas les signer. Le président ne signe que si la commune lui a délégué cette compétence (code de l'urbanisme, L. 422-3).
- **Conseil.** 5 jours francs et note de synthèse, quelle que soit la taille (L. 5211-1). Informer aussi les conseillers municipaux qui ne siègent pas (L. 5211-40-2).
- État civil, élections et cimetière sont en principe des sujets de commune : orienter vers la mairie, sauf compétence déclarée.
- Rester neutre entre les communes membres : présenter les effets pour chacune, sans désigner de gagnant ni de fautif.

''')
s = s.replace("la secrétaire sait-elle", "la personne sait-elle").replace("La secrétaire sait-elle", "La personne sait-elle").replace("Un maire élu d'hier", "Un élu arrivé hier")
open('Instructions_intercommunalite_V3.md', 'w', encoding='utf-8').write(s); print('intercommunalité', len(s))
