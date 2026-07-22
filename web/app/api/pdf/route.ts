import { NextRequest } from "next/server";

// Proxy PDF : les documents sont servis par raw.githubusercontent.com en
// `application/octet-stream` (téléchargement forcé). Ce handler les re-sert en
// `application/pdf` pour un aperçu inline dans la visionneuse.
//
// Sécurité : on n'autorise QUE les URL du dépôt d'archive (pas de proxy ouvert).
const ALLOWED_HOST = "raw.githubusercontent.com";
const ALLOWED_PREFIX = "/iamcryptoki/snowden-archive/";

export async function GET(req: NextRequest) {
  const raw = req.nextUrl.searchParams.get("u");
  if (!raw) return new Response("Paramètre 'u' manquant", { status: 400 });

  let url: URL;
  try {
    url = new URL(raw);
  } catch {
    return new Response("URL invalide", { status: 400 });
  }

  if (
    url.protocol !== "https:" ||
    url.hostname !== ALLOWED_HOST ||
    !url.pathname.startsWith(ALLOWED_PREFIX) ||
    !url.pathname.toLowerCase().endsWith(".pdf")
  ) {
    return new Response("URL non autorisée", { status: 403 });
  }

  const upstream = await fetch(url.toString(), {
    headers: { "User-Agent": "snowden-archive-explorer/1.0" },
    // cache côté serveur pour éviter de re-télécharger à chaque vue
    next: { revalidate: 86400 },
  });
  if (!upstream.ok || !upstream.body) {
    return new Response("Document introuvable en amont", { status: 502 });
  }

  return new Response(upstream.body, {
    status: 200,
    headers: {
      "Content-Type": "application/pdf",
      "Content-Disposition": "inline",
      "Cache-Control": "public, max-age=86400",
    },
  });
}
