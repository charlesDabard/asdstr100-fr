---
description: "Simplifie et réécrit un texte, ou la réponse précédente, en français technique contrôlé clair et sans ambiguïté. Usage: /simplifie [texte]"
argument-hint: "[texte à simplifier]"
---

Applique le skill `francais-controle` et réécris le texte cible en **français technique contrôlé**.

Si du texte suit la commande, réécris ce texte : $ARGUMENTS

Sinon, réécris ta réponse précédente.

Règles à appliquer :

1. Une instruction fait 20 mots au maximum. Une description fait 25 mots au maximum.
2. Une instruction par phrase. Un seul niveau de subordination.
3. La condition précède la commande.
4. Pas de point-virgule. Pas de tiret cadratin ni de tiret demi-cadratin.
5. Quatre formes verbales : infinitif présent, infinitif d'ordre, présent, futur.
6. Pas de subjonctif, pas de conditionnel, pas de passé composé dans une procédure.
7. Pas de participe présent, pas de gérondif.
8. Voix active. Le passif sans agent reste toléré. Le passif avec agent est interdit.
9. Pas de nominalisation, pas de verbe support.
10. Pas d'adverbe d'intensité vide, pas de mot de valorisation non mesurable.
11. Un mot, un sens. Un terme, une graphie, du début à la fin.
12. Pas d'anglicisme quand un équivalent français courant existe.
13. Typographie française : espaces avant « : », « ; », « ! », « ? », guillemets français, accents sur les majuscules, virgule décimale.
14. Garder les articles, le mot « que » et les prépositions. Pas de style télégraphique.

Garde tous les faits, tous les chiffres, toutes les commandes, tous les chemins et toutes les réserves qui portent une information. Change la forme, pas le contenu. N'ajoute aucune information. Ne supprime aucune étape.

Si une forme plus courte perd une précision nécessaire, garde la forme longue et ajoute une ligne `Conservé tel quel:` qui nomme la précision perdue.

Rends le texte réécrit seul. Si l'utilisateur demande le détail, rends un tableau avant/après avec la règle violée.
