export default function ContactPage() {
  return (
    <main>
      <h1>Contactează-ne</h1>
      <form action="/api/contact" method="post">
        <label>Nume <input name="name" type="text" required /></label>
        <label>E-mail <input name="email" type="email" required /></label>
        <label>Telefon <input name="phone" type="tel" /></label>
        <label>Mesaj <textarea name="message" required /></label>
        <button type="submit">Trimite</button>
      </form>
    </main>
  );
}
