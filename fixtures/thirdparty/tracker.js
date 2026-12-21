// "Third-party" analytics script served from a different host (localhost vs 127.0.0.1).
// Like a real tag, it sets first-party cookies and storage and pings its collector.
document.cookie = "_ga=GA1.1.123456789.1700000000; path=/; max-age=63072000; SameSite=Lax";
try { localStorage.setItem("_tp_seen", "1"); sessionStorage.setItem("_tp_session", "1"); } catch (e) {}
new Image().src = document.currentScript.src.replace("tracker.js", "collect.gif") + "?p=" + encodeURIComponent(location.pathname);
