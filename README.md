# L'assistant IA des secrétaires de mairie

![Une mairie de village : installer l'assistant de mairie, pas à pas](video/affiche.jpg)

**Une métropole a des juristes, des urbanistes et un service communication. Dans un village, une seule personne fait tout.** Cet assistant l'aide à trouver la règle, à écrire le courrier ou l'arrêté, et à gagner du temps.

**Il connaît déjà votre commune.** Pour toutes les communes et intercommunalités de France, une fiche est prête : population, budget, urbanisme, risques, écoles, interlocuteurs.

> ### C'est votre première visite sur GitHub ?
> Ce site est fait pour les informaticiens. Vous n'avez rien à y comprendre, et vous ne pouvez rien casser.
>
> **[Ouvrez plutôt la page simple](https://sandrineanne.github.io/Assistant-des-secretaires-de-mairies/)** : tout y est, sans jargon.

**Sur cette page :** [à quoi ça sert](#à-quoi-ça-sert-) · [comment ça marche](#comment-ça-marche-) · [votre commune](#il-connaît-déjà-votre-commune) · [l'installer](#linstaller-en-5-étapes) · [l'essayer](#vos-premières-demandes) · [les règles](#les-trois-règles-à-retenir) · [vos questions](#vos-questions)

---

## À quoi ça sert ?

Un matin, le maire demande : « Le conseil est le jeudi 14 janvier. Jusqu'à quand pouvez-vous envoyer la convocation ? »

| Sans l'assistant | Avec l'assistant |
|---|---|
| Vous cherchez l'article, puis vous comptez les jours « francs ». Un doute, et vous téléphonez. | Vous écrivez la question, comme à une collègue. |

Voici le genre de réponse attendue :

> **Au plus tard le dimanche 10 janvier. En pratique, envoyez-la le vendredi 8.**
>
> Il faut trois jours entiers entre l'envoi et la réunion : lundi, mardi et mercredi.
>
> Texte vérifié : [article L. 2121-11 du code général des collectivités territoriales](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000006389867)

La réponse d'abord, la règle ensuite, et un lien pour vérifier. *(Exemple pour une commune de moins de 3 500 habitants.)*

### Il prépare aussi vos documents

| Élections | Urbanisme | Vie locale | Cimetière |
|:---:|:---:|:---:|:---:|
| <a href="exemples/README.md#1-présidentielle-2027--tenir-le-bureau-de-vote"><img src="exemples/vignettes/01.png" alt="Lettre aux conseillers pour le bureau de vote" width="200"></a><br>Lettre aux conseillers et planning du bureau de vote | <a href="exemples/README.md#2-urbanisme--répondre-sur-des-panneaux-solaires"><img src="exemples/vignettes/02.png" alt="Réponse à un habitant sur les panneaux solaires" width="200"></a><br>Réponse à un habitant sur ses panneaux solaires | <a href="exemples/README.md#3-marché-de-noël--larrêté-municipal"><img src="exemples/vignettes/03.png" alt="Arrêté pour le marché de Noël" width="200"></a><br>Arrêté pour le marché de Noël | <a href="exemples/README.md#4-cimetière--libérer-des-emplacements"><img src="exemples/vignettes/04.png" alt="Schéma pour libérer des emplacements au cimetière" width="200"></a><br>Schéma pour libérer des emplacements |

Cliquez sur une image pour télécharger le document et copier la demande qui permet de le refaire. La commune est fictive.

---

## Comment ça marche ?

Imaginez une remplaçante qui arrive lundi matin. Elle écrit très bien, mais elle ne connaît ni votre métier, ni votre commune. Il lui faut trois choses.

| Pour la remplaçante | Pour l'assistant | Où le trouver |
|---|---|---|
| **Une tête bien faite** | Mistral Vibe, une IA française. Elle comprend et rédige | Un compte gratuit pour commencer |
| **Une fiche de poste** | Le mode d'emploi : votre métier, vos règles, votre commune, ce qu'elle ne doit jamais faire | **Dans ce dépôt**, à copier et coller |
| **Une bibliothèque** | Les textes de loi, les cartes et les chiffres publics | Trois sites à relier : Légifrance, l'IGN et data.gouv.fr |

Et le premier jour, elle relit la fiche de la commune avec vous. L'assistant fait pareil, **une seule fois**.

![Les trois briques d'un assistant : le moteur, le mode d'emploi, la bibliothèque](images/trois-briques.png)

---

## Il connaît déjà votre commune

Sur la **[page simple](https://sandrineanne.github.io/Assistant-des-secretaires-de-mairies/)**, tapez le nom de votre commune ou de votre intercommunalité. La fiche s'affiche, déjà remplie, et se place toute seule dans le texte à copier.

![La recherche d'une commune et sa fiche déjà remplie](images/etapes/0-nom-de-la-commune.png)

| Ce que la fiche contient | Ce que ça change pour vous |
|---|---|
| Population, et les règles liées à votre taille | Le bon délai de convocation, sans avoir à le préciser |
| Qui s'occupe de l'eau, des déchets, de la voirie, de l'école | Il sait si la réponse dépend de vous ou de l'intercommunalité |
| Comptes 2025, comparés aux communes de même taille | Il part de vos vrais chiffres |
| Plan d'urbanisme, monuments, risques | Il pense aux contraintes avant de répondre |
| Préfecture, comptable public, centre de gestion, gendarmerie, France services | Il vous dit qui appeler, avec le numéro |

**À relire une fois.** Ces données sont publiques et datées du 22 décembre 2026. Elles viennent de l'État, mais des erreurs sont possibles, surtout sur « qui fait quoi ». [D'où viennent-elles ?](outils/SOURCES.md)

Aucun nom d'élu, d'agent ou d'habitant n'y figure.

---

## L'installer en 5 étapes

À chaque étape terminée, une fenêtre de la mairie s'allume.

| | Ce que vous faites | Ce que vous y gagnez |
|:---:|---|---|
| [![Étape 1](images/parcours/etape-1.jpg)](INSTALLATION_MISTRAL_VIBE.md#étape-1-ouvrir-votre-compte-mistral-vibe) | **[1. Ouvrir un compte gratuit](INSTALLATION_MISTRAL_VIBE.md#étape-1-ouvrir-votre-compte-mistral-vibe)**<br>Puis désactiver deux réglages, pour protéger vos échanges | Vous avez l'outil |
| [![Étape 2](images/parcours/etape-2.jpg)](INSTALLATION_MISTRAL_VIBE.md#étape-2-installer-les-instructions) | **[2. Donner le mode d'emploi](INSTALLATION_MISTRAL_VIBE.md#étape-2-installer-les-instructions)**<br>Choisir votre commune, copier, coller | **Il vous aide déjà** pour les courriers, les affiches et les articles |
| [![Étape 3](images/parcours/etape-3.jpg)](INSTALLATION_MISTRAL_VIBE.md#étape-3-connecter-légifrance) | **[3. Relier les textes de loi](INSTALLATION_MISTRAL_VIBE.md#étape-3-connecter-légifrance)**<br>L'étape la plus technique, à faire une seule fois | Vous pouvez poser des questions de droit |
| [![Étape 4](images/parcours/etape-4.jpg)](INSTALLATION_MISTRAL_VIBE.md#étape-4-ajouter-la-carte-les-chiffres-et-les-décisions-de-justice) | **[4. Ajouter la carte et les chiffres](INSTALLATION_MISTRAL_VIBE.md#étape-4-ajouter-la-carte-les-chiffres-et-les-décisions-de-justice)**<br>Même geste, sans compte ni mot de passe | Il lit le cadastre, l'urbanisme et des chiffres publics |
| [![Étape 5](images/parcours/etape-5.jpg)](INSTALLATION_MISTRAL_VIBE.md#étape-5-activer-les-connecteurs-et-tester) | **[5. Relire la fiche de la commune](INSTALLATION_MISTRAL_VIBE.md#étape-5-activer-les-connecteurs-et-tester)**<br>Vous corrigez, puis il pose les dernières questions | Ses réponses tiennent compte de votre commune |

**Pas besoin de tout faire le même jour.** Commencez par les étapes 1 et 2.

**Où écrire le nom de la commune ?** Pas dans Vibe : sur la [page simple](https://sandrineanne.github.io/Assistant-des-secretaires-de-mairies/), tout en haut.

**Vous préférez regarder ?** [Le parcours en images et en texte](video/README.md) suit la matinée de Claire, secrétaire de mairie.

**Vous préférez être accompagnée ?** Demandez à votre intercommunalité ou à la structure qui aide déjà votre mairie. Dans le Loiret, hors Orléans Métropole, le maire peut demander l'aide gratuite de Cap Loiret au développeur territorial de votre secteur.

---

## Vos premières demandes

Écrivez avec vos mots, comme à une collègue. Une bonne demande dit **ce que vous voulez**, **pour qui**, et **ce qui est particulier chez vous**.

Passez la souris sur un cadre : un bouton apparaît à droite pour copier.

**Dès l'étape 2, sans rien relier :**
```text
Écris un article de 120 mots pour le bulletin municipal : la bibliothèque ouvre
désormais le samedi matin, de 10 h à 12 h. Ton simple et chaleureux.
```
```text
Prépare une affiche pour annoncer une coupure d'eau : date, rues et horaires à compléter.
Elle doit se lire à deux mètres.
```

**Après l'étape 3 :**
```text
Le conseil se réunit le [DATE]. Jusqu'à quand puis-je envoyer la convocation ?
Donne-moi le lien vers le texte.
```
```text
Un habitant laisse aboyer son chien toute la nuit. Que peut faire le maire,
en commençant par le plus simple ?
```

**Après l'étape 4 :**
```text
Autour de la mairie, quelle est la zone du plan d'urbanisme ?
Y a-t-il un monument historique à proximité ?
```

**La réponse ne convient pas ?** Dites-le : « plus court », « plus simple », « c'est pour un habitant, pas pour la préfecture ». Il corrige.

---

## Les trois règles à retenir

### 1. Aucune donnée personnelle

| Non | Oui |
|---|---|
| « Écris à Mme [son vrai nom], [son adresse], pour ses impayés de cantine » | « Écris à [NOM], [ADRESSE], pour des impayés de cantine » |

Vous complétez le nom sur votre ordinateur, une fois le courrier copié. Au début de chaque conversation, l'assistant vous demande de confirmer : c'est voulu.

### 2. Ouvrez le lien

L'assistant peut se tromper, même avec beaucoup d'assurance. Avant d'appliquer une règle, ouvrez le lien vers Légifrance. **Pas de lien ? À vérifier.**

### 3. Le maire relit et signe

Tout ce que l'assistant écrit est un projet.

---

## Vos questions

<details>
<summary><b>Est-ce gratuit ?</b></summary>

Le mode d'emploi, oui, entièrement. Mistral Vibe a une offre gratuite, limitée en nombre de messages, qui suffit pour essayer. Si vous l'utilisez tous les jours, il faudra sans doute un abonnement, seul ou à plusieurs communes. [Le guide d'achat](ACHAT_LICENCES.md) explique comment.
</details>

<details>
<summary><b>Je ne suis pas à l'aise avec l'informatique. Vais-je y arriver ?</b></summary>

Si vous savez copier et coller, les étapes 1 et 2 sont à votre portée. L'étape 3 demande un peu plus de patience. [Le guide](INSTALLATION_MISTRAL_VIBE.md) montre les écrans et prévoit les pannes.
</details>

<details>
<summary><b>Va-t-il remplacer la secrétaire de mairie ?</b></summary>

Non. Il ne connaît pas les habitants, il ne décide rien et il se trompe parfois. Il fait un premier jet. Vous gardez le jugement, et le maire la signature.
</details>

<details>
<summary><b>Remplace-t-il un avocat, la préfecture ou le comptable public ?</b></summary>

Non plus. Pour un dossier délicat, il vous aide à le préparer et vous dit qui appeler.
</details>

<details>
<summary><b>Que deviennent mes échanges ?</b></summary>

Par défaut, Mistral peut s'en servir pour améliorer son IA. L'étape 1 montre comment le refuser. Ce réglage ne vous autorise pas pour autant à saisir des données personnelles.
</details>

<details>
<summary><b>Je pars en congé. Ma remplaçante pourra-t-elle s'en servir ?</b></summary>

Oui, si elle suit les étapes 1 et 2 avec son propre compte. Gardez en mairie une copie de la partie « COMPLÉMENTS À REMPLIR » : elle n'aura qu'à la coller, sans tout redemander.
</details>

<details>
<summary><b>Mon écran ne ressemble pas à vos images.</b></summary>

Mistral change parfois ses boutons. Cherchez un mot proche. Si vous êtes bloquée, regardez [« En cas de problème »](INSTALLATION_MISTRAL_VIBE.md#en-cas-de-problème).
</details>

<details>
<summary><b>Existe-t-il d'autres assistants ?</b></summary>

Oui : Berger-Levrault, CmonIA, Delibia, le projet du Grand Est, Weka. Ils proposent, ou préparent, un service tout fait. Ici, le mode d'emploi est ouvert : vous pouvez le lire, le changer et l'emporter, mais vous devez l'installer. [La comparaison](COMPARER_LES_OFFRES.md) dit aussi ce qu'ils font mieux que nous.
</details>

---

## Quel fichier pour vous ?

| Vous êtes… | Ouvrez |
|---|---|
| **Secrétaire de mairie** | [La page simple](https://sandrineanne.github.io/Assistant-des-secretaires-de-mairies/), puis [le guide d'installation](INSTALLATION_MISTRAL_VIBE.md) si vous êtes bloquée |
| **Maire ou adjoint** | [Comparer les offres](COMPARER_LES_OFFRES.md) avant de payer |
| **Intercommunalité** | [La page simple](https://sandrineanne.github.io/Assistant-des-secretaires-de-mairies/) : votre fiche existe aussi. Puis [acheter à plusieurs, à partir de 10 licences](ACHAT_LICENCES.md) |
| **Département, OPSN, association de maires, centre de gestion** | [Équiper toutes les communes d'un territoire](POUR_UN_TERRITOIRE.md) |
| **Informaticien** | Le mode d'emploi donné à l'IA, pour [une commune](Instructions_commune_V3.md) ou [une intercommunalité](Instructions_intercommunalite_V3.md), et [les données](outils/SOURCES.md) |

<details>
<summary><b>Six mots à connaître</b></summary>

| Mot | Ce qu'il veut dire |
|---|---|
| **Instructions** | Le texte que l'IA lit avant chaque réponse. C'est le mode d'emploi |
| **Demande** (ou « prompt ») | Ce que vous écrivez à l'IA |
| **Connecteur** | Le branchement entre l'IA et un site, comme Légifrance |
| **Licence** | Votre droit d'utiliser l'outil : gratuite, individuelle ou achetée à plusieurs |
| **Jeton** (« token ») | Un mot de passe entre deux logiciels. Il ne se partage jamais |
| **Dépôt** | Le dossier public où ces fichiers sont rangés |
</details>

---

## Est-ce à jour ?

| Fichier | Vérifié le | À relire |
|---|---|---|
| Mode d'emploi de l'IA (textes de loi, contacts) | 22&nbsp;décembre&nbsp;2026 | Juin 2027 |
| Fiches des communes et intercommunalités | 22&nbsp;décembre&nbsp;2026 | Chaque année, après la publication des comptes |
| Guide d'installation et parcours en images | 22&nbsp;décembre&nbsp;2026 | Janvier 2027, car Mistral annonce un changement des connecteurs |
| Guide d'achat | 22&nbsp;décembre&nbsp;2026 | Juin 2027 |
| Comparaison des offres | 22&nbsp;décembre&nbsp;2026 | Mars 2027 |
| Quatre exemples | 22&nbsp;décembre&nbsp;2026 | Au décret de convocation des électeurs, puis juin 2027 |

La version 3 est récente : elle doit encore être éprouvée sur le terrain.

**Vous l'avez déjà installé ?** Les mises à jour n'arrivent pas seules. Recopiez le mode d'emploi en gardant votre partie « COMPLÉMENTS À REMPLIR ».

**Vous voyez une erreur ?** Signalez-la dans l'onglet [Issues](../../issues), sans aucune donnée personnelle.

---

## Réutiliser ce travail

Le contenu est sous [Licence Ouverte 2.0](LICENSE.md) (Etalab). Vous pouvez le copier, l'adapter et le diffuser, à condition de citer la source et la date :

> Source : Conseil départemental du Loiret, Assistant IA des secrétaires de mairie, version du 22 décembre 2026.

La licence ne couvre ni les marques, ni les captures d'écran de Mistral Vibe.

**Pour équiper un territoire**, [un outil prépare un fichier par commune](POUR_UN_TERRITOIRE.md), avec vos services et vos contacts. Faites relire avant de diffuser sous votre nom.

Les données des fiches appartiennent à leurs producteurs : citez aussi [les sources](outils/SOURCES.md).
