import Script from "next/script";

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="ro">
      <head>
        <Script src="https://www.googletagmanager.com/gtag/js?id=G-TEST123" strategy="afterInteractive" />
        <Script id="ga" strategy="afterInteractive">{`
          window.dataLayer = window.dataLayer || [];
          function gtag(){dataLayer.push(arguments);}
          gtag('js', new Date());
          gtag('config', 'G-TEST123');
        `}</Script>
      </head>
      <body>
        {children}
        <footer>
          <a href="/termeni-si-conditii">Termeni și condiții</a>
          <a href="/politica-de-confidentialitate">Politica de confidențialitate</a>
        </footer>
      </body>
    </html>
  );
}
