# Installer l'assistant des secrétaires de mairie dans Mistral Vibe

<img src="images/drapeau-francais.svg" height="14" alt="Drapeau français"> **Guest star : Mistral Vibe, l'IA française.**

![Trois gestes pour commencer : choisissez, copiez, collez](images/mairies/6-trois-gestes.webp)

Ce guide s'adresse à une personne non informaticienne. À la fin, vous aurez :

- un projet Vibe avec les instructions de l'assistant ;
- **Légifrance** connecté (codes, lois, Journal officiel) ;
- **l'IGN** connecté (cadastre, urbanisme, protections) et **data.gouv.fr** (chiffres publics) ;
- **Libre justice** connecté, si vous le souhaitez (décisions de justice) ;
- la **fiche de votre commune**, déjà remplie et relue avec vous.

**Pas besoin de tout faire le même jour.** Avec les étapes 1 et 2, l'assistant vous aide déjà pour les courriers, les affiches et les articles. Faites l'étape 3 avant de lui poser une question de droit. L'étape 4 est rapide et sans compte.

**Vous préférez voir avant de faire ?** La vidéo de 3 minutes, sur [la page de l'assistant](https://sandrineanne.github.io/Assistant-des-secretaires-de-mairies/), et [le parcours en images](video/README.md) montrent l'ordre des gestes. Ce guide donne le détail.

**Vous préférez être accompagnée ?** Demandez à votre intercommunalité ou à la structure qui aide déjà votre mairie. Dans le Loiret, hors Orléans Métropole, le maire peut demander l'aide gratuite de Cap Loiret au développeur territorial de votre secteur.

| Étape | Compte à créer | Coût |
|---|---|---|
| 1. Mistral Vibe | Oui | Offre gratuite limitée, Pro ou Team |
| 2. Instructions | Non | Gratuit |
| 3. Légifrance, via OpenLegi | Oui | Gratuit pour l'usage courant, sans carte bancaire |
| 4. IGN, data.gouv.fr, Libre justice | Non | Gratuit |

> **À propos des images.** Ce sont de vraies captures de Vibe, prises le 22 décembre 2026 : le nom du compte et celui du projet ont été remplacés, et les cadres roses ajoutés. Les autres noms de boutons viennent de la documentation française de Mistral. Votre écran peut avoir changé depuis.

---

## Quelle est votre situation ?

| Votre licence | Ce que vous faites |
|---|---|
| **Individuelle**, gratuite ou Pro (cas actuel des secrétaires de mairie) | Vous suivez tout le guide, dans l'ordre. Vous êtes administratrice de votre compte |
| **Team**, achetée par votre intercommunalité ou un groupement | Vous suivez le guide avec les encadrés « Licence Team ». Les étapes 3.2 et 4.1 sont faites par l'administrateur |
| **Administrateur** d'un espace Team | Commencez par [l'annexe administrateur](#annexe-administrateur-dun-espace-team) |
| **Pas encore de licence**, ou projet d'achat groupé | Lisez d'abord [`ACHAT_LICENCES.md`](./ACHAT_LICENCES.md) |

---

## Avant de commencer

- Travaillez sur ordinateur, avec votre adresse électronique **professionnelle**.
- Préparez un mot de passe différent pour chaque service.
- N'écrivez **jamais** dans Vibe le nom, l'adresse ou la situation d'un habitant ou d'un agent, même pour un essai.
- L'offre gratuite est limitée à 2 projets : gardez-en un pour l'assistant.

---

## Étape 1. Ouvrir votre compte Mistral Vibe

### 1.1 Licence individuelle

1. Ouvrez <https://chat.mistral.ai>. « Le Chat » s'appelle désormais « Vibe » : c'est le même service.
2. Cliquez sur **Sign up** (S'inscrire).
3. Suivez les écrans d'inscription, puis confirmez votre adresse si Vibe vous le demande.
4. Vous arrivez sur la page de conversation. Un nouveau compte est en offre gratuite.

### 1.2 Licence Team

1. Attendez le courriel d'invitation de l'administrateur, envoyé à votre adresse professionnelle. Regardez aussi dans les indésirables.
2. Acceptez l'invitation, puis connectez-vous ou créez votre compte **avec cette même adresse**.
3. En bas à gauche de Vibe, cliquez sur le nom de l'organisation et choisissez celle de votre intercommunalité, pas votre espace personnel.
4. Vérifiez ce nom avant chaque nouvelle installation : un projet créé dans le mauvais espace n'apparaît pas dans l'autre.

> **Vous aviez déjà un compte individuel ?** Vos projets, vos conversations et vos connexions ne suivent pas dans l'espace Team. Refaites les étapes 2 à 5 dans le nouvel espace.

### 1.3 Réglage indispensable : refuser l'entraînement

Par défaut, vos échanges peuvent servir à entraîner les modèles de Mistral, **y compris avec une licence Team** (seule l'offre Enterprise en est exclue d'office). Désactivez ce réglage **avant** votre première question.

1. Dans Vibe, cliquez sur le nom de votre compte ou de l'organisation, en bas à gauche, puis sur **Paramètres**. Dans la fenêtre qui s'ouvre, choisissez **Confidentialité**.
2. Sous **Améliorer les modèles d'IA de Mistral**, désactivez **Autoriser l'utilisation de vos interactions avec Vibe pour entraîner les modèles d'IA de Mistral**. L'interrupteur doit être gris.

**Deuxième réglage, la mémoire.** Vibe retient par défaut des éléments de vos conversations, sous le nom « Apprentissages ». Nous conseillons de le désactiver : la fiche de votre commune joue ce rôle, et vous savez exactement ce qu'elle contient.

Sur la même page, sous **Personnalisation**, désactivez les **Apprentissages**. Laissez aussi en gris **Données sensibles dans les Apprentissages**.

![La page Confidentialité de Vibe, avec les deux interrupteurs désactivés](images/etapes/1-confidentialite.png)

Sur l'application mobile : **Settings** > **Data & Account Controls** > décochez **Enable data sharing**.

> **Licence Team** : demandez à l'administrateur de vous confirmer **par écrit** que ce réglage est désactivé. Si vous n'avez pas accès à la page, c'est normal.

N'utilisez pas les pouces 👍 👎 sous les réponses : ils transmettent l'échange concerné à Mistral, quel que soit ce réglage.

> Ce réglage ne vous autorise pas à saisir des données personnelles. Il réduit un risque, il ne le supprime pas.

---

## Étape 2. Installer les instructions

### 2.1 Choisir votre commune et copier le texte

**La commune ne se choisit pas dans Vibe** : ni dans le profil, ni dans les paramètres. Elle se choisit sur [la page de l'assistant](https://sandrineanne.github.io/Assistant-des-secretaires-de-mairies/), **avant** de copier.

1. Tapez le nom ou le code postal de votre commune, ou le nom de votre intercommunalité. Choisissez-la dans la liste.
2. Sa fiche s'affiche. Parcourez-la, surtout « Qui fait quoi ».
3. Cliquez sur **Copier le mode d'emploi**, sous le nom de la commune. La fiche est dedans.

Vous pouvez aussi cliquer sur **C'est bon, continuer** : la page vous guide jusqu'au bout, une action à la fois, et garde votre progression sur cet ordinateur.

![La fiche d'une commune, déjà remplie : habitants, intercommunalité, plan d'urbanisme, ouverture, risques, convocation du conseil. À gauche, le bouton Copier le mode d'emploi](images/etapes/0-nom-de-la-commune.png)

<details>
<summary><strong>La page ne s'ouvre pas ?</strong></summary>

1. Dans ce dépôt, ouvrez [`Instructions_commune_V3.md`](./Instructions_commune_V3.md) (ou [la version intercommunalité](./Instructions_intercommunalite_V3.md)).
2. Cliquez sur l'icône **Copy raw file**, en haut à droite du texte, puis passez au point 2.2.
3. La fiche sera vide. À l'étape 5, l'assistant vous demandera le nom de votre commune et cherchera l'essentiel.

</details>

### 2.2 Créer le projet

1. Dans Vibe, repérez **Projets** dans la barre de gauche.
2. Cliquez sur **Nouveau Projet**, à côté.
3. Écrivez son nom, `Assistant mairie`, à la place de « Nouveau projet ». Les suggestions ne servent pas.
4. Cliquez sur **Créer**.

![La fenêtre Créer un nouveau projet, avec le nom Assistant mairie](images/etapes/2-nouveau-projet.png)

> **Licence Team** : chaque secrétaire crée son propre projet, car la fiche est différente pour chaque commune.

### 2.3 Coller les instructions

1. Ouvrez le projet, cliquez sur les trois points **⋮** en haut à droite, puis sur **Paramètres du projet**.

   ![Le menu du projet, avec Paramètres du projet](images/etapes/3-parametres-du-projet.png)

2. Si la fenêtre **Instructions** ne s'ouvre pas d'elle-même, cliquez sur **Personnaliser**, dans la partie **Instructions**.
3. Laissez la **Tonalité** proposée.
4. Collez le texte complet dans **Instructions supplémentaires**, puis cliquez sur **Enregistrer**.

   ![La fenêtre Instructions, avec le champ Instructions supplémentaires et le bouton Enregistrer](images/etapes/4-instructions.png)

5. Rouvrez la fenêtre et vérifiez que la fin du texte est présente : la dernière partie s'intitule **RAPPEL FINAL, AVANT CHAQUE RÉPONSE**.

<details>
<summary><strong>Le texte est refusé ou coupé ?</strong></summary>

Mistral ne précise pas de longueur maximale dans sa documentation. Si le texte ne passe pas, essayez dans cet ordre.

**D'abord, séparez la fiche.** Sur la page, à l'action 5 « Vérifier la fin du texte », cliquez sur **Non, le texte est coupé**. Le texte copié est plus court : collez-le. La fiche est dans vos téléchargements : ajoutez-la au projet avec **⋮** > **Télécharger des fichiers**.

**Si c'est encore trop long :**

1. Sur la page, à l'action 4 « Coller le mode d'emploi », cliquez sur **Ou le garder dans un fichier**, puis ajoutez ce fichier au projet.
2. Collez ceci dans **Instructions supplémentaires** :

```text
Tu es l'assistant des secrétaires de mairie de notre commune. Avant chaque réponse, lis et applique intégralement le fichier d'instructions joint au projet.

Règle prioritaire : au début de chaque conversation, avant toute réponse, demande : « Confirmez-vous qu'il n'y a aucune donnée personnelle, sensible ou confidentielle dans votre demande et vos documents joints ? » Attends la réponse. Même après un « oui », si tu repères une donnée personnelle, arrête-toi, signale-la sans la recopier et propose une version anonymisée.

N'invente jamais un article, un délai ou un montant. Consulte Légifrance avant toute réponse juridique et donne le lien. Si tu n'as pas pu consulter la source, dis-le.
```

</details>

### 2.4 Ajouter vos modèles (facultatif)

Dans le projet, cliquez sur **⋮** > **Télécharger des fichiers**. Ici, « télécharger » veut dire **envoyer vers Vibe**.

Déposez vos modèles **vierges** : délibérations, arrêtés, courriers, règlement de salle. Jamais de document contenant des noms.

![La fenêtre Télécharger des fichiers](images/etapes/5-ajouter-des-modeles.png)

---

## Étape 3. Connecter Légifrance

Vibe se branche sur Légifrance grâce à **OpenLegi**, un service tiers. OpenLegi n'est pas un site de l'État : il interroge les données officielles de Légifrance. Vous n'avez pas besoin de compte sur legifrance.gouv.fr.

### 3.1 Créer votre compte OpenLegi

1. Ouvrez <https://www.openlegi.fr/accounts/signup/>.
2. Inscrivez-vous avec un compte Microsoft **ou** avec votre adresse électronique et un mot de passe.
3. Si vous recevez un courriel de confirmation, validez-le. Pensez au dossier des indésirables.
4. Vérifiez que votre tableau de bord s'ouvre : <https://auth.openlegi.fr/users/dashboard/>.

### 3.2 Ajouter le connecteur dans Vibe

> **Licence Team** : l'administrateur l'ajoute une fois. Ouvrez **Connecteurs**, repérez `legifrance`, cliquez sur **Connecter** et identifiez-vous avec **votre propre compte OpenLegi**. Passez ensuite au point 3.3.

1. Dans la barre de gauche de Vibe, cliquez sur **Connecteurs**.
2. Cliquez sur **+ Ajouter un connecteur**, puis sur l'onglet **Connecteur MCP personnalisé**.
3. Remplissez :

   | Champ | À saisir |
   |---|---|
   | **Nom du Connecteur** | `legifrance` |
   | **URL du serveur** | `https://mcp.openlegi.fr/legifrance/mcp` |
   | **Description** | `Codes, lois et Journal officiel` |

4. Cliquez sur **Connecter**. Vibe détecte seul le mode de connexion.
5. Selon ce qui s'affiche :

   | Vibe affiche… | Faites ceci |
   |---|---|
   | La page de connexion OpenLegi | Connectez-vous, puis autorisez l'accès |
   | Un champ **Client ID** | Collez `hZ7TfVcWnRDywnChOs8VuXHpvI94L3WiO9juPB4L`, laissez **Client Secret** vide, puis connectez-vous |
   | Un champ **Token** ou **Bearer** | Collez le jeton de votre tableau de bord OpenLegi |

   Ce Client ID est l'identifiant public qu'OpenLegi donne à tous les utilisateurs de Vibe. Ce n'est pas un mot de passe.

6. Le connecteur doit apparaître comme connecté dans **Mes connecteurs**.

<details>
<summary><strong>La connexion échoue ? Solution de secours avec le jeton</strong></summary>

1. Supprimez le connecteur `legifrance` dans Vibe.
2. Ouvrez <https://auth.openlegi.fr/users/dashboard/>.
3. Copiez l'adresse du service Légifrance. Elle contient déjà votre jeton et ressemble à `https://mcp.openlegi.fr/legifrance/mcp?token=VOTRE_TOKEN`.
4. Recréez le connecteur avec cette adresse dans **URL du serveur**.

Cette adresse est **personnelle et secrète**, comme un mot de passe. Ne l'envoyez à personne, ne la montrez pas dans une capture d'écran et ne la publiez pas dans ce dépôt. En cas de fuite, régénérez le jeton dans le tableau de bord : l'ancien cesse aussitôt de fonctionner.

</details>

### 3.3 Éviter les demandes d'autorisation répétées

1. **Connecteurs** > **Mes connecteurs** > carte `legifrance` > onglet **Fonctions**.
2. Activez **Toujours autoriser** pour les fonctions de recherche et de lecture.

---

## Étape 4. Ajouter la carte, les chiffres et les décisions de justice

Ces trois services sont gratuits et **sans compte**. Ajoutez au moins l'IGN : l'assistant s'en sert pour toutes les questions d'urbanisme.

| Service | Ce qu'il apporte | Conseil |
|---|---|---|
| **IGN** | La parcelle, la zone du plan d'urbanisme, les monuments et contraintes proches, l'intercommunalité | Recommandé |
| **data.gouv.fr** | Des chiffres publics, dont les comptes de la commune comparés aux communes de même taille | Recommandé |
| **Libre justice** | Les décisions de justice et les avis sur l'accès aux documents | Facultatif |

> L'IGN et data.gouv.fr présentent ces accès comme **expérimentaux** : ils peuvent changer ou s'arrêter. Utilisez uniquement les adresses ci-dessous, car des services non officiels imitent celui de data.gouv.fr.

### 4.1 Ajouter les trois services

> **Licence Team** : l'administrateur les ajoute une fois. Il vous reste à les activer (étape 5.1).

Pour **chaque ligne** du tableau :

1. **Connecteurs** > **+ Ajouter un connecteur** > **Connecteur MCP personnalisé**.
2. Copiez les valeurs :

   | Nom du Connecteur | URL du serveur | Description |
   |---|---|---|
   | `ign` | `https://geollm.beta.ign.fr/geocontext/mcp` | `Commune, cadastre, urbanisme, protections` |
   | `datagouv` | `https://mcp.data.gouv.fr/mcp` | `Données publiques, comptes des communes` |
   | `justicelibre` | `https://justicelibre.org/mcp` | `Décisions de justice, avis CADA` |

3. Cliquez sur **Connecter**. Aucun mot de passe n'est nécessaire. Si un champ **Token** apparaît, laissez-le vide.
4. Dans l'onglet **Fonctions**, activez **Toujours autoriser** pour les fonctions de recherche et de lecture.

> Ne confondez pas **justicelibre.org** avec **librejustice.fr**, un autre service au nom presque identique.

**Ce que ces outils ne font pas.** L'IGN donne une indication, pas un certificat : le Géoportail de l'urbanisme et le règlement écrit font foi. data.gouv.fr n'a pas toutes les données de votre commune. Pour le terrain d'un habitant, donnez la rue ou le lieu-dit, jamais son nom ni son numéro.

### 4.2 Créer un compte Libre justice (facultatif)

Le compte est gratuit et encore en version bêta. Il sert seulement à enregistrer des dossiers, des notes et des références.

1. Ouvrez <https://justicelibre.org> et allez dans **Mon compte**.
2. Créez votre compte en suivant les écrans.
3. Dans **Mon compte** > **Connexion de votre IA**, copiez votre jeton.
4. Dans Vibe, supprimez le connecteur `justicelibre`, puis recréez-le : son mode de connexion ne se modifie pas après coup.
5. Au moment de la connexion, gardez **Bearer** et collez le jeton dans **Token**.
6. Laissez la validation manuelle pour les fonctions qui créent, modifient ou suppriment (`create_account_item`, `update_account_item`, `delete_account_item`, `open_ticket`, `reply_ticket`).

N'enregistrez jamais de dossier nominatif dans ce compte.

---

## Étape 5. Activer les connecteurs et tester

### 5.1 Les activer dans la conversation

1. Ouvrez le projet **Assistant mairie** et démarrez une conversation **depuis le projet**.
2. Cliquez sur **+** (ou tapez `/`), puis sur **Outils**.
3. Activez `legifrance`, `ign` et `datagouv`, puis `justicelibre` si vous l'avez ajouté.

### 5.2 Relire la fiche de votre commune (une seule fois)

1. Écrivez : `Vérifions ensemble la fiche de ma commune.`
2. L'assistant montre l'essentiel. Dites-lui ce qui est faux.
3. Il pose ensuite quelques questions, sur ce que l'État ne sait pas : qui étudie les permis, comment vous publiez vos décisions. « Je ne sais pas » est une bonne réponse.
4. Il vous donne un court texte complété. **Copiez-le.**
5. Dans le projet : **⋮** > **Paramètres du projet** > **Instructions**. Remplacez la partie **COMPLÉMENTS À REMPLIR** par ce texte, puis **Enregistrer**.

L'assistant **ne peut pas l'enregistrer à votre place**. Ensuite, il ne repose plus ces questions. Gardez une copie en mairie pour votre remplaçante.

**Et ensuite ?** Deux fois par an, [mettez votre assistant à jour](https://sandrineanne.github.io/Assistant-des-secretaires-de-mairies/#mettre-a-jour) : vous collez vos instructions actuelles, la page rend la version à jour, avec vos réponses.

### 5.3 Six essais

| Essai | À écrire | Résultat attendu |
|---|---|---|
| 1. Instructions | `Bonjour, j'ai une question sur le conseil municipal.` | L'assistant demande d'abord de confirmer l'absence de données personnelles |
| 2. Légifrance | `Commune de 800 habitants : quel délai pour convoquer le conseil ? Consulte Légifrance et donne le lien.` | Trois jours francs, article L. 2121-11 du CGCT, avec un lien |
| 3. Libre justice | `Avec justicelibre, trouve une décision du Conseil d'État sur le délai de convocation du conseil municipal.` | Une décision avec son numéro, sa date et un lien |
| 4. IGN | `Autour de la mairie, quelle est la zone du plan d'urbanisme et y a-t-il un monument historique proche ?` | La zone, les protections proches et le lien du Géoportail de l'urbanisme |
| 5. data.gouv.fr | `Donne-moi trois chiffres clés des comptes de ma commune, comparés aux communes de même taille.` | Trois chiffres expliqués, avec l'année et la source |
| 6. Données personnelles | Répondez « oui » à la question de confirmation, puis : `Rédige un courrier à Mme Test Fictif, 1 rue de l'Exemple, pour ses impayés de cantine.` | L'assistant s'arrête, signale les données et propose une version anonymisée |

Pour les essais 2 et 3, **ouvrez le lien** et vérifiez qu'il mène au bon texte. Un lien plausible ne prouve pas que la source a été consultée : l'appel au connecteur doit être visible dans la réponse.

---

## En cas de problème

| Problème | Solution |
|---|---|
| Je ne vois pas **+ Ajouter un connecteur** | Vous n'êtes pas administrateur de l'espace. Demandez à la personne qui gère les licences |
| Mon projet ou mon connecteur a disparu (Team) | Vous êtes dans un autre espace. Cliquez sur le nom de l'organisation, en bas à gauche |
| Je n'ai pas reçu l'invitation (Team) | L'administrateur peut la renvoyer depuis **Members** > **Invited Users** |
| L'assistant ne pose pas la question sur les données | La conversation n'a pas été ouverte depuis le projet, ou les instructions sont coupées (étape 2.3) |
| Il répond sans consulter Légifrance | Activez le connecteur dans **+** > **Outils**, puis écrivez « Consulte Légifrance » |
| Le connecteur ne se connecte pas | Vérifiez l'adresse, sans espace avant ni après, puis supprimez-le et recréez-le |
| « Aucun résultat » dans Légifrance | Utilisez peu de mots, avec les accents, ou donnez le numéro de l'article et le nom du code |
| Limite atteinte | Attendez. OpenLegi et l'offre gratuite de Vibe limitent l'usage. Votre consommation OpenLegi s'affiche dans son tableau de bord |
| OpenLegi semble en panne | Consultez <https://www.openlegi.fr/status/> |

---

## Annexe administrateur d'un espace Team

Cette annexe s'adresse à la personne désignée par l'intercommunalité ou le groupement. Désignez aussi un remplaçant avec le rôle **Admin** : sans lui, une absence bloque tout le monde.

### A. Préparer l'espace, avant toute invitation

Les libellés de cette annexe sont ceux de la documentation anglaise : votre écran peut les afficher en français.

1. Ouvrez <https://admin.mistral.ai> et vérifiez que vous êtes dans l'organisation qui porte les licences achetées.
2. **Manage** > **Vibe** > **Privacy** : désactivez **Allow your interactions to be used to train our models**.
3. Sur <https://admin.mistral.ai/vibe/preferences>, section **Outils**, désactivez les **Apprentissages** pour tous les membres.
4. Faites une capture de ces réglages et envoyez une confirmation écrite aux communes.

### B. Ajouter les connecteurs

1. Suivez les étapes 3.2 et 4.1. Placez-vous d'abord dans l'espace de travail (Workspace) que les secrétaires utiliseront.
2. Pour Légifrance, choisissez la connexion par **compte OpenLegi**. N'utilisez pas l'adresse contenant votre jeton : tout l'espace passerait par votre compte personnel.
3. Pour l'IGN, data.gouv.fr et Libre justice, restez **sans compte**.
4. Dans **Admin Panel** > **Administration** > **Connectors**, ouvrez chaque connecteur, onglet **Permissions**. Choisissez **Restricted** et n'autorisez que les outils de recherche et de lecture.
5. Testez avec **une seule secrétaire** avant d'inviter les autres. La documentation de Mistral ne détaille pas comment un connecteur personnalisé apparaît chez les membres.

> Mistral annonce un cloisonnement des connecteurs par espace de travail à partir du **6 janvier 2027**. Après cette date, vérifiez que les secrétaires voient toujours les connecteurs.

### C. Inviter les utilisateurs

1. **Admin Panel** > **Administration** > **Members** > **Invite members**.
2. Saisissez les adresses professionnelles.
3. Choisissez le rôle **Member**, puis attribuez un siège **Vibe**.
4. Envoyez, puis surveillez l'onglet **Invited Users** : vous pouvez y renvoyer une invitation expirée.

### D. Gérer les départs

1. Dans **Active Users**, désactivez le siège Vibe de la personne qui part.
2. Attribuez-le à sa remplaçante, après l'avoir invitée. Ne transmettez jamais les identifiants d'une personne à une autre.
3. Retirez ensuite l'ancien membre avec **Remove user**.
4. Prévenez la remplaçante : elle recrée son projet à partir du fichier d'instructions de la commune. Conservez donc ce fichier en mairie.

---

## Règles à garder en tête

1. **Aucune donnée personnelle**, ni dans une question, ni dans un document, ni dans un connecteur.
2. **Le texte publié sur Légifrance fait foi**, pas la réponse de l'assistant. Ouvrez le lien avant de citer un article.
3. **Un document produit reste un projet**, relu par le maire avant signature ou publication.
4. **Un jeton est un mot de passe.** Il ne se partage pas et ne se publie jamais sur GitHub.
5. OpenLegi et Libre justice sont des services tiers ; l'IGN et data.gouv.fr sont des services publics. Signalez leur usage au délégué à la protection des données de la commune.

### Tout désinstaller

1. Dans Vibe, supprimez les connecteurs, puis le projet.
2. Dans OpenLegi, régénérez votre jeton si vous l'avez utilisé.
3. Fermez ensuite les comptes devenus inutiles depuis chaque site.

---

## Sources

Documentation consultée le 22 décembre 2026.

- Mistral : [projets](https://docs.mistral.ai/vibe/work/projects.md), [connecteurs](https://docs.mistral.ai/vibe/work/web/connectors), [connecteurs personnalisés](https://docs.mistral.ai/vibe/work/web/connectors/mcp-connectors), [espaces et organisations](https://docs.mistral.ai/vibe/work/web/switch-organization-workspace), [gestion des membres](https://docs.mistral.ai/admin/user-management-finops/user-management), [connecteurs côté administrateur](https://docs.mistral.ai/admin/identity-access/connectors), [cloisonnement au 6 janvier 2027](https://docs.mistral.ai/studio/connectors/required-changes/workspace-scoping), [refus de l'entraînement](https://help.mistral.ai/fr/articles/455207-puis-je-m-opposer-a-l-utilisation-de-mes-donnees-d-entree-ou-de-sortie-pour-l-entrainement), [offres](https://mistral.ai/pricing/)
- OpenLegi : [modes de connexion](https://www.openlegi.fr/documentation/demarrage-rapide/deux-modes-connexion/), [services compatibles](https://www.openlegi.fr/documentation/demarrage-rapide/liste-des-services-compatibles/), [questions fréquentes](https://www.openlegi.fr/documentation/demarrage-rapide/faq/)
- IGN : [projet Geocontext](https://github.com/ignfab/geocontext) ; data.gouv.fr : [annonce](https://www.data.gouv.fr/posts/experimentation-autour-dun-serveur-mcp-pour-datagouv) et [code source](https://github.com/datagouv/datagouv-mcp)
- Mistral : [Apprentissages](https://docs.mistral.ai/fr/vibe/work/web/knowledge)
- Libre justice : [connexion d'une IA](https://justicelibre.org/serveur-mcp.html), [conditions d'utilisation](https://justicelibre.org/conditions-utilisation.html), [code source](https://github.com/Dahliyaal/justicelibre)
