# Équiper toutes les communes d'un territoire

Pour un département, une intercommunalité, un centre de gestion, une association de maires ou une structure d'aide au numérique (OPSN).

![Une demande, et tout un territoire est équipé : 313 communes du Loiret, 313 modes d'emploi](images/campagne/9-trois-cent-treize-communes.webp)

**Ce que vous obtenez :** un fichier par commune, prêt à coller dans l'assistant. La fiche de la commune est déjà remplie, et vos services apparaissent parmi les interlocuteurs.

## Choisissez votre façon de faire

| Vous… | Utilisez |
|---|---|
| avez une IA qui accepte les compétences (« skills »), comme Claude | [La compétence](#avec-une-ia) |
| préférez un petit programme | [Le script](#avec-le-script) |
| n'avez que deux ou trois communes | [La page simple](https://sandrineanne.github.io/Assistant-des-secretaires-de-mairies/), commune par commune |

## Avec une IA

1. Téléchargez [`instructions-mairies-territoire.skill`](skill/instructions-mairies-territoire.skill), puis ajoutez-le aux compétences de votre IA.
2. Écrivez : « Prépare les instructions des communes de [votre territoire]. »
3. Répondez à trois questions : quel territoire, quels services ajouter, ce que vous savez déjà.
4. Vérifiez trois fichiers, puis diffusez.

L'IA doit pouvoir exécuter un programme et joindre GitHub. Sinon, utilisez le script.

## Avec le script

Il faut Python 3.8 ou plus récent, sans rien d'autre à installer. Téléchargez ce dépôt (bouton **Code**, puis **Download ZIP**), ouvrez un terminal dans le dossier, puis :

```bash
python3 outils/personnaliser.py --departement 45 --sortie loiret
```

| Pour… | Écrivez |
|---|---|
| trouver un code | `--chercher "Boiscommun"` |
| une intercommunalité et ses communes | `--interco 244500427` |
| une liste de communes (codes Insee) | `--communes 45035,45082` |
| laisser de côté les grandes villes | `--population-max 10000` |
| ajouter vos services | `--complement mes-services.md` |
| ajouter ce que vous savez de chaque commune | `--infos infos.csv` |

**`mes-services.md`**, quelques lignes :

```text
- Notre structure (informatique et signature électronique, gratuit pour les adhérents) : 01 23 45 67 89, aide@exemple.fr
- Association des maires (conseil juridique) : 01 23 45 67 80, contact@exemple.fr
```

**`infos.csv`**, une ligne par commune, colonnes au choix :

```text
code_insee;permis;actes;panneaupocket;dpd
45035;Service urbanisme de la communauté de communes;Oui;Oui;Notre structure
```

> **Informations publiques seulement.** Une adresse de service, jamais le nom, le téléphone ou le courriel d'une personne.

## Avant de diffuser

1. Ouvrez trois fichiers et vérifiez la fin : « RAPPEL FINAL ».
2. Faites relire « Qui fait quoi » par quelqu'un qui connaît le territoire. Ces données sont déclarées à l'État par les intercommunalités : c'est la partie la moins sûre.
3. Essayez le texte le plus long dans Vibe. Mistral ne publie pas de longueur maximale.
4. Faites tester par deux ou trois secrétaires de mairie.
5. Prévenez le délégué à la protection des données.

## Proposer les contacts de votre département à tous

Les contacts du Loiret sont dans [`donnees/complements/45.md`](donnees/complements/45.md). Vous pouvez proposer le même fichier pour votre département dans l'onglet [Issues](../../issues) : la page l'ajoutera pour toutes vos communes.

## Rester à jour

Les fiches sont [refaites chaque mois](METTRE_A_JOUR.md). Relancez l'outil une ou deux fois par an, puis invitez les communes à [mettre à jour leur assistant](https://sandrineanne.github.io/Assistant-des-secretaires-de-mairies/#mettre-a-jour) : leurs réponses sont gardées. Attention, cette page ajoute les contacts de votre département, pas ceux que vous avez mis dans votre fichier `mes-services.md`. Pour qu'ils y soient, proposez-les ci-dessus.

## D'où viennent les données ?

[La liste des sources](outils/SOURCES.md) donne l'origine, la date et les limites de chaque information.
