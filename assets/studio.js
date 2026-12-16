/* Teilen-Knopf: Teilen-Menü des Geräts, sonst Link in die Zwischenablage */
(function () {
  var b = document.querySelector("[data-teilen]");
  if (!b) return;
  var m = document.querySelector("[data-teilen-meldung]");
  function sag(t) { if (!m) { if (!b.dataset.o) b.dataset.o = b.textContent; var o = b.dataset.o; b.textContent = t; clearTimeout(sag.t); sag.t = setTimeout(function () { b.textContent = o; }, 3000); return; } if (m) { m.textContent = t; clearTimeout(sag.t); sag.t = setTimeout(function () { m.textContent = ""; }, 6000); } }
  b.addEventListener("click", function () {
    var d = { title: document.title, text: b.getAttribute("data-text") || "", url: b.getAttribute("data-url") || location.href };
    if (navigator.share) {
      navigator.share(d).catch(function () {});
    } else if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(d.url).then(function () { sag(b.getAttribute("data-ok")); }, function () { sag(d.url); });
    } else { sag(d.url); }
  });
})();
