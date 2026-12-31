# Les fiches restent à jour

Un robot refait toutes les fiches une fois par mois, à partir des données publiques. Il est gratuit et ne demande aucun mot de passe.

**Dernière mise à jour :** voir [le bilan](donnees/BILAN.md).

## Vous êtes secrétaire de mairie

Le robot met à jour la page, pas la fiche déjà collée dans votre assistant. Deux fois par an :

1. Ouvrez [« Déjà installé ? » sur la page](https://sandrineanne.github.io/Assistant-des-secretaires-de-mairies/#mettre-a-jour).
2. Collez-y vos instructions actuelles.
3. Recopiez la version à jour dans Vibe.

Vos réponses aux questions de l'assistant sont gardées. Après une correction importante d'une règle de droit, un bandeau le signale en haut de la page : n'attendez pas. Au bout de six mois, l'assistant doit vous le rappeler.

## Ce que fait le robot

| Quand | Quoi |
|---|---|
| Du 3 au 6 de chaque mois, la nuit | Il essaie. Dès que c'est réussi, il attend le mois suivant |
| D'abord | Il télécharge [les sources](outils/SOURCES.md) et choisit seul l'année la plus récente et complète |
| Ensuite | Il refait les fiches et les compare aux anciennes |
| Si tout va bien | Il les met en ligne et écrit [le bilan](donnees/BILAN.md) |
| Sinon | **Il garde les anciennes fiches** et ouvre un message dans l'onglet [Issues](../../issues) |

**Il refuse la mise à jour**, par exemple, si une source ne répond pas, si un département manque, si une information disparaît de plus de 3 % des fiches, si les populations ou les dettes varient anormalement, ou si un numéro personnel semble présent.

**Il ne relit pas le droit.** Les règles, les délais et les articles du mode d'emploi doivent être vérifiés par une personne. Les dates de relecture sont dans [l'accueil](README.md#est-ce-à-jour-).

**Vous corrigez une règle ?** Changez aussi, dans `index.html`, le bandeau `id="neuf"` (texte et date de fin) et l'encadré « Corrigé le… » : c'est ce qui prévient les mairies déjà équipées.

## Que faire si le robot prévient ?

GitHub envoie un courriel à la personne qui gère le dépôt.

1. **Ne rien faire pendant quatre jours.** Le plus souvent, un site public était en panne. Le robot réessaie, puis ferme le message lui-même.
2. **Le message est toujours là le 7 ?** Lisez la ligne qui commence par un tiret : elle nomme la source ou le contrôle en cause.
3. **Relancez à la main** : onglet **Actions** > **Mise à jour des fiches** > **Run workflow**.
4. **Ça échoue encore ?** Copiez le message dans une IA, avec le fichier `outils/telecharger_sources.py`, et demandez ce qui a changé dans la source. Ou demandez de l'aide dans les Issues.

Pendant ce temps, les anciennes fiches restent en ligne.

> **Si le dépôt reste longtemps sans activité**, GitHub peut suspendre le robot et prévenir par courriel. Il suffit de cliquer sur **Enable workflow**.

## Les droits du robot

Il peut enregistrer les fiches, ouvrir un message et rafraîchir la page. Rien d'autre. Il n'utilise aucune clé, aucun compte et aucune IA. Les outils extérieurs qu'il utilise sont figés à une version précise.

## Le faire sur votre ordinateur

Il faut Python 3.12, environ 1 Go libre et 15 minutes.

```bash
pip install duckdb==2.0.1
bash outils/mettre_a_jour.sh /tmp/sources
```
