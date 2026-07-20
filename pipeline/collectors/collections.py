"""
Collector : grandes collections / archives externes recensant les documents
Snowden. On ne miroir pas ces corpus (souvent volumineux ou scrappés) : on les
référence comme entrées de type "collection" avec un lien direct.

C'est la partie "liens" de la stratégie hybride, et la carte des sources pour
l'utilisateur : chaque entrée = un site où trouver les leaks.
"""

# Chaque collection : id, titre, éditeur, pays, URL, description, taille estimée.
COLLECTIONS = [
    {
        "id": "col-intercept-sidtoday",
        "title": "SIDtoday — Newsletters internes de la NSA",
        "publisher": "The Intercept",
        "country": "US",
        "url": "https://theintercept.com/snowden-sidtoday/",
        "repo": "https://github.com/theintercept/sidtoday",
        "count": "~4 000 articles (2003-2006)",
        "description": (
            "Newsletter interne de la Signals Intelligence Directorate de la NSA, "
            "publiée par batchs après revue éditoriale. Aussi disponible en PDF sur GitHub."
        ),
        "topics": ["NSA", "Renseignement interne"],
    },
    {
        "id": "col-aclu",
        "title": "NSA Documents Database",
        "publisher": "ACLU (American Civil Liberties Union)",
        "country": "US",
        "url": "https://www.aclu.org/nsa-documents-search",
        "repo": None,
        "count": "~500 documents",
        "description": (
            "Base filtrable par type de surveillance, autorité légale invoquée, "
            "finalité et source de la divulgation. Excellente taxonomie de référence."
        ),
        "topics": ["Taxonomie", "Juridique"],
    },
    {
        "id": "col-cjfe",
        "title": "Snowden Digital Surveillance Archive",
        "publisher": "CJFE / Université de Toronto",
        "country": "CA",
        "url": "https://snowdenarchive.cjfe.org/",
        "repo": None,
        "count": "~1 200 documents",
        "description": (
            "Première collection publique entièrement indexée et cherchable des "
            "documents Snowden publiés (descriptions, liens aux originaux, glossaire)."
        ),
        "topics": ["Index", "Recherche"],
    },
    {
        "id": "col-derspiegel-germany",
        "title": "NSA Documents on Germany",
        "publisher": "Der Spiegel",
        "country": "DE",
        "url": "https://www.spiegel.de/international/the-germany-file-of-edward-snowden-documents-available-for-download-a-975917.html",
        "repo": None,
        "count": "53 documents (PDF)",
        "description": "Documents relatifs à l'espionnage de l'Allemagne et à la coopération BND/NSA.",
        "topics": ["Allemagne", "BND"],
    },
    {
        "id": "col-icontherecord",
        "title": "IC on the Record",
        "publisher": "Office of the Director of National Intelligence (ODNI)",
        "country": "US",
        "url": "https://www.intelligence.gov/ic-on-the-record-database",
        "repo": None,
        "count": "Variable",
        "description": (
            "Documents déclassifiés officiellement par le renseignement américain "
            "en réaction aux révélations (versant gouvernemental)."
        ),
        "topics": ["Déclassifié", "Officiel"],
    },
    {
        "id": "col-internet-archive",
        "title": "Snowden / NSA collections",
        "publisher": "Internet Archive",
        "country": "US",
        "url": "https://archive.org/search?query=snowden+nsa+documents",
        "repo": None,
        "count": "Nombreux items",
        "description": "Documents individuels mirrorés (TREASURE MAP, dossiers Allemagne, etc.).",
        "topics": ["Miroir", "Fichiers"],
    },
    {
        "id": "col-electrospaces",
        "title": "Electrospaces.net",
        "publisher": "Electrospaces (analyse indépendante)",
        "country": "NL",
        "url": "https://www.electrospaces.net/",
        "repo": None,
        "count": "Analyses + index",
        "description": "Analyses techniques détaillées et catalogues de noms de code (SIGINT).",
        "topics": ["Analyse technique", "Noms de code"],
    },
    {
        "id": "col-iamcryptoki",
        "title": "The Snowden Archive (dépôt Git)",
        "publisher": "iamcryptoki",
        "country": None,
        "url": "https://github.com/iamcryptoki/snowden-archive",
        "repo": "https://github.com/iamcryptoki/snowden-archive",
        "count": "474 PDF + 156 liens presse",
        "description": (
            "Collection communautaire des documents publiés par les médias, avec "
            "timeline des révélations. C'est la source primaire mirrorée par cette app."
        ),
        "topics": ["Miroir", "Timeline"],
    },
]


def collect() -> list[dict]:
    out = []
    for c in COLLECTIONS:
        out.append({
            "id": c["id"],
            "kind": "collection",
            "date": None,
            "year": None,
            "title": c["title"],
            "slug": c["id"],
            "publication": c["publisher"],
            "publication_slug": c["publisher"],
            "country": c["country"],
            "source_url": c["url"],
            "document_url": c.get("repo"),
            "local_path": None,
            "archive": c["publisher"],
            "description": c["description"],
            "count_hint": c["count"],
            "programs": [],
            "topics": c["topics"],
        })
    print(f"  collections: {len(out)} archives externes référencées")
    return out


if __name__ == "__main__":
    import json
    print(json.dumps(collect(), indent=2, ensure_ascii=False))
