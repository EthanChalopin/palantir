"""
Accès réseau robuste pour les collectors : cache disque + retry exponentiel.

- Cache : les réponses sont stockées dans pipeline/.cache/ (clé = hash de l'URL)
  avec un TTL, pour éviter de re-télécharger et de taper le rate-limit GitHub
  (60 requêtes/h en anonyme) à chaque exécution.
- Retry : jusqu'à `retries` tentatives avec back-off exponentiel sur erreur réseau.
"""
import hashlib
import os
import time
import urllib.error
import urllib.request

UA = {"User-Agent": "snowden-archive-explorer/1.0 (research; +https://github.com/EthanChalopin/palantir)"}
CACHE_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".cache")


def _cache_path(url: str) -> str:
    key = hashlib.sha256(url.encode("utf-8")).hexdigest()[:24]
    return os.path.join(CACHE_DIR, key)


def fetch(url: str, *, retries: int = 3, backoff: float = 1.6,
          use_cache: bool = True, ttl: int = 86_400) -> bytes:
    """Récupère `url` (bytes), avec cache disque et retry. Lève la dernière
    exception réseau si toutes les tentatives échouent."""
    path = _cache_path(url)
    if use_cache and os.path.exists(path) and (time.time() - os.path.getmtime(path)) < ttl:
        with open(path, "rb") as f:
            return f.read()

    last_err: Exception | None = None
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=30) as r:
                data = r.read()
            if use_cache:
                os.makedirs(CACHE_DIR, exist_ok=True)
                with open(path, "wb") as f:
                    f.write(data)
            return data
        except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
            last_err = e
            if attempt < retries - 1:
                time.sleep(backoff ** attempt)
    # échec après toutes les tentatives : fallback sur un cache périmé s'il existe
    if use_cache and os.path.exists(path):
        with open(path, "rb") as f:
            return f.read()
    raise last_err if last_err else RuntimeError(f"Échec de récupération : {url}")
