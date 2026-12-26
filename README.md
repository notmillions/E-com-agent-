# AIE / VGE / SGE — Plan global

**Vision 2026 · Projet 01 · Clos · Socle technique retrouvé, parcours commercial non démontré**

Le projet visait à transformer un signal social en contenu vidéo et en page Shopify sous contrôle humain. L’archive retrouvée contient le point de départ technique de l’application. Les étapes commerciales décrites dans le PRD restent à réaliser ou à documenter.

## Ce que contient le dépôt

| Emplacement | Contenu vérifiable |
|---|---|
| [workspace/app](workspace/app) | Une page d’accueil statique intitulée « ecom_aggs », une mise en page et les styles de base. |
| [workspace/package.json](workspace/package.json) | Next.js 15, React 19, TypeScript, Tailwind et Vitest. Les versions déclarées utilisent des plages de compatibilité. |
| [agents](agents) et [scripts](scripts) | Outils Python de sélection et d’évaluation des agents de développement et contrôle de la configuration MCP. |
| [docs](docs) et [tasks](tasks) | Modèles de conception issus du générateur. Le [dossier de cadrage](docs/project-package.md) est daté du 13 juin 2026. Le [sprint](tasks/current-sprint.md) reste à renseigner. |

## Examiner le socle web

Depuis la racine du dépôt, avec Node.js et npm installés :

```sh
cd workspace
npm install
npm run dev
```

Ouvrir l’adresse locale affichée par Next.js. Le résultat attendu est une page d’accueil portant le nom du projet. Pour contrôler le code, lancer séparément `npm run typecheck`, `npm run lint`, `npm test` et `npm run build` dans ce même dossier. L’archive ne fournit pas de fichier de verrouillage npm. Le [test existant](workspace/tests/smoke.test.ts) vérifie seulement que Vitest peut exécuter une assertion vraie.

Les fichiers du générateur et les modèles sont conservés pour retracer le point de départ. Le PRD et les sprints qui suivent sont des propositions de reprise.

[Retour d’expérience](02-post-mortem.md) · [Journal des décisions](03-journal-de-bord.md)

## Contexte retrouvé dans les bilans

Le bilan du 10 octobre décrit un projet d’e-commerce automatisé nommé AIE. Il associe les agents au Data Core, à Notion, à Shopify et à la génération de contenus. Le registre de décembre précise les éléments du parcours : repérage sur les réseaux sociaux, classement, génération vidéo et page de vente, avec une personne responsable de la validation. La découverte du socle web précise le bilan initial. Aucun raccordement de ces composants métier n’a été retrouvé dans le code examiné.

Les sources consultées ne donnent pas la signification précise des trois sigles, la répartition des rôles entre agents ni les règles de classement. Le plan ci-dessous propose des choix pour ces points encore ouverts. [Voir les sources et leurs limites](03-journal-de-bord.md#sources-de-larchive).

## Problématique

Un signal repéré sur les réseaux sociaux peut donner une idée de produit. Entre cette observation et une page de vente, il faut retrouver la source, juger la pertinence de l’idée, rédiger une offre et préparer des contenus cohérents. Si chaque étape utilise un support différent, comment vérifier que la page et la vidéo correspondent bien à ce qu’une personne a approuvé ?

## Solution envisagée

Réunir les informations d’une idée dans une fiche unique. Un opérateur examine le signal, le classe et décide de la suite dans Notion. La vidéo et la page Shopify reprennent la même version de la fiche. L’opérateur peut remonter de chaque livrable à la décision qui l’a autorisé.

## PRD — Ce que le premier pilote devrait prouver

**Utilisateur.** Une personne qui sélectionne et prépare des offres e-commerce. Son objectif est de pouvoir examiner une idée et obtenir un brouillon exploitable sans perdre la trace de ses choix.

| Besoin | Comportement attendu | Critère d’acceptation proposé |
|---|---|---|
| Retrouver une idée | Conserver la source, la date, le signal et un identifiant stable. | Deux imports du même signal donnent une seule fiche. |
| Comprendre le classement | Afficher le motif de sélection et les informations manquantes. | L’opérateur peut expliquer le classement à partir de la fiche. |
| Garder la décision humaine | Permettre de valider, refuser ou demander une révision. | Seule la version validée déclenche la génération. |
| Vérifier le résultat | Associer la vidéo et la page à la version retenue. | Le brouillon contient la vidéo attendue et reste privé. |
| Reprendre après erreur | Afficher l’étape en échec et permettre une nouvelle tentative. | Une relance ne crée pas de deuxième page. |

Le pilote se limite à un signal fictif, une offre et une boutique de test. L’achat média, les paiements, la publication automatique et la gestion de plusieurs boutiques sont hors périmètre.

## Architecture proposée

Le registre cite les composants et la validation humaine. L’ordre des échanges, les états et les protections ci-dessous sont des propositions pour une éventuelle reprise.

| Composant | Responsabilité | Sortie |
|---|---|---|
| Radar social | Collecter une observation et sa provenance. | Signal normalisé |
| Data Core | Dédupliquer, classer et versionner la fiche. | Identifiant et version |
| Cockpit Notion | Présenter les éléments à examiner et recueillir la décision humaine. | Décision datée pour une version donnée |
| Génération vidéo | Produire un aperçu à partir du contenu approuvé. | Référence vidéo ou erreur |
| Shopify | Créer ou mettre à jour une page de présentation en brouillon. | Identifiant du brouillon |

Le Data Core conserverait l’état de référence. Une modification de l’offre annulerait la validation précédente. Chaque tentative serait identifiée par la fiche, sa version et l’étape demandée. Si la vidéo échoue, l’opérateur pourrait reprendre cette étape sans réimporter le signal.

## Roadmap d’implémentation hypothétique

| Sprint | Travail envisagé | Condition de passage |
|---|---|---|
| 0 · Cadrage | Choisir un cas concret, écrire la fiche et simuler le parcours à la main. | L’opérateur sait dire pourquoi il accepte ou refuse l’idée. |
| 1 · Collecte | Relier le radar au Data Core et afficher la fiche dans Notion. | Une seconde ingestion retrouve la même fiche. |
| 2 · Validation | Enregistrer la décision et produire un aperçu vidéo après accord. | Une fiche en attente ou modifiée reste bloquée. |
| 3 · Livraison | Relier la vidéo au brouillon Shopify et tester la reprise après erreur. | Une seule page privée est créée et la trace est complète. |

## Test de bout en bout proposé

Importer un signal fictif deux fois. Vérifier qu’une seule fiche apparaît dans Notion et qu’aucune vidéo n’est lancée. Valider la fiche, générer la vidéo, puis simuler une interruption lors de la création de la page. Relancer et vérifier qu’un unique brouillon Shopify contient la bonne vidéo. À partir du brouillon, retrouver la validation et la source initiale.

**Preuves à conserver en cas de reprise** — fiche anonymisée, décision datée, identifiants de la vidéo et du brouillon, résultat de la relance. Ce test n’a pas été exécuté. Toute reprise nécessiterait une nouvelle décision.
