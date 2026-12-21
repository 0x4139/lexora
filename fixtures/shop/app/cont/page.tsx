export default function AccountPage() {
  return (
    <main>
      <h1>Contul meu</h1>
      <form action="/api/auth/callback/credentials" method="post">
        <label>E-mail <input name="email" type="email" required /></label>
        <label>Parolă <input name="password" type="password" required /></label>
        <button type="submit">Autentificare</button>
      </form>
    </main>
  );
}
