import fs from "node:fs";
import path from "node:path";
import Explorer from "@/components/Explorer";
import { Dataset } from "@/lib/types";

// Stats lues au build (server component) pour l'en-tête ; l'exploration
// interactive est déléguée au composant client <Explorer>.
function loadStats(): Dataset["stats"] | null {
  try {
    const p = path.join(process.cwd(), "public", "data", "dataset.json");
    const d = JSON.parse(fs.readFileSync(p, "utf-8")) as Dataset;
    return d.stats;
  } catch {
    return null;
  }
}

export default function Page() {
  const stats = loadStats();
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

          {stats && (
            <div className="statbar">
              <div className="stat">
                <span className="num">{stats.total}</span>
                <span className="lbl">Entrées</span>
              </div>
              <div className="stat">
                <span className="num">{stats.documents}</span>
                <span className="lbl">Documents (PDF)</span>
              </div>
              <div className="stat">
                <span className="num">{stats.revelations}</span>
                <span className="lbl">Révélations presse</span>
              </div>
              <div className="stat">
                <span className="num">{stats.programs_detected}</span>
                <span className="lbl">Programmes</span>
              </div>
              <div className="stat">
                <span className="num">{stats.collections}</span>
                <span className="lbl">Archives sources</span>
              </div>
            </div>
          )}
        </div>
      </header>

      <div className="container">
        <Explorer />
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
