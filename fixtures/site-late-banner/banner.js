// A banner the way many real sites load theirs: injected well after `load`, and its buttons do
// nothing for another moment, until the consent script has bound its handlers (README.md).
(function () {
  if (/(?:^|; )cookie_consent=/.test(document.cookie)) return;
  setTimeout(function () {
    var b = document.createElement("div");
    b.id = "cookie-banner";
    b.style.cssText = "position:fixed;left:0;right:0;bottom:0;background:#222;color:#fff;padding:16px";
    b.innerHTML = '<p>Folosim cookie-uri. Detalii în <a style="color:#fff" href="/politica-cookies.html">Politica de cookie-uri</a>.</p>' +
      '<button id="cb-accept" style="font-size:16px;padding:10px 30px">Accept toate</button> ' +
      '<button id="cb-reject" style="font-size:16px;padding:10px 30px">Refuz toate</button>';
    document.body.appendChild(b);
    setTimeout(function () {
      function choose(v) { document.cookie = "cookie_consent=" + v + "; path=/; max-age=15552000; SameSite=Lax"; b.remove(); }
      b.querySelector("#cb-accept").onclick = function () { choose("all"); };
      b.querySelector("#cb-reject").onclick = function () { choose("rejected"); };
    }, 1000);
  }, 1500);
})();
