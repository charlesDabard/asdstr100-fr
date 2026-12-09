# Benchmark

Aucun effet n'est mesuré pour cette version. Cette page décrit le protocole, les métriques et les limites. Le dépôt ne publie aucun chiffre qui ne peut pas être recalculé depuis les fichiers bruts.

## Question

Le skill améliore-t-il la lisibilité d'un texte technique français sans perdre de fait, de chiffre, de condition ou de réserve ?

## Conditions

Deux conditions, sur les mêmes tâches :

- **Sans skill** : le modèle reçoit la tâche et répond normalement.
- **Avec skill** : le modèle reçoit la tâche, le contenu de `SKILL.md` et la consigne d'appliquer le skill.

Une seule génération par cellule. C'est une mesure de tirage, pas une mesure d'effet. Ne pas conclure d'une différence sur une seule génération.

## Tâches

Huit tâches, chacune avec un texte source et une consigne :

1. Réécrire un message d'erreur ambigu.
2. Réécrire une description d'outil destinée à un agent.
3. Réécrire une instruction entre deux agents.
4. Réécrire une procédure de déploiement.
5. Réécrire un paragraphe de README.
6. Réécrire un rapport d'état de job.
7. Réécrire une consigne de sécurité.
8. Corriger la typographie et les nombres d'un paragraphe.

Les textes sources sont dans `evals/tasks/` quand ils sont ajoutés. Une tâche sans source vérifiable ne compte pas.

## Métriques

1. **Écarts de linter pour 100 mots.** Compter avec `python3 scripts/fr_lint.py --json`. Mesure la forme, pas le sens.
2. **Conservation des faits.** Un juge aveugle compare la source et la réécriture. Il note chaque fait, chiffre, condition, étape et réserve. Toute perte est un échec.
3. **Préférence aveugle.** Un juge aveugle compare les deux réécritures, dans les deux ordres. Il choisit la plus claire et la plus utile. L'ordre est tiré au hasard.

## Juges

Le juge ne doit pas être le modèle qui a produit la réécriture. Un juge différent par famille de modèles réduit le biais. Le nom du juge et sa version se notent avec chaque résultat.

## Procédure

1. Copier les sorties dans `evals/results/raw/<modele>__<condition>__<tache>.md`.
2. Lancer le linter sur chaque fichier et stocker le JSON à côté.
3. Faire juger la conservation des faits et la préférence par un juge aveugle.
4. Écrire les résultats dans `evals/results/RESULTS.md`, avec les fichiers bruts et la commande de recalcul.
5. Ne publier un chiffre que si `evals/check_numbers.py` peut le recalculer depuis les fichiers bruts.

## Limites

- Une génération par cellule mesure un tirage, pas un effet.
- Le score de linter mesure la forme. Un texte peut être propre et vide.
- Le juge peut préférer le style, pas la clarté.
- Le français emploie 20 % de mots supplémentaires pour le même contenu. Une comparaison mot à mot entre les deux langues n'a pas de sens.
- Le protocole ne mesure pas la compréhension par un agent en conditions réelles. Il mesure une préférence et une conservation de faits.

## Statut

Version `0.1.0` : protocole écrit, grille de tâches à compléter, aucun résultat publié. Le README le dit. Un badge sans données serait une affirmation, pas une mesure.
