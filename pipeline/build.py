"""
Orchestrateur du pipeline : lance les collectors, croise documents <-> presse,
enrichit (programmes / thèmes / pays), déduplique, calcule les facettes, et
écrit le dataset final consommé par l'app Next.js.

Usage :
    python build.py                 # écrit web/public/data/dataset.json
    python build.py --out chemin.json
"""
import argparse
import hashlib
import json
import os
import re
import sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from enrich import enrich                       # noqa: E402
from collectors import iamcryptoki, collections  # noqa: E402

DEFAULT_OUT = os.path.normpath(os.path.join(HERE, "..", "web", "public", "data", "dataset.json"))


def _normalize_publication(pub: str | None) -> str:
    if not pub:
        return ""
    return re.sub(r"\W+", "", pub.lower()).strip()


def cross_link(entries: list[dict]) -> None:
    """Attache le lien article de presse aux documents de même date + même média."""
    def okey(e):
        pub = _normalize_publication(e.get("publication_slug") or e.get("publication") or "")
        return (e.get("date"), pub)

    rev_by_key = defaultdict(list)
    for e in entries:
        if e["kind"] != "revelation" or not e.get("source_url"):
            continue
        rev_by_key[okey(e)].append(e)

    linked = 0
    for e in entries:
        if e["kind"] != "document" or e.get("source_url"):
            continue
        matches = rev_by_key.get(okey(e), [])
        if not matches:
            # fallback : essayer avec publication non normalisée si la clé normalisée échoue
            pub = _normalize_publication(e.get("publication") or "")
            date = e.get("date")
            if date:
                matches = [r for k, vals in rev_by_key.items() if k[0] == date and k[1] == pub for r in vals]
        if matches:
            e["source_url"] = matches[0]["source_url"]
            e["related_article_title"] = matches[0]["title"]
            linked += 1
    print(f"  cross-link: {linked} documents reliés à un article de presse")


def dedupe(entries: list[dict]) -> list[dict]:
    """Supprime les doublons d'id en gardant l'entrée la plus riche."""
    by_id = {}
    for e in entries:
        cur = by_id.get(e["id"])
        if cur is None:
            by_id[e["id"]] = e
        else:
            # garde celle qui a le plus de champs non nuls
            score = lambda x: sum(1 for v in x.values() if v)
            if score(e) > score(cur):
                by_id[e["id"]] = e
    return list(by_id.values())


def set_display_titles(entries: list[dict]) -> None:
    """Choisit un titre lisible : le titre de l'article de presse quand il existe
    (bien plus parlant que le nom de fichier), sinon le titre dérivé du slug.
    Conserve le nom technique du document comme label secondaire."""
    for e in entries:
        if e["kind"] == "document":
            art = e.get("related_article_title")
            e["display_title"] = art or e.get("title")
            e["doc_label"] = e.get("title") if art else None
        else:
            e["display_title"] = e.get("title")
            e["doc_label"] = None


def content_hash(entries: list[dict]) -> str:
    """Empreinte déterministe du contenu : ne change que si les données changent
    (évite le bruit dans les diffs git à chaque régénération)."""
    canon = json.dumps(entries, ensure_ascii=False, sort_keys=True)
    return hashlib.sha256(canon.encode("utf-8")).hexdigest()[:16]


def build_facets(entries: list[dict]) -> dict:
    docs = [e for e in entries if e["kind"] in ("document", "revelation")]
    prog = Counter()
    topic = Counter()
    pub = Counter()
    country = Counter()
    year = Counter()
    kind = Counter()
    for e in entries:
        kind[e["kind"]] += 1
        for p in e.get("programs", []):
            prog[p] += 1
        for t in e.get("topics", []):
            topic[t] += 1
    for e in docs:
        if e.get("publication"):
            pub[e["publication"]] += 1
        if e.get("country"):
            country[e["country"]] += 1
        if e.get("year"):
            year[str(e["year"])] += 1

    def top(counter, n=None):
        items = sorted(counter.items(), key=lambda kv: (-kv[1], kv[0]))
        return [{"value": k, "count": v} for k, v in (items[:n] if n else items)]

    return {
        "programs": top(prog),
        "topics": top(topic),
        "publications": top(pub),
        "countries": top(country),
        "years": sorted(({"value": k, "count": v} for k, v in year.items()),
                        key=lambda x: x["value"]),
        "kinds": top(kind),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=DEFAULT_OUT)
    args = ap.parse_args()

    print("Collecte des sources…")
    entries: list[dict] = []
    entries += iamcryptoki.collect()
    entries += collections.collect()

    print("Croisement documents <-> presse…")
    cross_link(entries)

    print("Enrichissement (programmes / thèmes / pays)…")
    for e in entries:
        if e["kind"] != "collection":   # collections déjà taguées
            enrich(e)

    print("Déduplication…")
    before = len(entries)
    entries = dedupe(entries)
    print(f"  {before} -> {len(entries)} entrées")

    # tri : documents/révélations par date décroissante, collections à part
    entries.sort(
        key=lambda e: (e["kind"] != "collection", e.get("date") or "0000"),
        reverse=True,
    )

    set_display_titles(entries)

    facets = build_facets(entries)
    dataset = {
        "content_hash": content_hash(entries),
        "stats": {
            "total": len(entries),
            "documents": sum(1 for e in entries if e["kind"] == "document"),
            "revelations": sum(1 for e in entries if e["kind"] == "revelation"),
            "collections": sum(1 for e in entries if e["kind"] == "collection"),
            "programs_detected": len(facets["programs"]),
        },
        "facets": facets,
        "entries": entries,
    }

    os.makedirs(os.path.dirname(args.out), exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as f:
        json.dump(dataset, f, ensure_ascii=False, indent=2)

    print(f"\n✓ Dataset écrit : {args.out}")
    print(f"  {dataset['stats']}")


if __name__ == "__main__":
    main()
