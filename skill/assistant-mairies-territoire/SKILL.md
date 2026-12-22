---
name: assistant-mairies-territoire
description: Reproduit l'assistant IA des secrétaires de mairie pour un territoire. Prépare un essai avec trois mairies, fabrique les instructions personnalisées de toutes les communes, ou crée la page web complète au nom de la structure (communes, services, contacts, couleur, logo). Utiliser quand une OPSN, un département, une intercommunalité, un centre de gestion ou une association de maires veut tester, reprendre, adapter ou mettre à jour l'assistant des mairies.
---

# Reproduire l'assistant des mairies pour un territoire

Tout vient du dépôt public du Conseil départemental du Loiret : https://github.com/SandrineAnne/Assistant-des-secretaires-de-mairies (Licence Ouverte 2.0). Les outils de `scripts/` n'ont besoin que de Python et téléchargent ce qui leur manque. Ne jamais compléter une donnée absente de mémoire.

Parler simplement : la personne n'est pas forcément informaticienne. Lancer les commandes à sa place, montrer les résultats, pas les coulisses.

## Quel parcours ?

| La personne veut… | Parcours |
|---|---|
| savoir si ça vaut le coup | A. Essayer |
| donner un fichier à chaque commune | B. Équiper |
| sa propre page, à son nom | C. Reproduire |

Si ce n'est pas clair, le demander en une question. Une structure qui découvre l'outil commence par A.

**Dans tous les cas : informations publiques seulement.** Des adresses et des numéros de service. Si un fichier contient des noms, des adresses personnelles, un RIB ou une situation individuelle, s'arrêter, le dire sans recopier, et demander une version nettoyée.

## A. Essayer

Lire `ESSAYER.md` dans le dépôt et l'adapter : proposer trois types de communes du territoire, donner le lien direct de chacune (`https://sandrineanne.github.io/Assistant-des-secretaires-de-mairies/#CODE_INSEE`) et la grille des dix questions en tableau à remplir. Trouver les codes avec `personnaliser.py --chercher`.

Ne pas promettre de résultat : la version 3 est récente et doit encore être éprouvée sur le terrain.

## B. Équiper

**Demander en une fois :** le territoire (et une limite de population ?) ; les services à ajouter (ce qu'ils font, gratuit ou non, comment les joindre) ; ce que l'on sait déjà des communes, facultatif.

```bash
python3 scripts/personnaliser.py --chercher "nom"
python3 scripts/personnaliser.py --departement 45 --population-max 10000 --sortie loiret
python3 scripts/personnaliser.py --interco 244500427 --complement services.md --sortie cc-des-loges
python3 scripts/personnaliser.py --communes 45035,45082 --complement services.md --infos infos.csv --sortie essai
```

- `--interco` donne l'intercommunalité **et** ses communes. `--sans-interco` garde seulement les communes.
- `--communes` attend des codes **Insee**, pas des codes postaux. Faire confirmer les homonymes.
- `--complement` : une ligne par service, `- Nom (ce qu'il fait, gratuit ou non) : téléphone, adresse de service`.
- `--infos` : CSV séparé par des points-virgules. Colonne `code_insee`, puis au choix `permis`, `actes`, `publicite`, `panneaupocket`, `dpd`, `cimetiere`, `corrections`.

**Contrôler :** le nombre de fichiers ; trois communes ouvertes (la plus petite, la plus grande, un cas particulier) avec le bon nom, les bons contacts et « RAPPEL FINAL » à la fin ; aucun `NON REMPLI` ; la longueur du plus long texte dans `liste.csv`, à essayer dans Vibe car la limite n'est pas documentée.

**Livrer** l'archive, le nombre de fichiers, la date des données et ce qui reste à vérifier.

## C. Reproduire la page

### 1. Demander en une fois
1. Le nom de la structure, et le nom du territoire à afficher (« Le Finistère »).
2. Le périmètre : départements, intercommunalités ou communes.
3. Les services et contacts, comme en B, et une phrase d'aide.
4. La couleur (`ocre`, `vert`, `brique`, `ardoise`, `bleu`, `bordeaux`) et, si elle en a un, le fichier du logo.

Ne demander l'adresse de la page que si elle est déjà connue. Ne pas inventer un contact manquant : laisser la liste vide et le dire.

### 2. Fabriquer
```bash
python3 scripts/creer_page.py --modele          # écrit reglages.json
python3 scripts/creer_page.py reglages.json --sortie page-de-la-structure
```
Remplir `reglages.json` à la place de la personne. L'outil refuse les codes inconnus et signale les numéros de portable et les adresses nominatives : traiter chaque ligne « À regarder ».

`source` : garder `commun` (fiches lues sur la page du commun, toujours à jour). Choisir `ici` si la structure veut être autonome ou si son réseau bloque GitHub : il faudra relancer l'outil deux fois par an.

### 3. Regarder avant de montrer
Servir le dossier (`python3 -m http.server`, un double-clic ne suffit pas), puis vérifier, si possible avec un navigateur et des captures :
- l'accueil : nom, couleur, nombre de communes, sur ordinateur et sur téléphone ;
- une commune du territoire s'ouvre, une commune d'ailleurs est introuvable ;
- « Copier le mode d'emploi » : le texte contient la commune, les services de la structure, et finit par « RAPPEL FINAL » ;
- « Besoin d'un coup de main ? » montre les bons contacts.

Montrer une capture et faire valider **avant** toute mise en ligne.

### 4. Mettre en ligne
C'est la structure qui publie, avec son compte. Ce sont de simples fichiers : un dossier sur son site en https, ou un dépôt GitHub public (**Settings > Pages > branche main**). Une fois l'adresse connue, l'écrire dans `page` et relancer : l'outil crée `liens-des-communes.csv`, un lien direct par commune, pratique pour un envoi aux mairies.

### 5. Façades du territoire (facultatif)
Sans photo, l'accueil dessine la carte des communes : c'est déjà beau. Pour des façades, avec l'accord de la personne :
1. Chercher 5 à 7 photos de mairies de tailles variées, prises de face, sous licence permettant la modification (Wikimedia Commons, ou photos de la structure). Écarter affiches électorales, personnes reconnaissables, plaques d'immatriculation, arbre devant.
2. Regarder la photo, relever le contour en pourcentages, puis :
   `python3 scripts/facade.py photo.jpg --contour "14,81 14,46 48,14 86,46 86,81" --porte 23 --sortie mairie.webp`
3. Regarder le résultat agrandi. Ajouter des points jusqu'à ce que le toit soit net.
4. Recopier la ligne affichée dans `mairies`, avec l'auteur, la licence et le lien.

Pas d'image fabriquée par une IA : de vraies mairies, ou rien.

## Adapter le fond

- Pour changer une règle donnée à l'assistant, partir d'une copie du dépôt : modifier `Instructions_commune_V3.md`, relancer `outils/gabarits.py`, puis utiliser `"source": "ici"`. Garder les repères entre crochets (`FICHE NON REMPLIE`, `INTERLOCUTEURS NON REMPLIS`), le titre `COMPLÉMENTS À REMPLIR` et toute la partie sur les données personnelles.
- Tout ajout juridique se vérifie sur Légifrance, avec la date.
- La vidéo et l'affichette se réutilisent telles quelles. Les mairies filmées sont dans le Loiret : le dire.

## Finir

Dire ce qui a été fait, ce qui reste à vérifier et par qui : « qui fait quoi » par un connaisseur du territoire, l'essai avec trois mairies, le délégué à la protection des données. Rappeler que l'assistant peut se tromper et que le maire relit et signe.

Garder la mention de source en bas de page. Proposer, sans insister, de signaler les corrections utiles à tous dans les Issues du dépôt.

## Mettre à jour

Avec `commun`, rien à faire. Avec `ici` ou pour le parcours B, relancer la même commande deux fois par an, avec les mêmes réglages. Les mairies utilisent ensuite « Déjà installé ? » sur la page : leurs réponses sont gardées.
