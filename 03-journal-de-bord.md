# Journal de bord — AIE / VGE / SGE

**Vision 2026 · ID 01 · Projet clos · Archive technique retrouvée**

Ce journal rassemble les décisions et propositions retrouvées dans le registre, la synthèse de clôture et les échanges disponibles. Les conversations de conception ne sont pas toutes accessibles. Les choix de janvier–février sont regroupés par période, sans leur attribuer un ordre précis.

## Janvier–février 2026 · Conception

| Élément retenu | Portée connue | Point resté ouvert |
|---|---|---|
| Radar social | Collecter des signaux à examiner. | Sources et règles de sélection. |
| Data Core | Regrouper les informations utiles au classement. | Schéma et technologie de stockage. |
| Cockpit Notion | Offrir un espace de pilotage. | Écrans, permissions et synchronisation. |
| Validation humaine | Garder une personne responsable de la décision. | Étape exacte, motif de refus et gestion des révisions. |
| Génération vidéo | Préparer un contenu vidéo. | Outil et exigences de qualité. |
| Landing page Shopify | Prévoir une page de présentation commerciale. | Modalités de création et de publication. |

Source : registre Vision 2026, ligne 01. Le niveau de preuve indiqué est « Conversation ». Les six éléments décrivent le périmètre envisagé.

## 10 octobre 2026 · Bilan des projets 2026

Le bilan rattache explicitement AIE à l’e-commerce automatisé et mentionne les agents, le Data Core, Notion, Shopify et la génération de contenus. Il indique que le parcours a été défini, sans confirmer son exécution. Cette mention est une synthèse rétrospective. Elle ne permet pas de dater les choix techniques individuels.

## Décembre 2026 · Relecture de clôture

- **Registre, état au 6 décembre.** Le projet est classé en conception. Le registre propose d’archiver l’architecture, de définir un test complet et d’arbitrer entre GO et pause.
- **Synthèse de clôture.** La synthèse propose de vérifier si un essai complet a eu lieu et suggère une pause à défaut de preuve.
- **Première fiche locale.** Une proposition de test relie un signal fictif à un brouillon Shopify après validation humaine. La pause suggérée dans cette fiche reste une recommandation intermédiaire.

## Décembre 2026 · Décision finale du porteur

Lors du premier bilan, le porteur indique que le projet a été clos sans implémentation. La découverte ultérieure du code précise ce constat. Cette confirmation remplace la proposition de pause. La date effective de l’arrêt et sa cause précise ne sont pas documentées.

Le porteur demande de conserver trois documents Markdown en local et sur GitHub. Il confirme le dépôt public vide [E-com-agent-](https://github.com/notmillions/E-com-agent-) avec tiret final. Il demande aussi d’appliquer le même format aux autres projets clos sans implémentation, dans l’ordre du registre.

## Après la clôture · Redécouverte de ecom-aggs

Le porteur retrouve le dossier source et demande sa publication. Le fichier [project-package.md](docs/project-package.md) porte la date du 13 juin 2026. Cette date renseigne la génération du dossier. Elle ne permet pas de dater la fin du projet.

La [page web](workspace/app/page.tsx) et les outils Python attestent un début technique. Les fichiers de sprint et de cadrage comportent encore des champs à remplir. Aucun historique Git ne figure dans la copie reçue. Le premier commit d’import documente la récupération du code, sans reconstituer artificiellement des commits de juin.

**Décision révisée :** conserver le statut clos, archiver le socle généré et distinguer les fonctionnalités envisagées du code retrouvé. Les caches Python, les sessions de travail, les journaux du générateur et la configuration locale de l’éditeur restent hors du dépôt public.

## Règle de clôture réutilisable

Pour chaque projet dont la clôture sans implémentation est confirmée, conserver les trois pièces suivantes :

1. **Plan global** — problème, solution, PRD, architecture, sprints et feuille de route conditionnelle.
2. **Post-mortem** — résultat, erreurs de cadrage, limites des preuves et leçons réutilisables.
3. **Journal de bord** — décisions connues, propositions, sources, incertitudes et décision finale.

Distinguer les travaux réalisés des scénarios de reprise. Conserver les trois pièces localement et les publier sur le dépôt confirmé du projet. Traiter un seul ID à la fois.

## Sources de l’archive

- Vision_Registre_2026(1).xlsx, onglet Registre, ligne 01.
- Vision_Synthese_Cloture_2026.md, entrée 01.
- Inventaire_Vision_2026.md et fiche initiale Clôture 01.md.
- Échange de clôture avec le porteur du projet, confirmation du statut et de la destination GitHub.

[Plan global](README.md) · [Post-mortem](02-post-mortem.md)

### Vérification des conversations

- **Bilan des projets 2026**, 10 octobre 2026. La rubrique sur l’e-commerce automatisé confirme le périmètre d’AIE.
- **Préparer la clôture annuelle**, décembre 2026. Les échanges reprennent le classement en conception et le regroupement des trois sigles.
- **Importer données d’un autre compte**, 15 mars 2026. Ce fil indique qu’un export en trois parties a été reçu. Les pièces jointes ne sont pas lisibles depuis cette session. Cette référence renseigne la provenance de l’historique uniquement.

Aucun fil original de janvier ou février 2026 n’apparaît dans l’historique accessible, archives comprises. Le contenu des échanges de conception reste à vérifier sur l’export original. Les trois fils ci-dessus sont postérieurs à la conception.
