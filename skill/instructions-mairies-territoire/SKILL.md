---
name: instructions-mairies-territoire
description: Prépare les instructions personnalisées de l'assistant IA des mairies pour toutes les communes d'un territoire (département, intercommunalité ou liste de communes), avec leurs données publiques et les services de la structure. Utiliser quand un OPSN, un département, une intercommunalité, un centre de gestion ou une association de maires veut équiper ses communes, ou met à jour ces instructions.
---

# Instructions personnalisées pour les communes d'un territoire

Résultat : un fichier d'instructions par commune (et par intercommunalité), prêt à coller dans Mistral Vibe ou un autre assistant IA, avec la fiche publique de la commune déjà remplie et les contacts de la structure qui l'accompagne.

Les données et les instructions viennent du dépôt public du Conseil départemental du Loiret : https://github.com/SandrineAnne/Assistant-des-secretaires-de-mairies (Licence Ouverte 2.0). Ne jamais compléter une donnée manquante de mémoire.

## 1. Poser trois questions, en une fois

1. **Quel territoire ?** Un département, une intercommunalité, ou une liste de communes. Une limite de population ?
2. **Quels services et contacts ajouter ?** Nom de la structure, ce qu'elle fait gratuitement, comment la joindre ; association des maires ; service qui étudie les permis. Des adresses de service, jamais le nom d'une personne.
3. **Que savez-vous déjà des communes ?** (facultatif) Un tableau peut préciser commune par commune ce que l'État ne sait pas.

Si le territoire est clair, lancer l'étape 2 sans attendre les autres réponses, puis relancer avec les ajouts.

**Données.** Seulement des informations publiques. Si un fichier contient des noms, des adresses personnelles, un RIB ou une situation individuelle, s'arrêter, le dire sans recopier, et demander une version nettoyée.

## 2. Fabriquer les fichiers

Le script n'a besoin que de Python. Il télécharge les données depuis GitHub.

```bash
python3 scripts/personnaliser.py --chercher "nom de la commune ou de l'intercommunalité"
python3 scripts/personnaliser.py --departement 45 --population-max 10000 --sortie loiret
python3 scripts/personnaliser.py --interco 244500427 --sortie cc-des-loges
python3 scripts/personnaliser.py --communes 45035,45082 --complement services.md --infos infos.csv --sortie essai
```

- `--interco` donne l'intercommunalité **et** ses communes. `--sans-interco` garde seulement les communes.
- `--communes` attend des codes **Insee**, pas des codes postaux. Pour des noms, passer par `--chercher` et faire confirmer les homonymes.
- `--complement` : texte de 3 à 6 lignes, ajouté aux interlocuteurs de chaque commune. Une ligne par service : `- Nom (ce qu'il fait, gratuit ou non) : téléphone, adresse de service`.
- `--infos` : tableau CSV séparé par des points-virgules. Colonne `code_insee`, puis au choix `permis`, `actes`, `publicite`, `panneaupocket`, `dpd`, `cimetiere`, `corrections`.

Si GitHub n'est pas joignable, demander à la personne de télécharger le dépôt (bouton **Code**, puis **Download ZIP**) et de le joindre. Lancer alors `outils/personnaliser.py` depuis ce dossier.

## 3. Contrôler avant de livrer

1. Comparer le nombre de fichiers avec le nombre de communes attendu.
2. Ouvrir trois fichiers : la plus petite commune, la plus grande, une commune nouvelle ou un cas particulier. Vérifier le nom, le département, l'intercommunalité, les contacts ajoutés, la fin (« RAPPEL FINAL »).
3. Chercher `NON REMPLI` : il ne doit rien rester.
4. Regarder la longueur dans `liste.csv`. La limite de Mistral Vibe n'est pas documentée : faire essayer le texte le plus long avant l'envoi général.
5. Faire relire « Qui fait quoi » par quelqu'un qui connaît le territoire. Les compétences sont déclarées par les intercommunalités : c'est la partie la moins sûre.

## 4. Livrer

Donner l'archive `.zip` et, en quelques lignes : le nombre de fichiers, la date des données, ce qui reste à vérifier. Proposer ensuite, sans l'imposer :
- le message d'envoi aux mairies, court et sans jargon, avec le lien vers le guide d'installation ;
- un essai avec deux ou trois secrétaires de mairie avant la diffusion.

Dire clairement que l'assistant peut se tromper, qu'aucune donnée personnelle ne doit y être saisie et que le maire relit et signe.

## Adapter le fond

- Pour changer une règle pour tout le territoire, modifier `Instructions_commune_V3.md` dans une copie du dépôt, relancer `outils/gabarits.py`, puis le script. Garder les deux repères entre crochets (`FICHE NON REMPLIE`, `INTERLOCUTEURS NON REMPLIS`) et toute la partie sur les données personnelles.
- Tout ajout juridique se vérifie sur Légifrance, avec la date.
- Citer la source : « Conseil départemental du Loiret, Assistant IA des secrétaires de mairie », et la date de version.
- Les données du dépôt sont refaites chaque mois. Relancer le script une ou deux fois par an. Les communes gardent leur partie COMPLÉMENTS À REMPLIR.
- La page publique met à jour une commune seule, mais avec les contacts du département enregistrés dans le dépôt, pas ceux du fichier `--complement`. Pour les y ajouter, proposer les contacts dans les Issues du dépôt.
