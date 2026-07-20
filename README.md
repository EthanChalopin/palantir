# Snowden Archive Explorer

Application web d'**agrégation, de recherche et d'exploration** des documents divulgués par
Edward Snowden en 2013, rassemblés depuis les archives publiques et les publications de presse
du monde entier.

> ⚠️ **Note.** Ces documents ont été **publiés éditorialement** par des rédactions (The Guardian,
> The Washington Post, Der Spiegel, Le Monde…) puis archivés publiquement. Ce projet n'héberge
> pas un « dump » brut : il agrège des **métadonnées + liens** et référence des PDF déjà publiés.
> Usage strictement **documentaire et pédagogique**.

---

## ✨ Fonctionnalités

- **636 entrées** agrégées : 474 documents (PDF), 154 révélations de presse, 8 archives externes.
- **Recherche plein-texte** instantanée (Fuse.js) sur titres, programmes, médias, thèmes.
- **Filtres à facettes** : type, programme (PRISM, XKEYSCORE, TEMPORA…), année, pays, média.
- **Enrichissement automatique** : détection des noms de code de programmes, thèmes et pays.
- **Cross-linking** : chaque document est relié à son article de presse d'origine.

## 🏗️ Architecture

```
palantir/
├── pipeline/                  # Collecte de données (Python, sans dépendance externe)
│   ├── reference.py           # Dictionnaires : programmes, médias/pays, thèmes
│   ├── enrich.py              # Détection programmes / thèmes / pays
│   ├── collectors/
│   │   ├── iamcryptoki.py     # Source principale : dépôt GitHub (474 PDF + 156 liens)
│   │   └── collections.py     # Registre des archives externes (ACLU, CJFE, Intercept…)
│   └── build.py               # Orchestrateur → génère le dataset
└── web/                       # Application Next.js 14 (App Router, TypeScript)
    ├── app/                   # Pages + styles
    ├── components/            # Explorer (recherche/filtres) + EntryCard
    ├── lib/types.ts           # Types du dataset
    └── public/data/dataset.json   # Dataset généré par le pipeline
```

Le pipeline Python produit un fichier `dataset.json` que l'app Next.js charge côté client.
Comme le jeu de données est petit (~600 entrées), **aucune base de données ni serveur** n'est
nécessaire : recherche et filtres tournent entièrement dans le navigateur.

## 📋 Prérequis

- **Node.js ≥ 18** (testé avec Node 20) et **npm**
- **Python ≥ 3.10** (pour régénérer le dataset — optionnel, un `dataset.json` est déjà versionné)

## 🚀 Installation & lancement

### 1. Cloner le dépôt

```bash
git clone https://github.com/EthanChalopin/palantir.git
cd palantir
```

### 2. Lancer l'application web

```bash
cd web
npm install
npm run dev
```

Puis ouvrir **http://localhost:3000**.

> Le dépôt contient déjà `web/public/data/dataset.json` : l'app fonctionne immédiatement,
> sans avoir à exécuter le pipeline.

### 3. (Optionnel) Régénérer le dataset depuis les sources

Le pipeline n'utilise que la **bibliothèque standard Python** (aucun `pip install` requis) :

```bash
# depuis la racine du projet
python3 pipeline/build.py
# ou, raccourci depuis web/ :  npm run data
```

Cela reconstruit `web/public/data/dataset.json` à partir des sources en ligne.

## 🏭 Build de production

```bash
cd web
npm run build
npm start
```

## 🗂️ Sources de données

| Source | Éditeur | Contenu |
|---|---|---|
| [iamcryptoki/snowden-archive](https://github.com/iamcryptoki/snowden-archive) | communautaire | 474 PDF + timeline (source primaire mirrorée) |
| [NSA Documents Database](https://www.aclu.org/nsa-documents-search) | ACLU | Base filtrable (taxonomie juridique) |
| [Snowden Digital Surveillance Archive](https://snowdenarchive.cjfe.org/) | CJFE / U. Toronto | ~1 200 documents indexés |
| [SIDtoday](https://theintercept.com/snowden-sidtoday/) | The Intercept | Newsletters internes NSA |
| [The Germany File](https://www.spiegel.de/international/) | Der Spiegel | 53 PDF (espionnage Allemagne) |

Le registre complet est dans [`pipeline/collectors/collections.py`](pipeline/collectors/collections.py).

## 🔧 Extension

- **Ajouter une source** : créer un collector dans `pipeline/collectors/` renvoyant une liste de
  dicts normalisés, puis l'appeler dans `build.py`.
- **Ajouter un programme / thème** : compléter les dictionnaires de `pipeline/reference.py`.

## ⚖️ Avertissement légal

Les documents restent techniquement classifiés aux États-Unis. Ce projet se limite à agréger des
contenus **déjà publiés par la presse et archivés publiquement**, à des fins de recherche et
d'information. Aucune donnée non publiée n'est incluse.
