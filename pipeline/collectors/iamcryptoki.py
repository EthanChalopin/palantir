"""
Collector : dépôt GitHub `iamcryptoki/snowden-archive`.

Deux gisements de données dans ce dépôt :
  1. README.md  -> tableau chronologique "Timeline of Revelations" :
                   156 lignes (Date | Titre+lien article | Média).
                   => entrées de type "revelation" (couverture presse + lien).
  2. documents/ -> ~474 PDF réels, nommés `AAAAMMJJ-media__sujet.pdf`.
                   => entrées de type "document" (le document primaire mirroré).

On croise les deux quand c'est possible (même date + même média).
Aucune donnée n'est téléchargée ici : on lit l'arbre git + le README via
l'API GitHub / raw. Les PDF sont référencés par leur URL raw (miroir distant) ;
le téléchargement local complet est un script séparé (mirror.py).
"""
import json
import re
import urllib.request
from datetime import datetime

REPO = "iamcryptoki/snowden-archive"
BRANCH = "master"
RAW = f"https://raw.githubusercontent.com/{REPO}/{BRANCH}"
API_TREE = f"https://api.github.com/repos/{REPO}/git/trees/{BRANCH}?recursive=1"

UA = {"User-Agent": "snowden-archive-explorer/1.0 (research)"}


def _get(url: str) -> bytes:
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read()


def _slug(*parts: str) -> str:
    s = "-".join(p for p in parts if p)
    s = re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")
    return s


def _titleize(slug: str) -> str:
    """`verizon_215_secondary_order` -> `Verizon 215 Secondary Order`."""
    words = re.split(r"[_\-]+", slug)
    return " ".join(w.capitalize() if not w.isupper() else w for w in words if w)


# ---------------------------------------------------------------------------
# 1) PDF du dossier documents/
# ---------------------------------------------------------------------------
FILE_RE = re.compile(r"documents/(\d{4})/(\d{8})-([a-z0-9]+)__(.+)\.pdf$", re.I)


def collect_documents() -> list[dict]:
    tree = json.loads(_get(API_TREE))
    if tree.get("truncated"):
        print("  [warn] arbre GitHub tronqué — dataset possiblement incomplet")
    out = []
    for node in tree.get("tree", []):
        path = node.get("path", "")
        m = FILE_RE.search(path)
        if not m:
            continue
        year, ymd, media, topic = m.groups()
        try:
            date = datetime.strptime(ymd, "%Y%m%d").strftime("%Y-%m-%d")
        except ValueError:
            date = None
        out.append({
            "id": _slug(ymd, media, topic),
            "kind": "document",
            "date": date,
            "year": int(year),
            "title": _titleize(topic),
            "slug": topic,
            "publication_slug": media,
            "publication": None,          # résolu à l'enrichissement
            "country": None,
            "source_url": None,           # lien article (ajouté au merge si trouvé)
            "document_url": f"{RAW}/{path}",
            "local_path": path,
            "archive": "iamcryptoki/snowden-archive",
            "description": None,
        })
    return out


# ---------------------------------------------------------------------------
# 2) Timeline du README
# ---------------------------------------------------------------------------
# ligne type :  06/06/2013 | [Titre](url) | `The Guardian`
ROW_RE = re.compile(
    r"^\s*(\d{2}/\d{2}/\d{4})\s*\|\s*\[(.+?)\]\((https?://[^)]+)\)\s*\|\s*`([^`]+)`",
)


def collect_revelations() -> list[dict]:
    readme = _get(f"{RAW}/README.md").decode("utf-8", "replace")
    out = []
    for line in readme.splitlines():
        m = ROW_RE.match(line)
        if not m:
            continue
        ddmmyyyy, title, url, pub = m.groups()
        try:
            date = datetime.strptime(ddmmyyyy, "%d/%m/%Y").strftime("%Y-%m-%d")
            year = int(date[:4])
        except ValueError:
            date, year = None, None
        out.append({
            "id": _slug(date or "nd", _slug(title)[:40]),
            "kind": "revelation",
            "date": date,
            "year": year,
            "title": title.strip(),
            "slug": _slug(title),
            "publication_slug": pub.strip(),
            "publication": pub.strip(),
            "country": None,
            "source_url": url.strip(),      # lien vers l'article de presse
            "document_url": None,
            "local_path": None,
            "archive": "iamcryptoki/snowden-archive (README)",
            "description": None,
        })
    return out


def collect() -> list[dict]:
    docs = collect_documents()
    revs = collect_revelations()
    print(f"  iamcryptoki: {len(docs)} documents PDF, {len(revs)} révélations (README)")
    return docs + revs


if __name__ == "__main__":
    data = collect()
    print(json.dumps(data[:3], indent=2, ensure_ascii=False))
