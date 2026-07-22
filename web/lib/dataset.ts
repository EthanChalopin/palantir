import fs from "node:fs";
import path from "node:path";
import { Dataset } from "./types";

// Chargement du dataset côté serveur (lecture fichier). Mémoïsé par module.
let cache: Dataset | null | undefined;

export function loadDataset(): Dataset | null {
  if (cache !== undefined) return cache;
  try {
    const p = path.join(process.cwd(), "public", "data", "dataset.json");
    cache = JSON.parse(fs.readFileSync(p, "utf-8")) as Dataset;
  } catch {
    cache = null;
  }
  return cache;
}
