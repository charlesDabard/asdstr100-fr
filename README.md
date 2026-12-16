# Français contrôlé

**Le français technique qu'un agent ne peut pas mal lire.**

Un skill pour Claude Code, OpenCode, Codex et les autres agents qui parlent le standard Agent Skills. Il réécrit le français dense, nominalisé et hésitant en français technique contrôlé, inspiré d'ASD-STE100 et du français rationalisé du GIFAS.

Le dépôt s'appelle `asdstr100-fr`. Le skill s'appelle `francais-controle`. La commande s'appelle `/simplifie`.

## Exemple de transformation

Un paragraphe comme on en lit dans les annonces internes, en une seule phrase de 152 mots :

```
Dans le cadre de la mise en œuvre de la nouvelle politique de gestion des identités et des accès, il est important de noter que, afin de garantir un niveau de sécurité optimal et de permettre une meilleure traçabilité des opérations effectuées sur les systèmes d'information, il a été procédé à une refonte complète du mécanisme d'authentification, lequel s'appuie désormais sur une vérification en deux étapes devant être préalablement configurée par les utilisateurs concernés, étant entendu que, dans l'hypothèse où cette configuration ne serait pas effective dans les plus brefs délais, l'accès aux ressources applicatives pourrait potentiellement être restreint, sans que cela ne puisse être imputé à la direction des systèmes d'information ; les demandes de dérogation éventuelles devront quant à elles être formulées auprès du service compétent, accompagnées des éléments justificatifs nécessaires à l'instruction de la demande, la validation finale relevant de la responsabilité du responsable de la sécurité des systèmes d'information.
```

Le même contenu en français contrôlé, en dix phrases de vingt mots au plus :

> Une nouvelle politique de gestion des identités et des accès s'applique. Le mécanisme d'authentification a été refondu pour renforcer la sécurité et améliorer la traçabilité des opérations sur les systèmes d'information. Il utilise maintenant une vérification en deux étapes. Les utilisateurs concernés doivent configurer cette vérification à l'avance.
>
> Si la vérification n'est pas active rapidement, l'accès aux ressources applicatives peut être restreint. Cette restriction ne peut pas être imputée à la direction des systèmes d'information.
>
> Pour demander une dérogation, suivre ces étapes :
>
> 1. Envoyer la demande de dérogation au service compétent.
> 2. Joindre les justificatifs nécessaires à l'instruction de la demande.
>
> Le responsable de la sécurité des systèmes d'information valide la demande.

| Texte d'origine | Français contrôlé | Ce qui change |
|---|---|---|
| `Dans le cadre de la mise en œuvre de la nouvelle politique de gestion des identités et des accès, il est important de noter que` | Une nouvelle politique de gestion des identités et des accès s'applique. | Formule creuse supprimée. La nominalisation « mise en œuvre » redevient le verbe « s'applique ». |
| `afin de garantir un niveau de sécurité optimal et de permettre une meilleure traçabilité des opérations effectuées sur les systèmes d'information, il a été procédé à une refonte complète du mécanisme d'authentification` | Le mécanisme d'authentification a été refondu pour renforcer la sécurité et améliorer la traçabilité des opérations sur les systèmes d'information. | Le verbe support devient « a été refondu ». « afin de » devient « pour ». L'adjectif de valorisation disparaît. |
| `lequel s'appuie désormais sur une vérification en deux étapes devant être préalablement configurée par les utilisateurs concernés` | Il utilise maintenant une vérification en deux étapes. Les utilisateurs concernés doivent configurer cette vérification à l'avance. | Le relatif « lequel » devient « il ». Une idée par phrase. Le passif avec agent devient actif. |
| `étant entendu que, dans l'hypothèse où cette configuration ne serait pas effective dans les plus brefs délais, l'accès aux ressources applicatives pourrait potentiellement être restreint` | Si la vérification n'est pas active rapidement, l'accès aux ressources applicatives peut être restreint. | Conditionnel et subjonctif retirés. La condition précède la conséquence. « pourrait potentiellement » devient « peut » : la possibilité reste. |
| `sans que cela ne puisse être imputé à la direction des systèmes d'information ;` | Cette restriction ne peut pas être imputée à la direction des systèmes d'information. | Le point-virgule devient un point. « cela » est remplacé par « cette restriction ». |
| `les demandes de dérogation éventuelles devront quant à elles être formulées auprès du service compétent, accompagnées des éléments justificatifs nécessaires à l'instruction de la demande` | Pour demander une dérogation, suivre ces étapes. 1. Envoyer la demande de dérogation au service compétent. 2. Joindre les justificatifs nécessaires à l'instruction de la demande. | Le passif et le futur deviennent l'infinitif d'ordre. Une action par étape. Les réserves vides disparaissent. |
| `la validation finale relevant de la responsabilité du responsable de la sécurité des systèmes d'information.` | Le responsable de la sécurité des systèmes d'information valide la demande. | La nominalisation « relevant de la responsabilité de » devient le verbe « valide ». L'acteur est nommé en tête. |

Ce qui ne change pas : « peut être restreint » garde la possibilité et n'affirme pas la restriction. « rapidement » reste aussi vague que « dans les plus brefs délais ». La direction des systèmes d'information n'est pas désignée comme responsable. Le service compétent n'est pas nommé, comme dans la source. Aucun délai, aucun chiffre et aucun identifiant ne sont ajoutés.

## Pourquoi

Le français produit par un modèle accumule quatre tics. Il nominalise (« procéder à la vérification de »). Il empile les réserves (« il est important de noter que cela peut potentiellement »). Il enchaîne les propositions avec des participes présents (« permettant de réduire »). Il mélange les registres. Un lecteur fatigué, un agent qui parse une description d'outil ou un traducteur ne peuvent pas demander ce que la phrase voulait dire.

ASD-STE100 existe pour ce problème. L'aéronautique a construit cette langue contrôlée pour empêcher la mauvaise lecture d'une consigne de maintenance. Le GIFAS a adapté la même discipline au français avec le français rationalisé. Ce skill reprend les deux, retire ce que le français ne peut pas importer de l'anglais, et ajoute les règles propres au français.

Le résultat est plat et répétitif. Il est plus long quand la clarté l'exige. C'est voulu. La clarté passe avant le style.

## Ce que le dépôt prend à chacun

Ce projet est une synthèse. Il reprend les idées, pas les textes normatifs.

| Source | Ce qui est repris |
|---|---|
| `danyuchn/asd-ste100-skill` | L'architecture du linter, les deux modes, la discipline de fidélité, le format de sortie |
| `menonpg/ste-prompt` | Le packaging multi-agents, la commande, l'output style, le drop-in AGENTS.md, RULES et DICTIONNAIRE |
| `NumaCornec/FrancaisSimple` | Le catalogue de 73 règles en 9 sections, les niveaux de confiance, l'auto-test, le benchmark honnête |
| `quantumsheep/simple-french` | L'ancrage GIFAS, les trois couches, les deux registres |
| `friteuseb/reponse_opti` | La mesure avant l'affirmation, le protocole reproductible |
| `sachahjkl/FrancaisSimple` | La condition avant la commande, une action par étape |
| `AminBlg/SimpleEnglish` | La structure de base du skill anglais |

Aucun de ces projets n'endosse ce dépôt. Aucun texte de l'ASD, du STEMG ou du GIFAS n'est reproduit. Les règles sont des reformulations avec des exemples propres à ce projet. `ASD-STE100` est une marque de l'ASD.

## Installer

### Plugin Claude Code

```
/plugin marketplace add charlesDabard/asdstr100-fr
/plugin install francais-controle@charlesdabard
```

Le plugin apporte trois choses : le skill `francais-controle`, la commande `/simplifie` et l'output style `Français contrôlé`.

### OpenCode

Ajouter le dossier `skills` du dépôt à `skills.paths` dans `~/.config/opencode/opencode.json` :

```json
{
  "skills": {
    "paths": ["/chemin/vers/asdstr100-fr/skills"]
  }
}
```

Puis copier la commande dans le dossier des commandes globales :

```
cp commands/simplifie.md ~/.config/opencode/command/simplifie.md
```

Relancer OpenCode. La commande `/simplifie` est disponible et le skill `francais-controle` se charge aussi tout seul.

### Skills CLI

```
npx skills add charlesDabard/asdstr100-fr --skill francais-controle
```

### Installation manuelle

```
git clone https://github.com/charlesDabard/asdstr100-fr /tmp/asdstr100-fr
cp -r /tmp/asdstr100-fr/skills/francais-controle ~/.claude/skills/
```

### Agents sans Agent Skills

```
cat AGENTS.francais-controle.md >> AGENTS.md
```

Le même bloc fonctionne dans `~/.codex/AGENTS.md`, dans `.cursorrules` et dans un prompt système. `RULES.md` est la version courte à coller partout. `DICTIONNAIRE.md` donne les remplacements de mots.

## Utiliser

Le skill se déclenche sur « simplifie », « clarifie », « rends plus clair » et « explique simplement ». Il se déclenche aussi sur un texte dense, long, administratif ou jargonneux. Il répond aux demandes de français contrôlé, de français technique clair et de réécriture sans ambiguïté.

```
Simplifie ce paragraphe.
Clarifie ce message d'erreur.
Rends cette procédure plus claire, sans jargon.
Réécris ce message d'erreur en français contrôlé.
Applique francais-controle à cette procédure.
Désambiguïse cette description d'outil.
```

La commande `/simplifie` réécrit le texte collé après elle, ou la réponse précédente. L'output style `Français contrôlé` s'applique à toute une session.

## Les deux registres

Un skill de rédaction ne doit pas transformer une réponse de conversation en notice industrielle. Le registre décide de la forme.

| Registre | Emploi | Forme |
|---|---|---|
| Réponse | conversation | Prose seule. La première phrase répond. Pas de titre, pas de gras, pas de liste, pas de formule d'ouverture ou de clôture. |
| Document | livrable écrit | Catalogue complet. La classification commande la forme verbale et la limite de mots. |

Dans le registre document, une procédure utilise l'infinitif d'ordre du début à la fin. Une description utilise le présent ou le futur. Les deux ne se mélangent pas.

## Le linter

Le linter vérifie les motifs mécaniques. Il ne compare pas un texte à sa réécriture et il ne prouve pas la conformité à une norme. Un zéro signifie que les contrôles configurés n'ont rien trouvé.

```
python3 scripts/fr_lint.py --self-test
python3 scripts/fr_lint.py README.md
python3 scripts/fr_lint.py --strict --baseline 2 documentation.md
python3 scripts/fr_lint.py --json rapport.md
python3 scripts/fr_lint.py --disable point-virgule,adverbe-intensite texte.md
```

Chaque constat porte un numéro de règle, un identifiant, une ligne, une colonne et un niveau de confiance. `certain` bloque par défaut. `faible` est un signal à relire et ne bloque pas, sauf en mode `--strict`.

Le linter ne voit pas les noms composés de trois mots ou plus. Il ne voit pas les verbes à particule hors liste. Il ne voit pas les subjonctifs sans déclencheur. Il ne juge jamais la vérité d'un contenu. Il ne remplace pas une relecture.

## Les 73 règles

Le catalogue complet vit dans [`skills/francais-controle/references/catalogue-regles.md`](skills/francais-controle/references/catalogue-regles.md). Il couvre neuf sections : mots, groupes nominaux, verbes, phrases, rédaction procédurale, rédaction descriptive, consignes de sécurité, typographie et pratique d'écriture.

Les règles que le linter contrôle portent leur identifiant dans le catalogue. Les autres restent des règles de relecture.

## La discipline de fidélité

Une réécriture ne change pas le contenu. Elle change la forme.

- Aucun fait ajouté. Si la source ne donne pas la cause, la fréquence ou le mécanisme, la réécriture ne les invente pas.
- Aucune réserve supprimée sans vérifier. « Peut avoir échoué » ne devient pas « a échoué ». La modalité porte une information.
- Aucun chiffre, aucune commande, aucun chemin et aucun identifiant modifié.
- Aucune étape supprimée. Une simplification qui retire une condition de sécurité n'est pas une simplification.

Quand une réécriture plus courte perd une précision nécessaire, le skill garde la forme longue et signale l'arbitrage avec une ligne `Conservé tel quel:`. Il ne simplifie pas en silence.

## Benchmark

Aucun effet n'est mesuré pour cette version. Le protocole est écrit dans [`BENCHMARK.md`](BENCHMARK.md), avec les tâches, les métriques et les limites. Le dépôt ne publie pas de chiffre qui ne peut pas être recalculé depuis les fichiers bruts.

Une mesure honnête vaut mieux qu'un badge. Un score de linter n'est pas une mesure de lisibilité.

## Limites

- Le skill ne certifie aucune conformité à ASD-STE100 ni au français rationalisé. Aucun outil ne le fait.
- Le dictionnaire officiel de l'ASD et le guide du GIFAS sont protégés. Ce dépôt n'en reproduit aucun contenu.
- Le français emploie 20 % de mots supplémentaires pour le même contenu. Les limites de 20 et 25 mots sont plus strictes en pratique. C'est l'effet recherché.
- Le skill ne convient pas au marketing, à la voix de marque, à la fiction et aux textes où la nuance est le contenu.
- Le skill corrige la forme. Un paragraphe vide reste vide, même bien ponctué.

## Provenance

Ce dépôt est indépendant. Il n'est affilié ni à l'ASD, ni au STEMG, ni au GIFAS, ni aux projets cités.

Les licences MIT des projets d'origine sont conservées dans [`LICENSE`](LICENSE). Les règles sont des reformulations pédagogiques. Les exemples sont propres à ce dépôt.

## Licence

MIT. Voir [`LICENSE`](LICENSE).
