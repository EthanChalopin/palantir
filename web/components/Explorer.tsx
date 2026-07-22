"use client";

import { useEffect, useMemo, useState } from "react";
import { usePathname, useSearchParams } from "next/navigation";
import Fuse from "fuse.js";
import { Dataset, Entry, Facet } from "@/lib/types";
import EntryCard from "./EntryCard";

const FILTER_KEYS = ["kind", "year", "programs", "country", "publication", "topics"] as const;
type FilterKey = (typeof FILTER_KEYS)[number];
type Filters = Record<FilterKey, Set<string>>;

const PAGE = 40;

const SEARCH_PRESETS: { label: string; programs?: string[]; topics?: string[] }[] = [
  { label: "XKEYSCORE", programs: ["XKEYSCORE"] },
  { label: "PRISM", programs: ["PRISM"] },
  { label: "BOUNDLESS INFORMANT", programs: ["BOUNDLESS INFORMANT"] },
  { label: "MYSTIC", programs: ["MYSTIC"] },
  { label: "QUANTUM", programs: ["QUANTUM"] },
  { label: "BULLRUN / TURBINE", programs: ["BULLRUN", "TURBINE"] },
  { label: "Téléphonie", topics: ["Téléphonie", "Métadonnées", "Métadonnées téléphoniques"] },
  { label: "Espionnage dirigeants", topics: ["Espionnage de dirigeants", "Diplomatie"] },
  { label: "GCHQ / Five Eyes", topics: ["GCHQ / Five Eyes", "Five Eyes"] },
  { label: "Tor", topics: ["Anonymat / Tor"] },
];

const KIND_LABEL: Record<string, string> = {
  document: "Documents",
  revelation: "Presse",
  collection: "Archives",
};

const emptyFilters = (): Filters => ({
  kind: new Set(),
  year: new Set(),
  programs: new Set(),
  country: new Set(),
  publication: new Set(),
  topics: new Set(),
});

// ---- (dé)sérialisation de l'état vers la querystring (partage par lien) ----
function filtersFromParams(sp: URLSearchParams): Filters {
  const f = emptyFilters();
  for (const k of FILTER_KEYS) {
    const v = sp.get(k);
    if (v) v.split(",").filter(Boolean).forEach((x) => f[k].add(x));
  }
  return f;
}
function stateToQuery(query: string, filters: Filters): string {
  const sp = new URLSearchParams();
  if (query.trim()) sp.set("q", query.trim());
  for (const k of FILTER_KEYS) if (filters[k].size) sp.set(k, Array.from(filters[k]).join(","));
  return sp.toString();
}

export default function Explorer({ data }: { data: Dataset }) {
  const pathname = usePathname();
  const searchParams = useSearchParams();

  // état initialisé depuis l'URL (permet le partage d'une recherche par lien)
  const [query, setQuery] = useState(() => searchParams.get("q") ?? "");
  const [filters, setFilters] = useState<Filters>(() =>
    filtersFromParams(new URLSearchParams(searchParams.toString()))
  );
  const [activePreset, setActivePreset] = useState<string | null>(null);
  const [visible, setVisible] = useState(PAGE);

  // synchronise l'état -> URL sans déclencher de navigation serveur
  useEffect(() => {
    const qs = stateToQuery(query, filters);
    window.history.replaceState(null, "", qs ? `${pathname}?${qs}` : pathname);
  }, [query, filters, pathname]);

  // Index de recherche Fuse (construit une seule fois par dataset)
  const fuse = useMemo(
    () =>
      new Fuse(data.entries, {
        keys: [
          { name: "display_title", weight: 3 },
          { name: "title", weight: 2 },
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
      }),
    [data]
  );

  const toggle = (key: FilterKey, value: string) => {
    setActivePreset(null);
    setFilters((prev) => {
      const next = { ...prev, [key]: new Set(prev[key]) };
      next[key].has(value) ? next[key].delete(value) : next[key].add(value);
      return next;
    });
  };

  const applyPreset = (preset: (typeof SEARCH_PRESETS)[number]) => {
    const next = emptyFilters();
    preset.programs?.forEach((p) => next.programs.add(p));
    preset.topics?.forEach((t) => next.topics.add(t));
    setFilters(next);
    setActivePreset(preset.label);
    setQuery("");
  };

  const activeCount = Object.values(filters).reduce((n, s) => n + s.size, 0);
  const hasState = activeCount > 0 || query.trim().length > 0;
  const resetAll = () => {
    setFilters(emptyFilters());
    setQuery("");
    setActivePreset(null);
  };

  const results = useMemo(() => {
    const base: Entry[] =
      query.trim().length >= 2 ? fuse.search(query.trim()).map((r) => r.item) : data.entries;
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

  // réinitialise la pagination quand la sélection change
  useEffect(() => setVisible(PAGE), [query, filters]);

  const chipGroup = (
    title: string,
    key: FilterKey,
    facets: Facet[],
    labelFn: (v: string) => string = (v) => v
  ) => (
    <div className="facet-group">
      <h3>{title}</h3>
      {facets.map((f) => {
        const active = filters[key].has(f.value);
        return (
          <button
            key={f.value}
            type="button"
            className={`chip ${active ? "active" : ""}`}
            aria-pressed={active}
            onClick={() => toggle(key, f.value)}
          >
            {labelFn(f.value)} <span className="c">{f.count}</span>
          </button>
        );
      })}
    </div>
  );

  return (
    <div className="layout">
      <aside className="sidebar">
        <div className="preset-bar">
          <h3>Dossiers Snowden</h3>
          <div className="presets">
            {SEARCH_PRESETS.map((p) => (
              <button
                key={p.label}
                type="button"
                className={`preset ${activePreset === p.label ? "active" : ""}`}
                onClick={() => applyPreset(p)}
              >
                {p.label}
              </button>
            ))}
          </div>
          {hasState && (
            <button className="clear-btn" onClick={resetAll}>
              ✕ Réinitialiser{activeCount > 0 ? ` (${activeCount})` : ""}
            </button>
          )}
        </div>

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
            aria-label="Recherche plein-texte"
            autoFocus
          />
          <span className="count">{results.length} résultats</span>
        </div>

        <div className="results">
          {results.length === 0 ? (
            <div className="empty">
              Aucun résultat. Élargissez la recherche ou réinitialisez les filtres.
            </div>
          ) : (
            results.slice(0, visible).map((e) => <EntryCard key={e.id} e={e} query={query} />)
          )}
        </div>

        {results.length > visible && (
          <div className="load-more">
            <button className="clear-btn" onClick={() => setVisible((v) => v + PAGE)}>
              Afficher plus ({results.length - visible} restants)
            </button>
          </div>
        )}
      </main>
    </div>
  );
}
