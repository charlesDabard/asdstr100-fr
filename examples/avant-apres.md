# Avant / après

Les textes « avant » sont volontairement mauvais. Ils servent à montrer la règle, pas à être copiés. Les textes « après » conservent les faits, les chiffres et les réserves.

## 1 · Message d'erreur

**Avant**

> Une erreur inattendue est malheureusement survenue lors de la tentative de connexion. Veuillez vous assurer que vos identifiants ont été correctement configurés avant de réessayer.

**Après**

> La connexion a échoué. Le mot de passe peut être incorrect. Vérifier `DB_PASSWORD`, puis réessayer.

**Règles appliquées** : nominalisation (« lors de la tentative de »), passif (« est survenue »), formule d'appel (« veuillez vous assurer »), temps composé (« ont été configurés »), phrase de 28 mots.

**Ce qui ne change pas** : la cause reste incertaine. « Peut être incorrect » conserve la réserve de la source. La réécriture n'affirme pas que le mot de passe est faux.

## 2 · Description d'outil

**Avant**

> Cet outil est conçu pour permettre aux utilisateurs de synchroniser de manière transparente l'état entre les différents backends configurés, et il peut résoudre automatiquement les conflits selon la stratégie définie.

**Après**

> L'outil synchronise l'état entre les backends configurés. Si un conflit apparaît, il lit la stratégie configurée. Si la stratégie autorise la résolution automatique, l'outil peut résoudre le conflit. Sinon, il signale le conflit pour une relecture.

**Règles appliquées** : nominalisation (« est conçu pour permettre »), valorisation (« de manière transparente »), phrase de 30 mots, deux instructions dans une phrase.

**Ce qui ne change pas** : « peut résoudre » reste « peut résoudre ». La stratégie conditionne la résolution, comme dans la source.

## 3 · Instruction entre agents

**Avant**

> Une fois que le job amont aura terminé et en supposant qu'aucune erreur n'ait été levée, l'agent aval devrait procéder à la consommation de l'artefact de sortie, étant entendu que des artefacts partiels sont parfois produits en cas de timeout.

**Après**

> Attendre la fin du job amont sans erreur. Lire l'artefact de sortie. Un timeout peut produire un artefact partiel.

**Règles appliquées** : subjonctif (« n'ait été levée »), conditionnel (« devrait »), nominalisation (« procéder à la consommation »), participe présent (« étant entendu »), passif (« sont produits »), phrase de 37 mots.

**Ce qui ne change pas** : « parfois » devient « peut ». La réserve sur l'artefact partiel reste. Aucune vérification supplémentaire n'est ajoutée, parce que la source ne la demande pas.

## 4 · Procédure

**Avant**

> Afin de pouvoir déployer le service, vous devez tout d'abord vous assurer que l'ensemble des variables d'environnement ont bien été configurées, puis vous pouvez déclencher un nouveau build qui devrait ensuite prendre en compte les dernières modifications.

**Après**

> 1. Vérifier que toutes les variables d'environnement sont configurées.
> 2. Lancer une nouvelle compilation.
> 3. La compilation devrait utiliser les dernières modifications.

**Règles appliquées** : « afin de pouvoir », « vous devez », « l'ensemble des », temps composé (« ont été configurées »), anglicisme (« build »), phrase de 35 mots, enchaînement « puis ».

**Ce qui ne change pas** : le conditionnel de l'étape 3 reste, parce que la source dit « devrait prendre en compte ». C'est une réserve, pas une instruction. La règle de forme cède devant la fidélité.

## 5 · Prose de README, mode souple

**Avant**

> Notre couche de cache est conçue pour s'intégrer de manière transparente dans votre stack existante, avec une friction minimale et sans verrouillage fournisseur; elle exploite la similarité sémantique pour réduire drastiquement les cache misses qui affectent traditionnellement les charges de travail LLM.

**Après**

> Notre couche de cache s'intègre dans votre stack existante sans verrouillage fournisseur. Elle utilise la similarité sémantique pour réduire les cache misses des charges de travail LLM.

**Règles appliquées** : valorisation (« de manière transparente », « friction minimale », « drastiquement »), point-virgule, nominalisation (« est conçue pour s'intégrer »), phrase de 36 mots.

**Ce qui ne change pas** : la promesse reste une promesse. Aucun chiffre de réduction n'est ajouté. Le terme « cache miss » reste, c'est du jargon du domaine.

## 6 · Statut de job

**Avant**

> Le job a été exécuté avec succès, mais il est important de noter que certains enregistrements ont été ignorés en raison du fait que leur format était potentiellement invalide.

**Après**

> Le job a réussi. Certains enregistrements ont été ignorés. Leur format est peut-être invalide.

**Règles appliquées** : passif (« a été exécuté »), formule d'importance (« il est important de noter »), locution (« en raison du fait que »), adverbe (« potentiellement »), phrase de 26 mots.

**Ce qui ne change pas** : les deux passés composés restent. Un rapport d'état décrit des événements passés, la règle 3.4 vise les procédures. La réserve « peut-être » reste.

## 7 · Condition avant commande

**Avant**

> Sauvegarder le fichier s'il existe.

**Après**

> Si le fichier existe, le sauvegarder.

**Règle appliquée** : la condition précède la commande.

**Ce qui ne change pas** : l'action et la condition sont identiques.

## 8 · Typographie et nombres

**Avant**

> Erreur: le fichier "config.json" pèse 2.5 Mo et le serveur répond en 10s.

**Après**

> Erreur : le fichier « config.json » pèse 2,5 Mo et le serveur répond en 10 s.

**Règles appliquées** : espace avant le deux-points, guillemets français, virgule décimale, espace entre la valeur et l'unité.

**Ce qui ne change pas** : les valeurs, le nom du fichier et l'unité.
