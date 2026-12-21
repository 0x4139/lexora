export default function LoginPage() {
  return (
    <main>
      <h1>Autentificare în contul companiei</h1>
      <form action="/api/auth/callback/credentials" method="post">
        <label>E-mail de serviciu <input name="email" type="email" required /></label>
        <label>Parolă <input name="password" type="password" required /></label>
        <button type="submit">Autentificare</button>
      </form>
    </main>
  );
}
