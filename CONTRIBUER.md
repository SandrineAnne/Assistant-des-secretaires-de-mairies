# Participer à ce commun

Cet assistant appartient à toutes celles et ceux qui s'en servent. Vous n'avez pas besoin de savoir programmer.

## Ce qui aide le plus

Pour les trois premières lignes, il faut un compte GitHub, gratuit.

| Vous pouvez… | Comment |
|---|---|
| **Signaler une erreur** dans une fiche ou une réponse | [Ouvrir un signalement](../../issues/new/choose) |
| **Proposer les contacts de votre département** : association des maires, aide aux communes, OPSN | [Remplir le formulaire](../../issues/new/choose) |
| **Partager une demande qui marche bien** | [Raconter votre usage](../../issues/new/choose) |
| **Relire une règle de droit** | Dire quelle phrase, et donner le lien Légifrance |
| **Adapter l'assistant** à un autre métier ou à une autre IA | Copier le dépôt, et nous donner le lien |

> **Jamais de donnée personnelle.** Tout ce que vous écrivez ici est public : ni nom d'habitant ou d'agent, ni situation reconnaissable, ni document reçu en mairie.

## L'erreur vient des données de l'État ?

Corrigez-la à la source : elle disparaîtra pour tout le monde au mois suivant.

| Information | Où la corriger |
|---|---|
| Coordonnées et horaires de la mairie | [service-public.gouv.fr](https://www.service-public.gouv.fr/), sur la page de votre mairie |
| Qui fait quoi (compétences, syndicats) | Votre préfecture, qui tient la base BANATIC |
| Plan d'urbanisme absent | La commune ou l'intercommunalité, sur le [Géoportail de l'urbanisme](https://www.geoportail-urbanisme.gouv.fr/) |

En attendant, écrivez la correction dans la ligne « Corrections à la fiche » de votre assistant : elle l'emporte sur la fiche.

## Nos règles

1. **Simple d'abord.** Une secrétaire de mairie seule doit comprendre chaque phrase.
2. **Une source pour chaque règle.** Un lien vers le texte officiel et une date.
3. **Aucune publicité.** Les offres payantes ne sont citées que dans [la comparaison](COMPARER_LES_OFFRES.md), avec leurs sources.
4. **Neutre.** Ni parti, ni promotion d'un élu ou d'une collectivité.
5. **Gratuit et ouvert.** Tout est sous [Licence Ouverte 2.0](LICENSE.md).

## Pour les informaticiens

- Le mode d'emploi se modifie dans `Instructions_commune_V3.md`. Lancez ensuite `python3 outils/gabarits.py`, qui refait la version pour les intercommunalités.
- Gardez les deux repères `[FICHE NON REMPLIE…]` et `[INTERLOCUTEURS NON REMPLIS…]`, et le titre `# COMPLÉMENTS À REMPLIR` : la page s'en sert.
- Un outil de `outils/` a changé ? Lancez `bash outils/skill.sh` : la compétence doit contenir la même version.
- `territoire.json` reste vide dans ce dépôt : c'est lui qui transforme la page nationale en page d'un territoire.
- Ne modifiez pas `donnees/communes` à la main : [le robot](METTRE_A_JOUR.md) refait ces fichiers chaque mois. Seul `donnees/complements` s'écrit à la main.
