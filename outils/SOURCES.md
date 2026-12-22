# D'où viennent les fiches des communes ?

Fiches construites le **22 décembre 2026** : 34 869 communes et 1 264 intercommunalités à fiscalité propre ou établissements publics territoriaux. Six communes de la Meuse, sans habitants, n'ont pas de fiche.

| Information | Source | Année des données |
|---|---|---|
| Noms, codes, départements, population légale, communes déléguées | [Découpage administratif](https://www.data.gouv.fr/datasets/decoupage-administratif-1) (Insee et Etalab) et [API Géo](https://geo.api.gouv.fr/) | 2026 |
| Qui fait quoi : intercommunalités, syndicats, compétences | [BANATIC](https://www.banatic.interieur.gouv.fr/), ministère de l'Intérieur | Export de décembre 2026 |
| Mairies, préfectures, centres de gestion, comptables publics, gendarmeries, tribunaux | [Annuaire de l'administration](https://www.data.gouv.fr/datasets/service-public-gouv-fr-annuaire-de-ladministration-base-de-donnees-locales), service-public | Décembre 2026 |
| Habitants, logements, emploi, revenus, commerces | [Dossier complet](https://www.data.gouv.fr/datasets/base-du-dossier-complet-principaux-indicateurs-de-linsee-pour-toutes-les-communes-intercommunalites-departements-etc), Insee | 2023 pour la population ; années variables selon la ligne |
| Comptes, dette, épargne, moyennes, taux d'impôts | [Observatoire des finances et de la gestion publique locales](https://data.ofgl.fr/) | 2025 |
| Dotations, voirie, FRR | [Observatoire des finances et de la gestion publique locales](https://data.ofgl.fr/), critères de répartition | 2026 |
| Plans d'urbanisme | [Géoportail de l'urbanisme](https://www.geoportail-urbanisme.gouv.fr/) | Décembre 2026 |
| Risques, catastrophes naturelles, DICRIM | [GASPAR](https://www.data.gouv.fr/datasets/base-nationale-de-gestion-assistee-des-procedures-administratives-relatives-aux-risques-gaspar), Géorisques | Décembre 2026 |
| Monuments historiques | Base Mérimée, [ministère de la Culture](https://data.culture.gouv.fr/) | Décembre 2026 |
| Écoles, collèges, lycées | [Annuaire de l'éducation](https://www.data.gouv.fr/datasets/annuaire-de-leducation) | Décembre 2026 |
| France services | [Structures labellisées](https://www.data.gouv.fr/datasets/liste-des-structures-labellisees-france-services), ANCT | 21 décembre 2026 |
| Petites villes de demain, Villages d'avenir | [ANCT, sur data.gouv.fr](https://www.data.gouv.fr/) | Août et décembre 2026 |
| Règles liées à la population | Code général des collectivités territoriales, code de l'urbanisme, code de la sécurité intérieure, sur Légifrance | En vigueur le 22 décembre 2026 |
| Tribunal administratif compétent | Code de justice administrative, article R. 221-3 | En vigueur le 22 décembre 2026 |

Données réutilisées selon la licence de chaque producteur, la Licence Ouverte pour la plupart.

## Ce que ces données ne disent pas

- **Qui fait quoi** est déclaré par les intercommunalités. Certaines compétences manquent ou ne valent que pour quelques voies ou bâtiments. Les statuts font foi. L'étude des permis passe souvent par une simple convention, absente de la base.
- **Le budget** ne comprend que le budget principal. L'eau, l'assainissement ou un lotissement peuvent être ailleurs.
- **Les moyennes** comparent des communes de même taille. Elles servent à poser une question, pas à juger.
- **Une ligne absente** signifie « pas trouvé », jamais « n'existe pas ». Le comptable public manque pour 629 communes, le document d'urbanisme pour environ 3 700 et les risques pour environ 3 200.
- **Les horaires et les téléphones** changent. Vérifiez sur le site officiel.

## Données personnelles

Aucun nom d'élu, d'agent ou d'habitant n'est repris, même quand il figure dans la source. Les adresses électroniques sont celles des mairies et des services, telles qu'elles sont publiées dans l'annuaire de l'État. Celles qui ressemblent au nom d'une personne ont été retirées automatiquement (environ 190). S'il en reste une, signalez-la.

## Refaire les fiches

À faire une fois par an, par une personne à l'aise avec Python.

1. Télécharger les fichiers ci-dessus. [`telecharger_sources.sh`](telecharger_sources.sh) récupère ceux qui ont une adresse stable ; les autres se prennent sur la page du producteur.
2. Lancer `preparer_banatic.py` dans le dossier des fichiers.
3. Lancer `construire_fiches.py DOSSIER_SOURCE donnees DATE`. Il faut le module `duckdb`.
4. Lancer `positions_carte.py` : il refait `donnees/points.json`, la carte de la page. L'ordre doit rester celui de `index.json`.
5. Relire une dizaine de communes de tailles et de départements différents avant de publier.
