export function NewsletterForm() {
  return (
    <form action="/api/newsletter" method="post">
      <label>Abonează-te la newsletter <input name="email" type="email" required /></label>
      <button type="submit">Abonare</button>
    </form>
  );
}
