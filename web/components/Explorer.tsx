"use client";

import { useMemo, useState } from "react";
import Fuse from "fuse.js";
import { Dataset, Entry, Facet } from "@/lib/types";
import EntryCard from "./EntryCard";

type FilterKey = "kind" | "year" | "programs" | "country" | "publication" | "topics";
type Filters = Record<FilterKey, Set<string>>;

const SEARCH_PRESETS = [
  {
    label: "XKEYSCORE",
    programs: ["XKEYSCORE"],
  },
  {
    label: "PRISM",
    programs: ["PRISM"],
  },
  {
    label: "BOUNDLESS INFORMANT",
    programs: ["BOUNDLESS INFORMANT"],
  },
  {
    label: "MYSTIC",
    programs: ["MYSTIC"],
  },
  {
    label: "QUANTUM",
    programs: ["QUANTUM"],
  },
  {
    label: "BULLRUN / TURBINE",
    programs: ["BULLRUN", "TURBINE"],
  },
  {
    label: "Téléphonie",
    topics: ["Téléphonie", "Métadonnées", "Métadonnées téléphoniques"],
  },
  {
    label: "Espionnage dirigeants",
    topics: ["Espionnage de dirigeants", "Diplomatie"],
  },
  {
    label: "GCHQ / Five Eyes",
    topics: ["GCHQ / Five Eyes", "Five Eyes"],
  },
  {
    label: "Tor",
    topics: ["Anonymat / Tor"],
  },
];

const emptyFilters = (): Filters => ({
  kind: new Set(),
  year: new Set(),
  programs: new Set(),
  country: new Set(),
  publication: new Set(),
  topics: new Set(),
});

const KIND_LABEL: Record<string, string> = {
  document: "Documents",
  revelation: "Presse",
  collection: "Archives",
};

export default function Explorer({ data }: { data: Dataset }) {
  const [query, setQuery] = useState("");
  const [filters, setFilters] = useState<Filters>(emptyFilters);
  const [activePreset, setActivePreset] = useState<string | null>(null);

  const applyPreset = (preset: { label: string; programs?: string[]; topics?: string[] }) => {
    const next = emptyFilters();
    if (preset.programs) {
      preset.programs.forEach((p) => next.programs.add(p));
    }
    if (preset.topics) {
      preset.topics.forEach((t) => next.topics.add(t));
    }
    setFilters(next);
    setActivePreset(preset.label);
    setQuery("");
  };

  const resetPreset = () => {
    setActivePreset(null);
    setFilters(emptyFilters());
    setQuery("");
  };

  // Index de recherche Fuse (construit une seule fois par dataset)
  const fuse = useMemo(() => {
    if (!data) return null;
    return new Fuse(data.entries, {
      keys: [
        { name: "title", weight: 3 },
        { name: "related_article_title", weight: 2 },
        { name: "programs", weight: 2 },
        { name: "publication", weight: 1 },
        { name: "topics", weight: 1 },
        { name: "description", weight: 1 },
        { name: "slug", weight: 0.5 },
      ],
      threshold: 0.34,
      ignoreLocation: true,
      minMatchCharLength: 2,
    });
  }, [data]);

  const toggle = (key: FilterKey, value: string) => {
    setFilters((prev) => {
      const next = { ...prev, [key]: new Set(prev[key]) };
      next[key].has(value) ? next[key].delete(value) : next[key].add(value);
      return next;
    });
  };

  const activeCount = Object.values(filters).reduce((n, s) => n + s.size, 0);
  const clearAll = () => {
    resetPreset();
  };

  const results = useMemo(() => {
    if (!data) return [];
    const base: Entry[] =
      query.trim().length >= 2 && fuse
        ? fuse.search(query.trim()).map((r) => r.item)
        : data.entries;

    return base.filter((e) => {
      if (filters.kind.size && !filters.kind.has(e.kind)) return false;
      if (filters.year.size && !(e.year && filters.year.has(String(e.year)))) return false;
      if (filters.country.size && !(e.country && filters.country.has(e.country))) return false;
      if (filters.publication.size && !(e.publication && filters.publication.has(e.publication)))
        return false;
      if (filters.programs.size && !e.programs.some((p) => filters.programs.has(p))) return false;
      if (filters.topics.size && !e.topics.some((t) => filters.topics.has(t))) return false;
      return true;
    });
  }, [data, fuse, query, filters]);


  const chipGroup = (
    title: string,
    key: FilterKey,
    facets: Facet[],
    labelFn: (v: string) => string = (v) => v
  ) => (
    <div className="facet-group">
      <h3>{title}</h3>
      {facets.map((f) => (
        <span
          key={f.value}
          className={`chip ${filters[key].has(f.value) ? "active" : ""}`}
          onClick={() => toggle(key, f.value)}
        >
          {labelFn(f.value)} <span className="c">{f.count}</span>
        </span>
      ))}
    </div>
  );

  const presetButton = (preset: { label: string; programs?: string[]; topics?: string[] }) => (
    <button
      key={preset.label}
      className={`preset ${activePreset === preset.label ? "active" : ""}`}
      onClick={() => applyPreset(preset)}
    >
      {preset.label}
    </button>
  );

  return (
    <div className="layout">
      <aside className="sidebar">
        <div className="preset-bar">
          <h3>Dossiers Snowden</h3>
          <div className="presets">{SEARCH_PRESETS.map(presetButton)}</div>
          <button className="clear-btn" onClick={resetPreset}>
            Réinitialiser
          </button>
        </div>
        {activeCount > 0 && (
          <div style={{ marginBottom: 18 }}>
            <button className="clear-btn" onClick={clearAll}>
              ✕ Réinitialiser ({activeCount})
            </button>
          </div>
        )}
        {chipGroup("Type", "kind", data.facets.kinds, (v) => KIND_LABEL[v] ?? v)}
        {chipGroup("Programme", "programs", data.facets.programs.slice(0, 16))}
        {chipGroup("Méthodes & Thèmes", "topics", data.facets.topics.slice(0, 16))}
        {chipGroup("Année", "year", data.facets.years)}
        {chipGroup("Pays du média", "country", data.facets.countries)}
        {chipGroup("Média", "publication", data.facets.publications.slice(0, 12))}
      </aside>

      <main>
        <div className="searchbar">
          <span className="icon">⌕</span>
          <input
            type="text"
            placeholder="Rechercher un document, un programme (PRISM, XKEYSCORE…), un média…"
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            autoFocus
          />
          <span className="count">{results.length} résultats</span>
        </div>

        <div className="results">
          {results.length === 0 ? (
            <div className="empty">Aucun résultat. Élargissez la recherche ou réinitialisez les filtres.</div>
          ) : (
            results.slice(0, 300).map((e) => <EntryCard key={e.id} e={e} />)
          )}
        </div>
        {results.length > 300 && (
          <div className="empty" style={{ paddingTop: 24 }}>
            {results.length - 300} résultats supplémentaires — affinez votre recherche.
          </div>
        )}
      </main>
    </div>
  );
}
