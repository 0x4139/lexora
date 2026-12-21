import * as Sentry from "@sentry/nextjs";

Sentry.init({
  dsn: "https://public@o0.ingest.de.sentry.io/0",
  tracesSampleRate: 0.1,
  sendDefaultPii: false,
});
