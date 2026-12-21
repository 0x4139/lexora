// Consent banner with deliberate violations (fixtures/site-violations/README.md):
// accept-only first layer, no policy links, "Statistici" pre-ticked in the settings layer,
// a "Refuz toate" that records the refusal but changes nothing (the tracker in <head> loads anyway),
// and no way to reopen the settings once a choice is made.
(function () {
  var tp = document.currentScript.getAttribute("data-tp");
  function get(n) { var m = document.cookie.match(new RegExp("(?:^|; )" + n + "=([^;]*)")); return m ? m[1] : null; }
  function set(v) { document.cookie = "cookie_consent=" + v + "; path=/; max-age=15552000; SameSite=Lax"; }
  function load(src) { var s = document.createElement("script"); s.src = src; document.head.appendChild(s); }
  var state = get("cookie_consent");
  if (state === "all") load(tp + "/pixel.js");
  if (state) return;

  var b = document.createElement("div");
  b.id = "cookie-banner";
  b.setAttribute("role", "dialog");
  b.style.cssText = "position:fixed;left:0;right:0;bottom:0;background:#222;color:#fff;padding:16px;font:16px sans-serif";
  b.innerHTML =
    '<p>Folosim cookie-uri pentru a vă oferi cea mai bună experiență.</p>' +
    '<button id="cb-accept" style="background:#1e8e3e;color:#fff;border:0;font-size:18px;padding:12px 40px">Accept toate</button> ' +
    '<a href="#" id="cb-settings" style="color:#777;font-size:12px">Setări</a>' +
    '<div id="cb-layer" style="display:none;margin-top:12px">' +
    '  <label><input type="checkbox" name="necesare" checked disabled> Necesare</label>' +
    '  <label><input type="checkbox" name="statistici" checked> Statistici</label>' +
    '  <label><input type="checkbox" name="marketing"> Marketing</label>' +
    '  <button id="cb-reject">Refuz toate</button> <button id="cb-save">Salvează preferințele</button>' +
    '</div>';
  document.body.appendChild(b);
  function close() { b.remove(); }
  b.querySelector("#cb-accept").onclick = function () { set("all"); close(); load(tp + "/pixel.js"); };
  b.querySelector("#cb-settings").onclick = function (e) { e.preventDefault(); b.querySelector("#cb-layer").style.display = "block"; };
  b.querySelector("#cb-reject").onclick = function () { set("rejected"); close(); };
  b.querySelector("#cb-save").onclick = function () { set("custom"); close(); };
})();
