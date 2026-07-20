import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "Snowden Archive Explorer",
  description:
    "Exploration et recherche plein-texte des documents divulgués par Edward Snowden, agrégés depuis les archives publiques.",
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="fr">
      <body>{children}</body>
    </html>
  );
}
