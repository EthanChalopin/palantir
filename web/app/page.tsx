import fs from "node:fs";
import path from "node:path";
import Explorer from "@/components/Explorer";
import { Dataset } from "@/lib/types";

// Le dataset est chargé côté serveur au moment du rendu.
function loadDataset(): Dataset | null {
  try {
    const p = path.join(process.cwd(), "public", "data", "dataset.json");
    return JSON.parse(fs.readFileSync(p, "utf-8")) as Dataset;
  } catch {
    return null;
  }
}

export default function Page() {
  const data = loadDataset();
  return (
    <>
      <header className="masthead">
        <div className="container">
          <span className="classification">TOP SECRET // COMINT // ARCHIVE PUBLIQUE</span>
          <h1>Snowden Archive Explorer</h1>
          <p className="subtitle">
            Recherche et exploration des documents divulgués par Edward Snowden (2013), agrégés
            depuis les archives publiques et les publications de presse du monde entier.
          </p>
          <p className="disclaimer">
            Ces documents ont été publiés par des rédactions (The Guardian, The Washington Post, Der
            Spiegel, Le Monde…) et archivés publiquement. Il ne s&apos;agit pas d&apos;un dump brut :
            seuls les documents sélectionnés et publiés éditorialement figurent ici. Usage
            documentaire et pédagogique.
          </p>

          {data ? (
            <div className="statbar">
              <div className="stat">
                <span className="num">{data.stats.total}</span>
                <span className="lbl">Entrées</span>
              </div>
              <div className="stat">
                <span className="num">{data.stats.documents}</span>
                <span className="lbl">Documents (PDF)</span>
              </div>
              <div className="stat">
                <span className="num">{data.stats.revelations}</span>
                <span className="lbl">Révélations presse</span>
              </div>
              <div className="stat">
                <span className="num">{data.stats.programs_detected}</span>
                <span className="lbl">Programmes</span>
              </div>
              <div className="stat">
                <span className="num">{data.stats.collections}</span>
                <span className="lbl">Archives sources</span>
              </div>
            </div>
          ) : (
            <div className="empty">
              Impossible de charger le dataset. Relancer le pipeline : <code>npm run data</code>
            </div>
          )}
        </div>
      </header>

      <div className="container">
        {data ? (
          <section className="guide">
            <h2>Explorer l’affaire Snowden</h2>
            <p>
              Utilisez l’app comme un outil de recherche et de compréhension :
              découvrez les grandes révélations techniques, les méthodes de
              surveillance ciblées et le rôle de GCHQ / Five Eyes.
            </p>
            <div className="guide-grid">
              <article>
                <h3>Révélations techniques</h3>
                <p>Accédez aux programmes Snowden majeurs : XKEYSCORE, PRISM, BOUNDLESS INFORMANT, MYSTIC, QUANTUM, BULLRUN/TURBINE.</p>
              </article>
              <article>
                <h3>Méthodes de surveillance</h3>
                <p>Analysez les cibles et techniques : téléphonie, métadonnées, espionnage de dirigeants, géants du web, cyberoffensives et Tor.</p>
              </article>
              <article>
                <h3>Five Eyes / GCHQ</h3>
                <p>Comprenez la dimension anglo-américaine de l’affaire et l’implication des réseaux de renseignement alliés.</p>
              </article>
            </div>
          </section>
        ) : null}
        {data ? <Explorer data={data} /> : null}
      </div>

      <footer className="footer">
        <div className="container">
          Données agrégées via <code>pipeline/build.py</code> depuis{" "}
          <a href="https://github.com/iamcryptoki/snowden-archive" target="_blank" rel="noreferrer">
            iamcryptoki/snowden-archive
          </a>{" "}
          + registre de collections externes (ACLU, CJFE/U. Toronto, The Intercept, Der Spiegel…).
          Relancer la collecte : <code>npm run data</code>.
        </div>
      </footer>
    </>
  );
}
