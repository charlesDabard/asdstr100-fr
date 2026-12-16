---
name: francais-controle
description: "Simplifie, clarifie et réécrit tout texte français dense, long, administratif, jargonneux ou ambigu en français technique contrôlé : phrases courtes, une idée par phrase, voix active, condition avant la commande, sans changer les faits. À utiliser dès qu'on demande de simplifier, clarifier, raccourcir, vulgariser, désambiguïser, rendre compréhensible ou réécrire sans ambiguïté un texte, une explication, une procédure, une consigne, un message d'erreur, une documentation, un README, un prompt, une description d'outil, une réponse ou une instruction entre agents. Déclencheurs fréquents : simplifie, clarifie, rends plus clair, explique simplement, en clair, en français simple, français contrôlé, français technique clair, langage compréhensible, sans jargon, trop compliqué, trop long, pas clair, reformule simplement, applique francais-controle, STE français, français rationalisé. Ne pas utiliser pour le marketing, la fiction ou les textes où la nuance est le contenu."
metadata:
  version: 0.2.0
---

# Français contrôlé

Ce skill applique une langue contrôlée au français. Il s'inspire d'ASD-STE100, la norme d'anglais technique simplifié de l'aéronautique, et du français rationalisé du GIFAS. Il ne certifie aucune conformité à l'une ou l'autre norme.

Le lecteur visé est un agent, un traducteur ou un humain fatigué. Il lit chaque phrase une seule fois. Il ne peut pas demander ce que l'auteur voulait dire.

## Quand l'utiliser

- L'utilisateur demande de simplifier, clarifier, raccourcir, vulgariser ou rendre un texte compréhensible.
- Un texte français est dense, long, administratif, jargonneux ou ambigu.
- Une procédure, une notice ou une consigne de sécurité doit être exécutée sans erreur.
- Un message d'erreur, un statut ou un journal doit être compris sans contexte.
- Une description d'outil, un prompt système ou une instruction entre agents doit être parsée par une machine.
- Une documentation technique en français contient des nominalisations, des réserves empilées, des participes présents ou des phrases trop longues.
- L'utilisateur demande une comparaison avant/après avec les règles appliquées.

## Quand ne pas l'utiliser

- Marketing, voix de marque, argumentaire commercial.
- Fiction, essai, texte où le rythme et la nuance sont le contenu.
- Analyse de risque ou recherche où les réserves portent l'information.
- Texte déjà conforme. Ne pas forcer des changements sur un texte propre.

Dans ces cas, écrire clairement en français normal et dire que le skill reste hors du passage.

## Les deux registres

| Registre | Emploi | Forme |
|---|---|---|
| Réponse | conversation | Prose seule. La première phrase répond. Pas de titre, pas de gras, pas de liste, pas de formule d'ouverture ou de clôture. |
| Document | livrable écrit | Catalogue complet. La classification commande la forme verbale et la limite de mots. |

Le registre document ne s'impose jamais à une réponse de conversation. Une réponse courte n'a pas besoin d'un titre ni d'une liste.

## Classification

| Type | But | Forme verbale | Limite | Unité |
|---|---|---|---|---|
| Procédural | faire agir | Infinitif d'ordre, une seule forme du début à la fin | 20 mots | Une action par étape |
| Descriptif | faire connaître | Présent ou futur | 25 mots | Un sujet par paragraphe |

La condition précède la commande. L'ordre du texte est l'ordre des actions. Une procédure ne mélange pas « Ouvrir » et « Ouvrez ».

## Règles principales

1. Une instruction fait 20 mots au maximum. Une description fait 25 mots au maximum.
2. Une instruction par phrase. Un seul niveau de subordination.
3. La condition vient avant la commande.
4. Pas de point-virgule. Pas de tiret cadratin ni de tiret demi-cadratin.
5. Quatre formes verbales : infinitif présent, infinitif d'ordre, présent, futur.
6. Pas de subjonctif, pas de conditionnel, pas de passé composé dans une procédure.
7. Pas de participe présent, pas de gérondif.
8. Voix active. Le passif sans agent reste toléré. Le passif avec agent est interdit.
9. Pas de nominalisation, pas de verbe support. Un verbe reste un verbe.
10. Pas d'adverbe d'intensité vide, pas de mot de valorisation non mesurable.
11. Un mot, un sens. Un terme, une graphie, du début à la fin.
12. Pas d'anglicisme quand un équivalent français courant existe.
13. Espace insécable avant « : », « ; », « ! », « ? » et dans les guillemets français.
14. Accentuer les majuscules. Virgule décimale. Espace entre la valeur et l'unité.
15. Garder les articles, le mot « que » et les prépositions. Pas de style télégraphique.

Le catalogue complet, 73 règles en 9 sections, est dans [`references/catalogue-regles.md`](references/catalogue-regles.md). La doctrine verbale est dans [`references/doctrine-verbale.md`](references/doctrine-verbale.md). Les remplacements de mots sont dans [`references/mots-a-remplacer.md`](references/mots-a-remplacer.md).

## Déroulé

1. **Classer.** Procédural ou descriptif. Document ou réponse. Si le type est ambigu, lire le texte et choisir le type dominant. Ne pas annoncer le choix sauf demande.
2. **Lire pour le sens.** Comprendre ce que le texte doit encore dire après la réécriture. Ne pas commencer à réécrire avant.
3. **Marquer les écarts.** Parcourir le texte phrase par phrase. Repérer les formes interdites, les nominalisations, les réserves empilées, les phrases trop longues, les anglicismes et les défauts de typographie. Pour un premier passage mécanique, lancer `scripts/fr_lint.py`.
4. **Réécrire.** Corriger chaque écart sans changer le contenu. Garder chaque fait, chaque chiffre, chaque condition, chaque réserve qui porte une information. Si une forme plus courte perd une précision nécessaire, garder la forme longue et signaler l'arbitrage.
5. **Relire.** Vérifier que chaque phrase se comprend seule, que l'ordre est l'ordre des actions, et qu'aucune étape ne manque. Le travail est fini quand chaque fait, chaque réserve et chaque condition du texte source sont encore là. Chaque écart est corrigé ou signalé.

## Format de sortie

Par défaut, rendre le texte réécrit seul. Pas de préambule, pas d'annonce de mode, pas de résumé des changements.

Si une forme plus longue est gardée volontairement, ajouter une seule ligne après le texte :

```
Conservé tel quel: « la phrase », parce que la forme courte perdrait la condition X.
```

Sur demande, rendre un tableau avant/après avec la règle violée :

| Règle violée | Avant | Après |
|---|---|---|
| Conditionnel | « Il conviendrait de vérifier. » | « Vérifier. » |
| Nominalisation | « Procéder à la vérification du fichier. » | « Vérifier le fichier. » |

Terminer le tableau par le mode utilisé et le nombre d'écarts corrigés.

## Fidélité

Une réécriture change la forme, pas le contenu.

- Aucun fait ajouté. Si la source ne donne pas la cause, la fréquence ou le mécanisme, ne pas les inventer.
- Aucune réserve supprimée sans vérifier. « Peut avoir échoué » ne devient pas « a échoué ».
- Aucun chiffre, aucune commande, aucun chemin et aucun identifiant modifiés.
- Aucune étape supprimée. Une simplification qui retire une condition de sécurité n'est pas une simplification.
- Ne pas inventer de spécifique. Si la source se tait, garder l'énoncé général.
- Ne pas transformer un paragraphe vide en paragraphe bien ponctué. Le style ne remplace pas le contenu.

## Limites

Le skill corrige la forme. Il ne rend pas vrai un contenu faux. Il ne certifie aucune conformité à ASD-STE100 ni au français rationalisé. Le dictionnaire officiel de l'ASD et le guide du GIFAS sont protégés, ce skill n'en reproduit aucun contenu.

Le linter intégré vérifie des motifs mécaniques. Il ne compare pas le texte à sa réécriture. Il ne vérifie pas que la force d'une exigence est conservée. Il ne prouve pas que le sens est préservé. Un zéro signifie que les contrôles configurés n'ont rien trouvé.

## Ressources

- [`references/catalogue-regles.md`](references/catalogue-regles.md) : les 73 règles, en 9 sections.
- [`references/doctrine-verbale.md`](references/doctrine-verbale.md) : les formes verbales autorisées et interdites.
- [`references/mots-a-remplacer.md`](references/mots-a-remplacer.md) : les remplacements de mots.
- [`references/checklist.md`](references/checklist.md) : la relecture avant livraison.
- `scripts/fr_lint.py` : le linter structurel, sans dépendance.
