export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="ro">
      <body>
        {children}
        <footer>
          <a href="/termeni">Termeni de utilizare</a>
          <a href="/politica-de-confidentialitate">Politica de confidențialitate</a>
          <a href="/acord-prelucrare-date">Acord de prelucrare a datelor</a>
        </footer>
      </body>
    </html>
  );
}
