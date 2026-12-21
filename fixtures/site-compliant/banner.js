// Compliant twin of fixtures/site-violations/banner.js: nothing non-essential before consent,
// "Refuz toate" next to "Accept toate" with the same look, policy links in the banner, no
// pre-ticked categories, and a "Setări cookie-uri" footer link that reopens the banner.
(function () {
  var tp = document.currentScript.getAttribute("data-tp");
  function get(n) { var m = document.cookie.match(new RegExp("(?:^|; )" + n + "=([^;]*)")); return m ? m[1] : null; }
  function set(v) { document.cookie = "cookie_consent=" + v + "; path=/; max-age=15552000; SameSite=Lax"; }
  function load(src) { var s = document.createElement("script"); s.src = src; document.head.appendChild(s); }
  function apply(state) {
    if (state !== "all") return;
    load(tp + "/tracker.js");                                                  // statistici: _ga
    load(tp + "/pixel.js");                                                    // marketing: _fbp
    document.cookie = "pll_language=ro; path=/; max-age=31536000; SameSite=Lax";  // preferințe
    document.cookie = "fixture_ab=b; path=/; max-age=2592000; SameSite=Lax";      // not in any table
  }
  var btn = "min-width:180px;background:#1a4f8b;color:#fff;border:0;font-size:16px;padding:12px 16px;margin-right:8px";
  function show() {
    if (document.getElementById("cookie-banner")) return;
    var b = document.createElement("div");
    b.id = "cookie-banner";
    b.setAttribute("role", "dialog");
    b.style.cssText = "position:fixed;left:0;right:0;bottom:0;background:#fff;color:#111;padding:16px;" +
      "border-top:2px solid #1a4f8b;font:16px sans-serif";
    b.innerHTML =
      '<p>Folosim cookie-uri strict necesare și, numai cu acordul dumneavoastră, cookie-uri de preferințe, ' +
      'statistică și marketing. Detalii în <a href="/politica-cookies.html">Politica de cookie-uri</a> și ' +
      '<a href="/politica-de-confidentialitate.html">Politica de confidențialitate</a>.</p>' +
      '<button id="cb-reject" style="' + btn + '">Refuz toate</button>' +
      '<button id="cb-accept" style="' + btn + '">Accept toate</button>' +
      '<button id="cb-settings" style="' + btn + '">Setări</button>' +
      '<div id="cb-layer" style="display:none;margin-top:12px">' +
      '  <label><input type="checkbox" name="necesare" checked disabled> Strict necesare</label>' +
      '  <label><input type="checkbox" name="preferinte"> Preferințe</label>' +
      '  <label><input type="checkbox" name="statistici"> Statistici</label>' +
      '  <label><input type="checkbox" name="marketing"> Marketing</label>' +
      '  <button id="cb-save" style="' + btn + '">Salvează preferințele</button>' +
      '</div>';
    document.body.appendChild(b);
    function choose(v) { set(v); b.remove(); apply(v); }
    b.querySelector("#cb-accept").onclick = function () { choose("all"); };
    b.querySelector("#cb-reject").onclick = function () { choose("rejected"); };
    b.querySelector("#cb-settings").onclick = function () { b.querySelector("#cb-layer").style.display = "block"; };
    b.querySelector("#cb-save").onclick = function () {
      var all = ["preferinte", "statistici", "marketing"].every(function (n) {
        return b.querySelector('input[name="' + n + '"]').checked; });
      choose(all ? "all" : "rejected");
    };
  }
  window.openCookieSettings = show;
  var state = get("cookie_consent");
  if (state) apply(state); else show();
})();
