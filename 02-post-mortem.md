# Retour d’expérience — AIE / VGE / SGE

**Projet clos au stade du socle technique.** La page d’accueil existe. Aucun parcours intégré de vente n’est démontré par l’archive. La valeur de la solution pour un opérateur reste inconnue.

## Ce que la découverte du code change

Le générateur a produit une application Next.js et des outils de développement. Dans la page retrouvée, l’utilisateur peut lire le nom du projet. Il ne peut ni examiner un signal ni approuver une offre. Le test fourni réussirait même si la page disparaissait, car il compare deux valeurs constantes.

**Leçon pour un prochain projet.** À la première livraison, faire dépendre la réussite du test d’une action observable. Par exemple, soumettre une fiche fictive et vérifier que son refus empêche la génération. Conserver le commit et le résultat du test avec le bilan.

## Où le projet s’est arrêté

Le dossier décrit comment repérer un signal, le classer, faire intervenir une personne et préparer deux contenus commerciaux. Il ne contient pas d’exemple retraçant le passage d’une observation à une décision, puis à un livrable. Le point de rupture observable se situe entre la conception et le premier essai.

Les sources disponibles ne précisent pas pourquoi le développement n’a pas commencé. Elles ne permettent pas d’attribuer l’arrêt à un problème technique, au budget ou à une personne. Les erreurs ci-dessous concernent le cadrage que l’on peut relire aujourd’hui.

## Comment lire les bilans successifs

En octobre, le bilan indiquait que le concept et le parcours étaient définis, avec une exécution complète non confirmée. En décembre, le registre demandait encore de vérifier si un test avait eu lieu. La première clôture indiquait une absence totale de code. La découverte de la page générée corrige cette appréciation. Le parcours métier reste sans preuve. Le délai entre ces constats montre l’intérêt de consigner séparément la dernière décision de conception, le premier essai et la décision d’arrêt.

## Erreurs de cadrage et leçons

### 1. Avoir détaillé plusieurs intégrations avant d’établir l’utilité d’une fiche

Le radar, le stockage, Notion, la vidéo et Shopify formaient déjà un périmètre important. Pourtant, une fiche remplie à la main aurait suffi pour examiner la première hypothèse : l’opérateur dispose-t-il des informations nécessaires pour choisir une offre ?

**Règle pour la suite.** Avant de connecter un outil, faire traiter un exemple à une personne. Consigner ce qui l’a aidée à décider et ce qui lui a manqué.

### 2. Avoir laissé la validation humaine trop vague

Le principe de validation est explicite. Son objet précis et le comportement à adopter si l’offre change ne sont pas établis. Une vidéo pourrait alors reprendre une promesse différente de celle examinée.

**Règle pour la suite.** Définir dès le cadrage ce qui est approuvé, par qui et pour quelle version. Prévoir un cas de refus et un cas de modification.

### 3. Avoir laissé le critère de réussite arriver trop tard dans la documentation

Le registre de clôture demande encore de définir le test complet. Sans résultat attendu dès le départ, il est difficile de savoir à quel moment le premier essai est suffisant pour décider de continuer.

**Règle pour la suite.** Écrire avant le premier sprint une entrée, une sortie observable et une condition d’arrêt. Pour ce projet, le premier résultat utile aurait été une décision argumentée sur un signal, avant toute génération vidéo.

## Ce qui mérite d’être conservé

La décision humaine et la traçabilité de l’offre sont les deux idées réutilisables. Elles peuvent être testées avec une simple fiche et un brouillon. La [roadmap](README.md) documente une reprise possible si un besoin concret réapparaît.

## Conclusion

Le projet est clos. Aucun résultat commercial, gain de temps ou échec technique ne peut être déduit de cette absence d’implémentation. La leçon à appliquer au prochain projet est de produire une preuve de valeur sur un exemple avant d’élargir l’architecture.
