export type EntryKind = "document" | "revelation" | "collection";

export interface Entry {
  id: string;
  kind: EntryKind;
  date: string | null;
  year: number | null;
  title: string;
  display_title: string;
  doc_label: string | null;
  slug: string;
  publication: string | null;
  publication_slug: string | null;
  country: string | null;
  source_url: string | null;
  document_url: string | null;
  local_path: string | null;
  archive: string;
  description: string | null;
  related_article_title?: string | null;
  count_hint?: string;
  programs: string[];
  topics: string[];
}

export interface Facet {
  value: string;
  count: number;
}

export interface Dataset {
  content_hash: string;
  stats: {
    total: number;
    documents: number;
    revelations: number;
    collections: number;
    programs_detected: number;
  };
  facets: {
    programs: Facet[];
    topics: Facet[];
    publications: Facet[];
    countries: Facet[];
    years: Facet[];
    kinds: Facet[];
  };
  entries: Entry[];
}
