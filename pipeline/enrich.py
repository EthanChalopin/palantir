"""
Enrichissement d'une entrée normalisée : détection des programmes (noms de
code), des thèmes, et du pays du média. Fonctions pures, sans I/O.
"""
import re
from reference import PROGRAMS, OUTLETS, TOPICS


def _norm(text: str) -> str:
    """Minuscule + underscores/tirets remplacés par des espaces, pour matcher."""
    return re.sub(r"[_\-]+", " ", (text or "").lower())


def detect_programs(*texts: str) -> list[str]:
    """Renvoie la liste des programmes (forme canonique) détectés dans les textes."""
    haystack = " ".join(_norm(t) for t in texts if t)
    found = []
    for canonical, meta in PROGRAMS.items():
        for alias in meta["aliases"]:
            a = _norm(alias)
            # bordure de mot pour éviter les faux positifs courts
            if re.search(rf"(?<!\w){re.escape(a)}(?!\w)", haystack):
                found.append(canonical)
                break
    return sorted(set(found))


def detect_topics(*texts: str) -> list[str]:
    """Renvoie les thèmes détectés (valeurs lisibles) dans les textes."""
    haystack = " ".join(_norm(t) for t in texts if t)
    topics = []
    for keyword, label in TOPICS.items():
        if _norm(keyword) in haystack:
            topics.append(label)
    return sorted(set(topics))


def resolve_outlet(slug: str) -> tuple[str, str | None]:
    """slug média -> (nom propre, pays). Fallback : slug tel quel, pays None."""
    if not slug:
        return ("Inconnu", None)
    key = slug.strip().lower()
    if key in OUTLETS:
        return OUTLETS[key]
    # tentative sans espaces
    key2 = re.sub(r"\s+", "", key)
    for k, v in OUTLETS.items():
        if re.sub(r"\s+", "", k) == key2:
            return v
    return (slug, None)


def enrich(entry: dict) -> dict:
    """Ajoute programs / topics / country à une entrée à partir de ses textes.

    Le titre de l'article de presse associé (related_article_title), bien plus
    descriptif que le nom de fichier, est inclus pour améliorer la détection.
    """
    texts = [entry.get("title", ""), entry.get("slug", ""),
             entry.get("related_article_title", ""),
             entry.get("local_path", ""), entry.get("description", "")]
    entry["programs"] = detect_programs(*texts)
    entry["topics"] = detect_topics(*texts)
    # pays : depuis le média si non déjà fixé
    if not entry.get("country"):
        name, country = resolve_outlet(entry.get("publication_slug") or entry.get("publication", ""))
        entry["country"] = country
        if entry.get("publication") in (None, "", "Inconnu"):
            entry["publication"] = name
    return entry
