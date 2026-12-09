#!/usr/bin/env python3
"""fr_lint.py · linter structurel pour le français technique contrôlé.

Vérifie des motifs mécaniques dans un texte Markdown ou brut.
Ne compare pas un texte à sa réécriture. Ne prouve pas la conformité
à ASD-STE100 ni au français rationalisé du GIFAS. Voir README.md.

Usage :
    python3 scripts/fr_lint.py FICHIER...
    python3 scripts/fr_lint.py --json FICHIER
    python3 scripts/fr_lint.py --strict --baseline 2 FICHIER
    python3 scripts/fr_lint.py --disable point-virgule FICHIER
    python3 scripts/fr_lint.py --self-test
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import asdict, dataclass
from typing import Iterable

VERSION = "0.1.0"
MAX_WORDS = 25
STRICT_MAX_WORDS = 20

# Identifiant, numéro de règle, sévérité par défaut, libellé court.
RULES: dict[str, tuple[str, str, str]] = {
    "phrase-longue": ("FR-4.1", "certain", "Phrase trop longue"),
    "point-virgule": ("FR-4.7", "certain", "Point-virgule interdit"),
    "tiret-cadratin": ("FR-4.8", "certain", "Tiret cadratin ou demi-cadratin"),
    "verbe-support": ("FR-2.4", "certain", "Verbe support"),
    "nominalisation": ("FR-2.3", "faible", "Nominalisation"),
    "conditionnel": ("FR-3.3", "certain", "Conditionnel"),
    "subjonctif": ("FR-3.2", "certain", "Subjonctif"),
    "participe-present": ("FR-3.6", "certain", "Participe présent"),
    "gerondif": ("FR-3.6", "faible", "Gérondif"),
    "passif-agent": ("FR-3.7", "faible", "Passif avec agent"),
    "anglicisme": ("FR-1.3", "faible", "Anglicisme"),
    "calque": ("FR-1.3", "certain", "Calque de l'anglais"),
    "adjectif-marketing": ("FR-1.9", "certain", "Adjectif de valorisation"),
    "adverbe-intensite": ("FR-1.8", "faible", "Adverbe d'intensité"),
    "mot-importance": ("FR-1.10", "certain", "Formule d'importance"),
    "hedge": ("FR-9.2", "faible", "Réserve"),
    "hedge-empile": ("FR-9.2", "certain", "Réserves empilées"),
    "connecteur-lourd": ("FR-4.10", "faible", "Connecteur lourd"),
    "connecteurs-empiles": ("FR-4.10", "certain", "Connecteurs empilés"),
    "chaine-de": ("FR-2.1", "faible", "Chaîne de compléments"),
    "typographie": ("FR-8.1", "certain", "Typographie"),
    "accent-majuscule": ("FR-8.3", "certain", "Accent sur une majuscule"),
    "typographie-faible": ("FR-8.4", "faible", "Typographie à vérifier"),
    "liste-ouverte": ("FR-5.5", "certain", "Liste ouverte"),
    "formule-appel": ("FR-6.6", "faible", "Formule d'appel au lecteur"),
    "temps-compose": ("FR-3.4", "faible", "Temps composé"),
}

WORD_RE = re.compile(r"\d+(?:[.,]\d+)*|[^\W\d_]+(?:['’\-][^\W\d_]+)*", re.UNICODE)

ABBREV = {
    "m.", "mme", "mmes", "mlle", "mlles", "dr", "pr", "cf.", "p.", "pp.",
    "ex.", "etc.", "env.", "min.", "max.", "art.", "al.", "fig.", "tab.",
    "vol.", "éd.", "trad.", "av.", "apr.", "réf.", "tél.", "n°", "c.-à-d.",
    "p. ex.", "e.g.", "i.e.", "vs.", "av. j.-c.", "apr. j.-c.",
}

VERBE_SUPPORT_RE = re.compile(
    r"\b(?:procéder|procède|procèdent|procédé)\s+à\b"
    r"|\b(?:effectuer|effectue|effectuent)\s+(?:un|une|le|la|les|des|du|de\s+la)\b"
    r"|\b(?:réaliser|réalise|réalisent)\s+(?:un|une|le|la|les|des|du|de\s+la)\b"
    r"|\bfaire\s+(?:un|une)\b"
    r"|\bmettre\s+en\s+œuvre\b"
    r"|\bavoir\s+recours\s+à\b",
    re.I,
)

NOMINALISATION_RE = re.compile(
    r"\b(?:la|le|les|l['’])\s*(?:mise\s+en\s+(?:place|œuvre)|utilisation|analyse|"
    r"vérification|création|suppression|modification|configuration|installation|"
    r"gestion|traitement|envoi|réception|ajout|mise\s+à\s+jour|prise\s+en\s+charge|"
    r"suivi)\s+(?:de|du|des|d['’])",
    re.I,
)

CONDITIONNEL_RE = re.compile(
    r"\bil\s+(?:conviendrait|faudrait|serait\s+(?:souhaitable|préférable|nécessaire|utile|possible))\b"
    r"|\b(?:vous|nous|on)\s+pourri(?:ez|ons)\b"
    r"|\bje\s+(?:souhaiterais|aimerais)\b"
    r"|\bj['’]aimerais\b",
    re.I,
)

SUBJONCTIF_RE = re.compile(
    r"\b(?:il\s+faut|afin|bien|pour|avant|jusqu['’]à\s+ce|quoique|encore)\s+que\b",
    re.I,
)

PARTICIPE_RE = re.compile(
    r",\s*(?:ce\s+qui\s+)?(?:permettant|aidant|évitant|garantissant|assurant|offrant|rendant|faisant)\b",
    re.I,
)

GERONDIF_RE = re.compile(r"\ben\s+\w+ant\b", re.I)

PASSIF_RE = re.compile(
    r"\b(?:est|sont|était|étaient|sera|seront|serait|seraient|"
    r"a\s+été|ont\s+été|avait\s+été|avaient\s+été|aura\s+été|auront\s+été)\b"
    r"(?:\s+\w+){0,5}\s+par\b",
    re.I,
)

PASSIF_STOP = re.compile(
    r"\bpar\s+(?:exemple|ailleurs|conséquent|défaut|rapport|contre|jour|mois|an|"
    r"personne|site|lot|groupe|définition|nature|construction|habitude|précaution)\b",
    re.I,
)

ANGLICISMES = [
    "digital", "digitale", "digitaux", "impacter", "impacte", "initier", "initie",
    "librairie", "customiser", "customise", "scalable", "scaler", "onboarding",
    "onboarder", "feature", "features", "roadmap", "deadline", "meeting", "feedback",
    "process", "scope", "release", "rollback", "monitoring", "logging", "caching",
    "wrapper", "helper", "boilerplate", "best practice", "use case", "edge case",
    "trade-off", "sprint", "standup", "kickoff", "quick win", "game changer",
    "nice to have", "must have", "upgrader", "upgrade",
]
ANGLICISME_RE = re.compile(r"\b(?:" + "|".join(re.escape(x) for x in ANGLICISMES) + r")\b", re.I)

CALQUE_RE = re.compile(
    r"\bfai(?:re|t|sait|saient|rait)\s+sens\b"
    r"|\badresser\s+(?:un|le|ce)\s+(?:problème|sujet|point)\b"
    r"|\bsupporter\s+(?:la|le|les|un|une|des)\b"
    r"|\bdélivrer\s+(?:une|la|des)\s+(?:fonctionnalité|valeur|feature)\b"
    r"|\bà\s+date\b",
    re.I,
)

ADJECTIFS_MARKETING = [
    "robuste", "robustes", "puissant", "puissante", "puissants", "puissantes",
    "innovant", "innovante", "innovants", "innovantes", "révolutionnaire",
    "révolutionnaires", "fluide", "fluides", "intuitif", "intuitive", "intuitifs",
    "intuitives", "performant", "performante", "performants", "performantes",
    "optimal", "optimale", "optimaux", "optimales", "seamless", "clé en main",
    "de pointe", "à la pointe", "sans effort", "nouvelle génération",
    "best-in-class", "world-class", "haut de gamme", "premium", "leader",
]
ADJECTIF_RE = re.compile(r"\b(?:" + "|".join(re.escape(x) for x in ADJECTIFS_MARKETING) + r")\b", re.I)

ADVERBES_INTENSITE = [
    "très", "vraiment", "extrêmement", "particulièrement", "tout à fait",
    "absolument", "complètement", "totalement", "incroyablement", "énormément",
    "beaucoup trop",
]
ADVERBE_RE = re.compile(r"\b(?:" + "|".join(re.escape(x) for x in ADVERBES_INTENSITE) + r")\b", re.I)

MOT_IMPORTANCE_RE = re.compile(
    r"\bil\s+est\s+(?:important|essentiel|crucial|primordial|indispensable)\s+de\b"
    r"|\bil\s+convient\s+de\b"
    r"|\bil\s+faut\s+noter\b"
    r"|\bnotons\s+que\b"
    r"|\bsoulignons\s+que\b"
    r"|\bcomme\s+son\s+nom\s+l['’]indique\b",
    re.I,
)

HEDGES = [
    "peut-être", "potentiellement", "éventuellement", "possiblement", "probablement",
    "sans doute", "a priori", "en principe", "dans la mesure du possible",
    "autant que possible", "si possible", "il est important de noter que",
    "il convient de noter que", "il est à noter que", "il faut noter que",
    "généralement", "habituellement", "souvent", "parfois", "quelquefois",
    "globalement", "pratiquement", "quasiment", "environ", "approximativement",
]
HEDGE_RE = re.compile(r"\b(?:" + "|".join(re.escape(x) for x in HEDGES) + r")\b", re.I)

CONNECTEURS = [
    "cependant", "toutefois", "néanmoins", "par ailleurs", "en outre", "de plus",
    "par conséquent", "en effet", "notamment", "également", "ainsi", "donc",
]
CONNECTEUR_RE = re.compile(r"\b(?:" + "|".join(re.escape(x) for x in CONNECTEURS) + r")\b", re.I)

CHAINE_DE_RE = re.compile(
    r"\b\w+(?:\s+(?:de|du|des|d['’])\s+(?:(?:la|le|les|l['’])\s+)?\w+){3}\b",
    re.I,
)

ACCENTS_MAJUSCULES = [
    "Etat", "Ecole", "Eleve", "Ecriture", "Execution", "Resultat", "Regle",
    "Reference", "Resume", "Reunion", "Reponse", "Requete", "Systeme", "Scenario",
    "Securite", "Societe", "Verification", "Connexion", "Creation", "Description",
    "Documentation", "Methode", "Modele", "Numero", "Operation", "Parametre",
    "Procedure", "Propriete",
]
ACCENT_RE = re.compile(r"\b(?:" + "|".join(ACCENTS_MAJUSCULES) + r")\b")

LISTE_OUVERTE_RE = re.compile(r"\betc\.?\b|\bet\s+autres\b", re.I)

FORMULE_APPEL_RE = re.compile(
    r"\bn['’]hésitez\s+pas\s+à\b"
    r"|\bvoici\b"
    r"|\bcomme\s+vous\s+le\s+savez\b"
    r"|\bcomme\s+nous\s+l['’]avons\s+vu\b"
    r"|\bil\s+vous\s+suffit\s+de\b"
    r"|\bvous\s+pouvez\s+(?:maintenant|ensuite|alors)\b",
    re.I,
)

TEMPS_COMPOSE_RE = re.compile(
    r"\b(?:a|ont|avait|avaient|aura|auront)\s+été\b"
    r"|\bavait\s+\w+é\b"
    r"|\baura\s+\w+é\b",
    re.I,
)

UNITE_RE = re.compile(r"\d(?:kg|km|cm|mm|ms|Go|Mo|Ko|To|°C)\b")
DECIMAL_POINT_RE = re.compile(r"\b\d+\.\d+\b")
MILLIERS_RE = re.compile(r"\b\d{1,3}(?:,\d{3})+\b")
GUILLEMET_DROIT_RE = re.compile(r'"[^"\n]{1,80}"')
ELLIPSE_RE = re.compile(r"\.\.\.")


@dataclass
class Finding:
    path: str
    line: int
    column: int
    rule: str
    number: str
    severity: str
    message: str
    excerpt: str


def line_col(text: str, offset: int) -> tuple[int, int]:
    line = text.count("\n", 0, offset) + 1
    last = text.rfind("\n", 0, offset)
    return line, offset - last


def excerpt(text: str, start: int, end: int, limit: int = 140) -> str:
    value = text[start:end].replace("\n", " ")
    value = re.sub(r"\s+", " ", value).strip()
    if len(value) > limit:
        value = value[: limit - 1].rstrip() + "…"
    return value


def blank(chars: list[str], start: int, end: int) -> None:
    for index in range(start, min(end, len(chars))):
        if chars[index] != "\n":
            chars[index] = " "


def mask_markdown(text: str) -> str:
    """Remplace par des espaces tout ce qui n'est pas de la prose.

    La longueur est conservée : les offsets restent ceux du texte d'origine.
    """
    chars = list(text)

    if text.startswith("---\n"):
        end = re.search(r"\n---\s*(?:\n|$)", text[4:])
        if end:
            blank(chars, 0, 4 + end.end())

    offset = 0
    fence: str | None = None
    for line in text.splitlines(keepends=True):
        start = offset
        offset += len(line)
        stripped = line.strip()
        while stripped.startswith(">"):
            stripped = stripped[1:].lstrip()
        if fence is not None:
            blank(chars, start, offset)
            if stripped.startswith(fence):
                fence = None
            continue
        if stripped.startswith("```") or stripped.startswith("~~~"):
            fence = stripped[:3]
            blank(chars, start, offset)

    for match in re.finditer(r"<!--.*?-->", text, re.S):
        blank(chars, match.start(), match.end())

    for match in re.finditer(r"(?P<t>`+)(?P<body>[^\n]+?)(?P=t)", text):
        blank(chars, match.start(), match.end())

    for match in re.finditer(r"!\[[^\]\n]*\]\([^)\n]*\)", text):
        blank(chars, match.start(), match.end())

    for match in re.finditer(r"\[([^\]\n]*)\]\([^)\n]*\)", text):
        dest_start = match.end(1) + 2
        blank(chars, dest_start, match.end())

    for match in re.finditer(r"<[^>\n]+>", text):
        blank(chars, match.start(), match.end())

    for match in re.finditer(r"\bhttps?://[^\s<>)]+", text, re.I):
        blank(chars, match.start(), match.end())

    for match in re.finditer(r"\b[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}\b", text):
        blank(chars, match.start(), match.end())

    masked = "".join(chars)
    masked = re.sub(
        r"(?m)^( {0,3})(?:#{1,6}\s|>\s?|[-*+]\s|\d{1,9}[.)]\s)",
        lambda m: " " * len(m.group(0)),
        masked,
    )
    masked = re.sub(r"[*_~|\\]", " ", masked)
    return masked


def iter_paragraphs(text: str) -> Iterable[tuple[int, int]]:
    offset = 0
    current_start: int | None = None
    current_end: int | None = None
    for line in text.splitlines(keepends=True):
        start = offset
        offset += len(line)
        stripped = line.rstrip("\n")
        content = stripped.strip()
        is_blank = content == ""
        is_list = re.match(r" {0,3}(?:[-*+]|\d{1,9}[.)])\s+", stripped) is not None
        is_heading = re.match(r" {0,3}#{1,6}\s", stripped) is not None
        is_table = "|" in stripped

        if is_blank:
            if current_start is not None:
                yield current_start, current_end or current_start
                current_start = current_end = None
            continue

        if is_heading or is_table:
            if current_start is not None:
                yield current_start, current_end or current_start
                current_start = current_end = None
            yield start, start + len(stripped)
            continue

        if is_list:
            if current_start is not None:
                yield current_start, current_end or current_start
            current_start = start
            current_end = start + len(stripped)
        else:
            if current_start is None:
                current_start = start
            current_end = start + len(stripped)

    if current_start is not None:
        yield current_start, current_end or current_start


def split_sentences(paragraph: str) -> list[tuple[int, int]]:
    spans: list[tuple[int, int]] = []
    start = 0
    for match in re.finditer(r"([.!?…]+)(\s+|$)", paragraph):
        punct = match.group(1)
        end = match.end(1)
        before = paragraph[max(0, match.start() - 40) : match.start()]
        token = re.search(r"([A-Za-zÀ-ÿ0-9.]+)$", before)
        word = token.group(1).lower() if token else ""
        if punct == "." and word in ABBREV:
            continue
        if punct == "." and re.search(r"\b[A-Z]$", before):
            continue
        if punct == "." and 0 < match.start() < len(paragraph) - 1:
            if paragraph[match.start() - 1].isdigit() and paragraph[match.end(1)].isdigit():
                continue
        if end > start:
            spans.append((start, end))
        start = match.end()
    if start < len(paragraph) and paragraph[start:].strip():
        spans.append((start, len(paragraph)))
    return spans


def count_words(value: str) -> int:
    return len(WORD_RE.findall(value))


def lint_text(
    text: str,
    path: str = "<texte>",
    strict: bool = False,
    disabled: set[str] | None = None,
) -> list[Finding]:
    disabled = disabled or set()
    masked = mask_markdown(text)
    findings: list[Finding] = []
    seen: set[tuple[str, int]] = set()
    limit = STRICT_MAX_WORDS if strict else MAX_WORDS

    def add(rule: str, offset: int, message: str, start: int, end: int, severity: str | None = None) -> None:
        if rule in disabled:
            return
        key = (rule, offset)
        if key in seen:
            return
        seen.add(key)
        number, default_severity, _ = RULES[rule]
        line, column = line_col(text, offset)
        findings.append(
            Finding(
                path=path,
                line=line,
                column=column,
                rule=rule,
                number=number,
                severity=severity or default_severity,
                message=message,
                excerpt=excerpt(text, start, end),
            )
        )

    for p_start, p_end in iter_paragraphs(text):
        if p_end <= p_start:
            continue
        paragraph = masked[p_start:p_end].replace("\n", " ")
        offsets = list(range(p_start, p_end))

        def at(index: int) -> int:
            index = max(0, min(index, len(offsets) - 1))
            return offsets[index]

        sentences = split_sentences(paragraph)
        for s_start, s_end in sentences:
            sentence = paragraph[s_start:s_end]
            words = count_words(sentence)
            if words > limit:
                add(
                    "phrase-longue",
                    at(s_start),
                    f"Phrase de {words} mots, maximum {limit}.",
                    at(s_start),
                    at(s_end - 1) + 1,
                )

            hedges = list(HEDGE_RE.finditer(sentence))
            if len(hedges) >= 2:
                add(
                    "hedge-empile",
                    at(s_start),
                    f"{len(hedges)} réserves dans une phrase. Garder celle qui porte l'information.",
                    at(s_start),
                    at(s_end - 1) + 1,
                )
            elif len(hedges) == 1:
                match = hedges[0]
                add(
                    "hedge",
                    at(s_start + match.start()),
                    "Réserve. La garder si elle porte une incertitude réelle, sinon la supprimer.",
                    at(s_start + match.start()),
                    at(s_start + match.end()),
                )

            connecteurs = list(CONNECTEUR_RE.finditer(sentence))
            if len(connecteurs) >= 2:
                add(
                    "connecteurs-empiles",
                    at(s_start),
                    f"{len(connecteurs)} connecteurs dans une phrase. Garder un seul lien logique.",
                    at(s_start),
                    at(s_end - 1) + 1,
                )
            elif len(connecteurs) == 1:
                match = connecteurs[0]
                add(
                    "connecteur-lourd",
                    at(s_start + match.start()),
                    "Connecteur lourd. La phrase tient souvent sans lui.",
                    at(s_start + match.start()),
                    at(s_start + match.end()),
                )

        for match in re.finditer(r";", paragraph):
            add(
                "point-virgule",
                at(match.start()),
                "Point-virgule interdit. Couper en deux phrases.",
                at(match.start()),
                at(match.start()) + 1,
            )

        for match in re.finditer(r"[—–]", paragraph):
            add(
                "tiret-cadratin",
                at(match.start()),
                "Tiret cadratin ou demi-cadratin. Utiliser une virgule, un point ou des parenthèses.",
                at(match.start()),
                at(match.start()) + 1,
            )

        for pattern, rule, message in (
            (VERBE_SUPPORT_RE, "verbe-support", "Verbe support. Utiliser le verbe d'action."),
            (NOMINALISATION_RE, "nominalisation", "Nominalisation. Préférer le verbe."),
            (CONDITIONNEL_RE, "conditionnel", "Conditionnel. Donner l'ordre ou le fait directement."),
            (SUBJONCTIF_RE, "subjonctif", "Subjonctif. Reformuler avec l'infinitif ou le présent."),
            (PARTICIPE_RE, "participe-present", "Participe présent. Couper et écrire une phrase avec un sujet."),
            (GERONDIF_RE, "gerondif", "Gérondif. Préférer une phrase avec un sujet."),
            (CALQUE_RE, "calque", "Calque de l'anglais. Employer la forme française."),
            (ADJECTIF_RE, "adjectif-marketing", "Adjectif de valorisation. Supprimer ou remplacer par une mesure."),
            (ADVERBE_RE, "adverbe-intensite", "Adverbe d'intensité vide. Supprimer."),
            (MOT_IMPORTANCE_RE, "mot-importance", "Formule d'importance. Supprimer et énoncer le fait."),
            (CHAINE_DE_RE, "chaine-de", "Chaîne de compléments en « de ». Casser la chaîne."),
            (LISTE_OUVERTE_RE, "liste-ouverte", "Liste ouverte. Terminer la liste ou donner le nombre."),
            (FORMULE_APPEL_RE, "formule-appel", "Formule d'appel au lecteur. Supprimer."),
            (TEMPS_COMPOSE_RE, "temps-compose", "Temps composé. Le présent suffit si l'antériorité ne porte pas l'information."),
        ):
            for match in pattern.finditer(paragraph):
                add(
                    rule,
                    at(match.start()),
                    message,
                    at(match.start()),
                    at(match.end() - 1) + 1,
                )

        for match in ANGLICISME_RE.finditer(paragraph):
            add(
                "anglicisme",
                at(match.start()),
                "Anglicisme. Employer l'équivalent français quand il existe.",
                at(match.start()),
                at(match.end() - 1) + 1,
            )

        for match in PASSIF_RE.finditer(paragraph):
            if PASSIF_STOP.search(match.group(0)):
                continue
            add(
                "passif-agent",
                at(match.start()),
                "Passif avec agent. Nommer l'acteur et passer à la voix active, sauf si l'acteur est inconnu.",
                at(match.start()),
                at(match.end() - 1) + 1,
            )

        for match in re.finditer(r"\s+[,.]", paragraph):
            original_gap = text[at(match.start()) : at(match.end() - 1)]
            if original_gap.strip():
                continue
            add(
                "typographie",
                at(match.start()),
                "Espace avant la virgule ou le point. Supprimer l'espace.",
                at(match.start()),
                at(match.end() - 1) + 1,
            )

        for match in re.finditer(r"[:;!?]", paragraph):
            index = match.start()
            before = paragraph[index - 1] if index > 0 else " "
            after = paragraph[index + 1] if index + 1 < len(paragraph) else " "
            if before.isspace():
                continue
            if before.isdigit() and after.isdigit():
                continue
            if before == ":" or after == ":":
                continue
            add(
                "typographie",
                at(index),
                "Espace insécable manquante avant « : », « ; », « ! » ou « ? ».",
                at(index),
                at(index) + 1,
            )

        for match in re.finditer(r"\d%", paragraph):
            add(
                "typographie",
                at(match.start()),
                "Espace manquante avant le signe « % ».",
                at(match.start()),
                at(match.end() - 1) + 1,
            )

        for match in ACCENT_RE.finditer(paragraph):
            add(
                "accent-majuscule",
                at(match.start()),
                "Accent manquant sur une majuscule.",
                at(match.start()),
                at(match.end() - 1) + 1,
            )

        for pattern, message in (
            (UNITE_RE, "Espace manquante entre la valeur et l'unité."),
            (DECIMAL_POINT_RE, "Virgule décimale attendue en français."),
            (MILLIERS_RE, "Espace insécable attendue comme séparateur de milliers."),
            (GUILLEMET_DROIT_RE, "Guillemets français attendus dans le texte courant."),
            (ELLIPSE_RE, "Points de suspension : utiliser le caractère « … »."),
        ):
            for match in pattern.finditer(paragraph):
                add(
                    "typographie-faible",
                    at(match.start()),
                    message,
                    at(match.start()),
                    at(match.end() - 1) + 1,
                )

    findings.sort(key=lambda f: (f.line, f.column, f.rule))
    return findings


def run_self_test() -> int:
    expected_cases = [
        ("phrase longue", "Le service de gestion des configurations vérifie chaque fichier avant de le copier vers le serveur de sauvegarde qui conserve trois versions pendant trente jours et prévient l'équipe en cas d'échec.", "phrase-longue"),
        ("point-virgule", "Ouvrir le fichier; lire la ligne.", "point-virgule"),
        ("tiret", "Le service — lent — répond.", "tiret-cadratin"),
        ("verbe support", "Le service effectue une vérification de la configuration.", "verbe-support"),
        ("nominalisation", "La vérification du fichier prend deux secondes.", "nominalisation"),
        ("conditionnel", "Il conviendrait de redémarrer le service.", "conditionnel"),
        ("subjonctif", "Il faut que vous redémarriez le service.", "subjonctif"),
        ("participe présent", "Le service redémarre, permettant de recharger la configuration.", "participe-present"),
        ("gérondif", "Le service redémarre en rechargeant la configuration.", "gerondif"),
        ("passif", "Le fichier est supprimé par le service.", "passif-agent"),
        ("anglicisme", "Cette librairie digitale traite les fichiers.", "anglicisme"),
        ("calque", "Cette solution fait sens.", "calque"),
        ("marketing", "Une solution robuste et puissante.", "adjectif-marketing"),
        ("adverbe", "Le service est très rapide.", "adverbe-intensite"),
        ("importance", "Il est important de noter que le service redémarre.", "mot-importance"),
        ("réserves empilées", "Le service peut potentiellement échouer, éventuellement sans message.", "hedge-empile"),
        ("connecteurs empilés", "Cependant, toutefois, le service redémarre.", "connecteurs-empiles"),
        ("chaîne de", "Le service de gestion de la configuration de la plateforme redémarre.", "chaine-de"),
        ("espace deux-points", "Erreur: le fichier est absent.", "typographie"),
        ("accent majuscule", "Etat du service.", "accent-majuscule"),
        ("liste ouverte", "Ouvrir le fichier, le dossier, etc.", "liste-ouverte"),
        ("formule d'appel", "N'hésitez pas à redémarrer le service.", "formule-appel"),
        ("temps composé", "Le fichier a été supprimé.", "temps-compose"),
    ]

    clean_cases = [
        (
            "procédure propre",
            "# Procédure de redémarrage\n\n1. Ouvrir le fichier de configuration.\n2. Vérifier la valeur du port.\n3. Redémarrer le service.\n",
        ),
        (
            "descriptif propre",
            "Le service lit le fichier de configuration. Il écoute sur le port 8080.\n",
        ),
        (
            "code inline",
            "Utiliser `effectuer; librairie` comme exemple.\n",
        ),
        (
            "bloc de code",
            "```bash\n# effectuer une vérification; librairie digitale\n```\n",
        ),
        (
            "lien",
            "Voir [la documentation](https://example.com/a;b).\n",
        ),
        (
            "frontmatter",
            "---\ndescription: \"a; b\"\n---\n\nLe service lit le fichier.\n",
        ),
    ]

    failures: list[str] = []
    for name, text, rule in expected_cases:
        found = {finding.rule for finding in lint_text(text)}
        if rule not in found:
            failures.append(f"{name} : règle {rule} non détectée (vu : {sorted(found)})")

    for name, text in clean_cases:
        found = lint_text(text)
        if found:
            details = ", ".join(f"{f.rule}@{f.line}:{f.column}" for f in found)
            failures.append(f"{name} : constats inattendus ({details})")

    strict_text = (
        "Le service vérifie chaque fichier avant de le copier vers le serveur de sauvegarde "
        "qui conserve trois versions pendant trente jours."
    )
    normal = {f.rule for f in lint_text(strict_text, strict=False)}
    severe = {f.rule for f in lint_text(strict_text, strict=True)}
    if "phrase-longue" in normal:
        failures.append("strict : la phrase est déjà trop longue hors mode strict")
    if "phrase-longue" not in severe:
        failures.append("strict : la phrase n'est pas signalée en mode strict")

    disabled = {f.rule for f in lint_text("Ouvrir le fichier; lire la ligne.", disabled={"point-virgule"})}
    if "point-virgule" in disabled:
        failures.append("disable : point-virgule encore signalé")

    if failures:
        print("auto-test : échec", file=sys.stderr)
        for failure in failures:
            print(f"  - {failure}", file=sys.stderr)
        return 1

    total = len(expected_cases) + len(clean_cases) + 3
    print(f"auto-test : {total} contrôles, 0 échec")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Linter structurel pour le français technique contrôlé.",
        epilog="Exemple : python3 scripts/fr_lint.py --strict --baseline 2 README.md",
    )
    parser.add_argument("files", nargs="*", help="fichiers à vérifier ; stdin si absent")
    parser.add_argument("--json", action="store_true", help="sortie JSON")
    parser.add_argument("--strict", action="store_true", help="limite de 20 mots et échec sur les constats faibles")
    parser.add_argument("--baseline", type=int, default=0, metavar="N", help="tolérer N constats bloquants")
    parser.add_argument("--disable", action="append", default=[], metavar="RÈGLES", help="règles à ignorer, séparées par des virgules")
    parser.add_argument("--self-test", action="store_true", help="lancer les tests internes")
    parser.add_argument("--version", action="version", version=f"fr_lint {VERSION}")
    args = parser.parse_args(argv)

    if args.self_test:
        return run_self_test()

    disabled: set[str] = set()
    for item in args.disable:
        disabled.update(part.strip() for part in item.split(",") if part.strip())
    unknown = disabled - set(RULES)
    if unknown:
        print(f"règle inconnue : {', '.join(sorted(unknown))}", file=sys.stderr)

    paths = args.files or ["-"]
    all_findings: list[Finding] = []

    for path in paths:
        if path == "-":
            text = sys.stdin.read()
            label = "<stdin>"
        else:
            try:
                with open(path, encoding="utf-8") as handle:
                    text = handle.read()
            except OSError as error:
                print(f"{path}: {error}", file=sys.stderr)
                return 2
            label = path
        all_findings.extend(lint_text(text, label, strict=args.strict, disabled=disabled))

    certain = sum(1 for finding in all_findings if finding.severity == "certain")
    faible = sum(1 for finding in all_findings if finding.severity == "faible")

    if args.json:
        payload = {
            "version": VERSION,
            "findings": [asdict(finding) for finding in all_findings],
            "summary": {"certain": certain, "faible": faible},
        }
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        for finding in all_findings:
            print(
                f"{finding.path}:{finding.line}:{finding.column}: "
                f"{finding.severity} {finding.number} {finding.rule} "
                f"{finding.message} « {finding.excerpt} »"
            )

    failing = certain + (faible if args.strict else 0)
    return 1 if failing > args.baseline else 0


if __name__ == "__main__":
    raise SystemExit(main())
