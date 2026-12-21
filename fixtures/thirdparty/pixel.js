// "Third-party" advertising pixel (like Meta Pixel): sets _fbp and pings its collector.
document.cookie = "_fbp=fb.1.1700000000000.123456789; path=/; max-age=7776000; SameSite=Lax";
new Image().src = document.currentScript.src.replace("pixel.js", "collect.gif") + "?px=1&p=" + encodeURIComponent(location.pathname);
