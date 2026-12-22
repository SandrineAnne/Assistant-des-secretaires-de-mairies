# Reprendre l'assistant pour votre territoire

Pour une OPSN, un département, une intercommunalité, un centre de gestion ou une association de maires. **Tout est réutilisable, gratuitement, à votre nom.**

![Exemple d'une page au nom d'une structure du Finistère : la recherche d'une commune et la carte de ses 277 communes](images/etapes/page-territoire.jpg)

## Trois façons de l'utiliser

| | Vous obtenez | Il vous faut |
|:---:|---|---|
| **1. [Essayer](#1-essayer)** | Un avis solide avant de vous engager | Trois mairies volontaires |
| **2. [Équiper](#2-équiper-vos-communes)** | Un fichier par commune, prêt à coller, avec vos services | Dix minutes |
| **3. [Reproduire](#3-votre-propre-page)** | Votre page, à votre nom, limitée à vos communes | Une demi-journée, relecture comprise |

**Deux outils au choix pour les étapes 2 et 3 :**

- **Avec une IA** qui accepte les compétences (« skills »), comme Claude. Ajoutez [`assistant-mairies-territoire.skill`](skill/assistant-mairies-territoire.skill), puis écrivez : « Reproduis l'assistant des mairies pour [votre territoire]. » Elle pose les questions, fabrique, contrôle et vous guide. Elle doit pouvoir exécuter un programme et joindre GitHub.
- **Sans IA**, avec un petit programme. Téléchargez ce dépôt (bouton **Code**, puis **Download ZIP**) et ouvrez un terminal dans le dossier. Il faut Python 3.8 ou plus récent, rien d'autre.

## 1. Essayer

[Trois mairies, deux semaines, dix questions](ESSAYER.md) : la liste des questions, ce qu'une bonne réponse doit contenir, et quand s'arrêter. Pour cela, [la page nationale](https://sandrineanne.github.io/Assistant-des-secretaires-de-mairies/) suffit.

## 2. Équiper vos communes

```bash
python3 outils/personnaliser.py --departement 29 --complement mes-services.md --sortie finistere
```

| Pour… | Écrivez |
|---|---|
| trouver un code | `--chercher "Boiscommun"` |
| une intercommunalité et ses communes | `--interco 244500427` |
| une liste de communes (codes Insee) | `--communes 45035,45082` |
| laisser de côté les grandes villes | `--population-max 10000` |
| ajouter vos services | `--complement mes-services.md` |
| ajouter ce que vous savez de chaque commune | `--infos infos.csv` |

**`mes-services.md`**, une ligne par service :

```text
- Notre structure (informatique et signature électronique, gratuit pour les adhérents) : 01 23 45 67 89, aide@exemple.fr
```

**`infos.csv`**, une ligne par commune, colonnes au choix :

```text
code_insee;permis;actes;panneaupocket;dpd
45035;Service urbanisme de la communauté de communes;Oui;Oui;Notre structure
```

> **Informations publiques seulement.** Une adresse de service, jamais le nom, le téléphone ou le courriel d'une personne.

## 3. Votre propre page

La même page que la nôtre, avec votre nom, votre logo, vos communes et vos contacts. Vos services sont ajoutés au texte que chaque mairie copie.

```bash
python3 outils/creer_page.py --modele
python3 outils/creer_page.py reglages.json --sortie ma-page
```

La première ligne crée un fichier de réglages à remplir. La seconde fabrique le dossier à mettre en ligne.

| Réglage | Ce que vous écrivez |
|---|---|
| `structure` | Votre nom |
| `territoire` | Le nom affiché sous la recherche, comme « Le Finistère » |
| `departements`, `intercommunalites`, `communes` | Des codes : `["29"]`, des SIREN, ou des codes Insee |
| `services` | Une ligne par service, avec un téléphone ou une adresse de service |
| `aide` | Une phrase : comment vous joindre |
| `couleur` | `ocre`, `vert`, `brique`, `ardoise`, `bleu` ou `bordeaux` |
| `logo` | Le nom de votre fichier, placé à côté des réglages |
| `mairies` | Facultatif : [des façades de chez vous](#des-mairies-de-chez-vous). Sinon, la carte de vos communes s'affiche |
| `page` | L'adresse de votre page, quand vous la connaissez. L'outil crée alors le lien direct de chaque commune |
| `source` | `commun` ou `ici`, voir ci-dessous |

**Où la mettre ?** Ce sont de simples fichiers : un dossier sur votre site suffit, ou un dépôt GitHub gratuit. Ni base de données, ni compte, ni cookie.

**`commun` ou `ici` ?**

| | `commun` | `ici` |
|---|---|---|
| Les fiches | Lues sur notre page, refaites chaque mois | Copiées chez vous |
| Pour rester à jour | Rien à faire | Relancer l'outil deux fois par an |
| Si notre page disparaît | La vôtre ne marche plus | La vôtre continue |

Commencez par `commun`. Passez à `ici` si votre service informatique le demande.

### Des mairies de chez vous

[`outils/facade.py`](outils/facade.py) découpe une façade sur une photo et la met à l'échelle de sa porte. Choisissez des photos prises de face, dont la licence permet la modification, et citez leur auteur.

### Tout reprendre, robot compris

Pour ne dépendre de personne, copiez le dépôt entier (bouton **Fork**), remplissez [`territoire.json`](territoire.json) avec `"source": "ici"`, activez **Pages** dans les réglages et le robot dans l'onglet **Actions**. Vous modifiez alors aussi le mode d'emploi de l'IA. [Comment marche le robot](METTRE_A_JOUR.md)

## La vidéo et l'affichette

La [vidéo de 3 minutes](video/README.md) et [l'affichette des trois règles](images/mairies/affiche-trois-regles.pdf) sont utilisables telles quelles : la commune est fictive et aucun logo n'apparaît. Les mairies filmées sont dans le Loiret.

## Avant de diffuser

1. Ouvrez trois communes et vérifiez la fin du texte : « RAPPEL FINAL ».
2. Faites relire « Qui fait quoi » par quelqu'un qui connaît le territoire. C'est la partie la moins sûre.
3. Essayez le texte le plus long dans Vibe. Mistral ne publie pas de longueur maximale.
4. Faites l'[essai avec trois mairies](ESSAYER.md).
5. Prévenez le délégué à la protection des données.

## Ce que vous devez à ce commun

- **Citer la source et la date** : Conseil départemental du Loiret, « L'assistant des secrétaires de mairie », version du 22 décembre 2026, [Licence Ouverte 2.0](LICENSE.md). La page le fait déjà en bas.
- **Rien d'autre.** Mais vos corrections et vos idées serviront à tous : [participer](CONTRIBUER.md).

[D'où viennent les données ?](outils/SOURCES.md)
