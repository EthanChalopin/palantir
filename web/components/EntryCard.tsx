import Link from "next/link";
import { Entry } from "@/lib/types";
import { highlight } from "@/lib/highlight";

const KIND_LABEL: Record<string, string> = {
  document: "Document",
  revelation: "Presse",
  collection: "Archive",
};

// drapeau emoji depuis code pays ISO-2
function flag(cc: string | null): string {
  if (!cc || cc.length !== 2) return "";
  const A = 0x1f1e6;
  return String.fromCodePoint(
    ...cc.toUpperCase().split("").map((c) => A + c.charCodeAt(0) - 65)
  );
}

export default function EntryCard({ e, query = "" }: { e: Entry; query?: string }) {
  const title = highlight(e.display_title, query);

  return (
    <article className={`card k-${e.kind}`}>
      <div className="card-top">
        <h4>
          {e.kind === "document" ? (
            <Link href={`/doc/${e.id}`}>{title}</Link>
          ) : e.source_url ? (
            <a href={e.source_url} target="_blank" rel="noopener noreferrer">
              {title}
            </a>
          ) : (
            title
          )}
        </h4>
        <span className={`kind-tag ${e.kind}`}>{KIND_LABEL[e.kind] ?? e.kind}</span>
      </div>

      {e.doc_label && <div className="doc-label">{e.doc_label}</div>}

      <div className="meta">
        {e.date && <span className="date">{e.date}</span>}
        {e.publication && (
          <span>
            {flag(e.country)} {e.publication}
          </span>
        )}
        {e.kind === "collection" && e.count_hint && (
          <span className="count-hint">{e.count_hint}</span>
        )}
        <span className="flag">{e.archive}</span>
      </div>

      {e.description && <p className="desc">{highlight(e.description, query)}</p>}

      {(e.programs.length > 0 || e.topics.length > 0) && (
        <div className="badges">
          {e.programs.map((p) => (
            <span key={p} className="badge">
              {p}
            </span>
          ))}
          {e.topics.map((t) => (
            <span key={t} className="badge topic">
              {t}
            </span>
          ))}
        </div>
      )}

      <div className="links">
        {e.kind === "document" && (
          <Link href={`/doc/${e.id}`} className="detail-link">
            ▣ Fiche &amp; aperçu
          </Link>
        )}
        {e.document_url && (
          <a href={e.document_url} target="_blank" rel="noopener noreferrer">
            {e.kind === "collection" ? "Dépôt / GitHub ↗" : "PDF brut ↗"}
          </a>
        )}
        {e.source_url && (
          <a href={e.source_url} target="_blank" rel="noopener noreferrer">
            ↗ {e.kind === "collection" ? "Ouvrir l'archive" : "Article de presse"}
          </a>
        )}
      </div>
    </article>
  );
}
