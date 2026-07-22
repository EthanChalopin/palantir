import Link from "next/link";
import { notFound } from "next/navigation";
import type { Metadata } from "next";
import { loadDataset } from "@/lib/dataset";

function flag(cc: string | null): string {
  if (!cc || cc.length !== 2) return "";
  const A = 0x1f1e6;
  return String.fromCodePoint(
    ...cc.toUpperCase().split("").map((c) => A + c.charCodeAt(0) - 65)
  );
}

function getEntry(id: string) {
  return loadDataset()?.entries.find((e) => e.id === id) ?? null;
}

export function generateMetadata({ params }: { params: { id: string } }): Metadata {
  const e = getEntry(params.id);
  return { title: e ? `${e.display_title} — Snowden Archive` : "Document introuvable" };
}

export default function DocPage({ params }: { params: { id: string } }) {
  const e = getEntry(params.id);
  if (!e) notFound();

  const pdfProxy = e.document_url ? `/api/pdf?u=${encodeURIComponent(e.document_url)}` : null;

  return (
    <div className="container doc-page">
      <Link href="/" className="back-link">
        ← Retour à l&apos;explorateur
      </Link>

      <div className="doc-header">
        <span className={`kind-tag ${e.kind}`}>{e.kind}</span>
        <h1>{e.display_title}</h1>
        {e.doc_label && <div className="doc-label">{e.doc_label}</div>}
      </div>

      <div className="doc-grid">
        <div className="doc-meta">
          <dl>
            {e.date && (
              <>
                <dt>Date</dt>
                <dd>{e.date}</dd>
              </>
            )}
            {e.publication && (
              <>
                <dt>Média</dt>
                <dd>
                  {flag(e.country)} {e.publication}
                </dd>
              </>
            )}
            <dt>Archive source</dt>
            <dd>{e.archive}</dd>
            {e.related_article_title && (
              <>
                <dt>Article associé</dt>
                <dd>{e.related_article_title}</dd>
              </>
            )}
          </dl>

          {e.programs.length > 0 && (
            <div className="doc-badges">
              <h3>Programmes</h3>
              <div className="badges">
                {e.programs.map((p) => (
                  <span key={p} className="badge">
                    {p}
                  </span>
                ))}
              </div>
            </div>
          )}
          {e.topics.length > 0 && (
            <div className="doc-badges">
              <h3>Thèmes</h3>
              <div className="badges">
                {e.topics.map((t) => (
                  <span key={t} className="badge topic">
                    {t}
                  </span>
                ))}
              </div>
            </div>
          )}

          <div className="doc-links">
            {e.document_url && (
              <a href={e.document_url} target="_blank" rel="noopener noreferrer">
                ▣ Télécharger le PDF brut
              </a>
            )}
            {e.source_url && (
              <a href={e.source_url} target="_blank" rel="noopener noreferrer">
                ↗ Lire l&apos;article de presse
              </a>
            )}
          </div>
        </div>

        <div className="doc-viewer">
          {pdfProxy ? (
            <iframe src={pdfProxy} title="Aperçu du document" className="pdf-frame" />
          ) : (
            <div className="empty">Aucun aperçu PDF disponible pour cette entrée.</div>
          )}
        </div>
      </div>
    </div>
  );
}
