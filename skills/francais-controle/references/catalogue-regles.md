# Catalogue des 73 règles

Les règles ci-dessous sont des reformulations pédagogiques. Elles ne reproduisent aucun texte de l'ASD-STE100 ni du guide du français rationalisé du GIFAS. Les numéros sont stables et servent de référence au linter.

La colonne « Linter » indique la règle mécanique correspondante. « Relecture » signifie qu'aucun contrôle automatique ne peut trancher sans comprendre le sens.

Les tableaux citent des formes interdites pour les expliquer. Le linter les signale si on linte ce fichier. C'est normal. Lire les constats comme des exemples, pas comme des défauts du catalogue.

## FR-1 · Mots (10 règles)

| N° | Règle | Linter |
|---|---|---|
| FR-1.1 | Un mot porte un sens unique dans tout le document. | Relecture |
| FR-1.2 | Employer le mot le plus simple qui dit exactement la chose. | Relecture |
| FR-1.3 | Pas d'anglicisme quand un équivalent français courant existe. | `anglicisme`, `calque` |
| FR-1.4 | Le jargon du domaine reste autorisé comme terme technique, employé de façon constante. | Relecture |
| FR-1.5 | Un terme technique ne se transforme pas en verbe. | Relecture |
| FR-1.6 | Expliquer tout terme inconnu du lecteur cible à sa première occurrence. | Relecture |
| FR-1.7 | Développer chaque sigle à sa première occurrence, puis l'employer seul. | Relecture |
| FR-1.8 | Pas d'adverbe d'intensité vide. | `adverbe-intensite` |
| FR-1.9 | Pas de mot de valorisation non mesurable. | `adjectif-marketing` |
| FR-1.10 | Pas de mot qui juge l'importance de ce qui suit. | `mot-importance` |

Une valorisation devient acceptable quand elle est mesurée. « La latence médiane est de 20 ms » est un fait. « Une solution performante » est un jugement.

## FR-2 · Groupes nominaux (6 règles)

| N° | Règle | Linter |
|---|---|---|
| FR-2.1 | Trois noms empilés au maximum sans préposition. | `chaine-de` |
| FR-2.2 | Garder un article devant le nom quand le sens le permet. | Relecture |
| FR-2.3 | Pas de nominalisation. Un verbe reste un verbe. | `nominalisation` |
| FR-2.4 | Pas de verbe support. | `verbe-support` |
| FR-2.5 | Un pronom ne remplace jamais un nom ambigu. Répéter le nom. | Relecture |
| FR-2.6 | Pas d'emploi impersonnel de « il » dans une instruction. | Relecture |

« Il faut redémarrer le service » ne dit pas qui redémarre. « Redémarrer le service » le dit.

## FR-3 · Verbes (8 règles)

| N° | Règle | Linter |
|---|---|---|
| FR-3.1 | Quatre formes autorisées : infinitif présent, infinitif d'ordre, présent, futur. | Relecture |
| FR-3.2 | Pas de subjonctif. | `subjonctif` |
| FR-3.3 | Pas de conditionnel. | `conditionnel` |
| FR-3.4 | Pas de temps du passé ni de temps composé dans une procédure. | `temps-compose` |
| FR-3.5 | Le participe passé reste autorisé comme adjectif, jamais comme verbe conjugué. | Relecture |
| FR-3.6 | Pas de participe présent, pas de gérondif. | `participe-present`, `gerondif` |
| FR-3.7 | Voix active. Le passif sans agent reste toléré, jamais le passif avec agent. | `passif-agent` |
| FR-3.8 | La modalité se réduit à « pouvoir » et « devoir ». | Relecture |

« La réponse mise en cache » est correcte, le participe passé est un adjectif. « Le fichier a été supprimé » est un temps composé, à éviter dans une procédure.

## FR-4 · Phrases (10 règles)

| N° | Règle | Linter |
|---|---|---|
| FR-4.1 | 20 mots maximum pour une instruction. | `phrase-longue` |
| FR-4.2 | 25 mots maximum pour une description. | `phrase-longue` |
| FR-4.3 | Une instruction par phrase. | Relecture |
| FR-4.4 | Un seul niveau de subordination par phrase. | Relecture |
| FR-4.5 | La condition précède la commande. | Relecture |
| FR-4.6 | L'ordre du texte est l'ordre des actions. | Relecture |
| FR-4.7 | Pas de point-virgule. | `point-virgule` |
| FR-4.8 | Pas de tiret cadratin ni de tiret demi-cadratin dans le corps du texte. | `tiret-cadratin` |
| FR-4.9 | Pas de parenthèse qui porte une information nécessaire. | Relecture |
| FR-4.10 | Pas de connecteur lourd. | `connecteur-lourd`, `connecteurs-empiles` |

Une phrase de 20 mots en français porte moins de contenu qu'une phrase de 20 mots en anglais, parce que le français est plus long. La limite est donc plus stricte en pratique. C'est voulu.

## FR-5 · Rédaction procédurale (8 règles)

| N° | Règle | Linter |
|---|---|---|
| FR-5.1 | Une seule forme d'instruction du début à la fin. | Relecture |
| FR-5.2 | Une action par étape. Dire une simultanéité quand elle existe. | Relecture |
| FR-5.3 | Donner les moyens avant l'action : outil, fichier, accès, droits. | Relecture |
| FR-5.4 | Numéroter les étapes ordonnées, marquer d'une puce les listes non ordonnées. | Relecture |
| FR-5.5 | Pas de « etc. », pas de liste ouverte. | `liste-ouverte` |
| FR-5.6 | Dire le résultat attendu quand il n'est pas évident. | Relecture |
| FR-5.7 | Jamais de renvoi implicite à une autre étape. | Relecture |
| FR-5.8 | Pas d'instruction négative quand une instruction positive dit la même chose. | Relecture |

« Ne pas oublier de sauvegarder » se réécrit « Sauvegarder le fichier ». L'instruction positive dit quoi faire. L'instruction négative dit quoi ne pas faire et laisse l'action implicite.

## FR-6 · Rédaction descriptive (8 règles)

| N° | Règle | Linter |
|---|---|---|
| FR-6.1 | Un sujet par paragraphe, six phrases au maximum. | Relecture |
| FR-6.2 | La première phrase du paragraphe annonce le sujet. | Relecture |
| FR-6.3 | Énoncer le fait, pas son importance. | Relecture |
| FR-6.4 | Pas de moule « non seulement… mais ». | Relecture |
| FR-6.5 | Pas d'annonce de plan, pas de conclusion récapitulative. | Relecture |
| FR-6.6 | Pas de formule d'appel au lecteur, pas de formule de clôture. | `formule-appel` |
| FR-6.7 | Pas d'analogie quand un fait suffit. | Relecture |
| FR-6.8 | Ne pas mêler procédural et descriptif dans un même passage. | Relecture |

Un paragraphe descriptif ne commence pas par « Dans cet article, nous allons voir ». Il commence par le fait.

## FR-7 · Consignes de sécurité (5 règles)

| N° | Règle | Linter |
|---|---|---|
| FR-7.1 | Trois niveaux : « AVERTISSEMENT », « ATTENTION », « REMARQUE ». | Relecture |
| FR-7.2 | Donner l'ordre, puis la cause. | Relecture |
| FR-7.3 | Un niveau sans explication du risque est interdit. | Relecture |
| FR-7.4 | Pas d'instruction dans une « REMARQUE ». | Relecture |
| FR-7.5 | La consigne forme une phrase indépendante, placée avant l'étape qu'elle protège. | Relecture |

« AVERTISSEMENT : la migration supprime les données. » est une consigne complète. « AVERTISSEMENT : attention » ne dit pas le risque.

## FR-8 · Typographie, nombres et décompte des mots (10 règles)

| N° | Règle | Linter |
|---|---|---|
| FR-8.1 | Espace insécable avant « : », « ; », « ! », « ? » et dans les guillemets français. | `typographie` |
| FR-8.2 | Guillemets français dans le texte courant. Guillemets droits pour le code et les identifiants. | Relecture |
| FR-8.3 | Accentuer les majuscules. | `accent-majuscule` |
| FR-8.4 | Virgule décimale, espace insécable comme séparateur de milliers. | `typographie-faible` |
| FR-8.5 | Unités et symboles dans leur forme française. | Relecture |
| FR-8.6 | Espace insécable entre la valeur et l'unité. | `typographie-faible` |
| FR-8.7 | Date et heure sans ambiguïté, fuseau nommé quand il compte. | Relecture |
| FR-8.8 | Un identifiant, une commande, un chemin, un message ou un libellé compte pour un mot. | Relecture |
| FR-8.9 | Les blocs de code ne se décomptent pas et ne se réécrivent pas. | Relecture |
| FR-8.10 | Pas d'abréviation de commodité, pas d'emoji, pas de gras d'insistance, pas de majuscules d'emphase. | `typographie-faible` |

La règle 8.8 évite un piège du décompte. Une commande longue compte pour un mot, pas pour quinze.

## FR-9 · Pratiques d'écriture (8 règles)

| N° | Règle | Linter |
|---|---|---|
| FR-9.1 | Définir le public cible, le contexte et l'objectif avant de rédiger. | Relecture |
| FR-9.2 | Chaque phrase apporte une information non déductible. | `hedge`, `hedge-empile` |
| FR-9.3 | Pas de style télégraphique. Garder les articles, le mot « que » et les prépositions. | Relecture |
| FR-9.4 | Un terme, un sens. Chercher les variantes du même concept à la relecture. | Relecture |
| FR-9.5 | Ne pas inventer de spécifique. Si la source se tait, garder l'énoncé général. | Relecture |
| FR-9.6 | Ne pas modifier les faits. Réécrire le style, pas le contenu. | Relecture |
| FR-9.7 | Une phrase se comprend sans avoir lu la suivante. | Relecture |
| FR-9.8 | Un seul registre d'adresse dans tout le document. Le vouvoiement est le défaut. | Relecture |

La règle 9.5 est la plus importante pour une réécriture assistée. Un modèle qui complète un manque produit un texte plus fluide et moins vrai.

## Les trois couches

| Couche | Source | Apport |
|---|---|---|
| A · Le catalogue | ASD-STE100 Issue 9, 2025 | Les 9 sections et la discipline de phrase |
| B · La doctrine | Français rationalisé, GIFAS, guides 1996 et 1999 | Le système verbal français |
| C · Le français | Ce dépôt | Les règles que ni A ni B ne couvrent |

La couche A est librement téléchargeable sur `asd-ste100.org`. La couche B est un ouvrage protégé, arrêté en 1999. La couche C est propre à ce dépôt. Aucune des trois n'est reproduite ici.

## Sources

- ASD-STE100, site officiel : https://www.asd-ste100.org/
- ASD Europe, Simplified Technical English : https://www.asd-europe.org/standards-specifications/simplified-technical-english/
- GIFAS, français rationalisé : documentation professionnelle, guides 1996 et 1999, non reproduits.
- Wikipédia, Simplified Technical English : https://en.wikipedia.org/wiki/Simplified_Technical_English
