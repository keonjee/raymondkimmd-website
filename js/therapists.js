/* Hand therapy protocols: code screen, search, print one protocol.
   The code screen is a courtesy, not real security (static public site). No patient data here. */
(function () {
  "use strict";
  var CODE_HASH = "f9a5e33adabc037eb8c9425cfcdeb48390e0764a7d9a98b4f870c9e50fdb745a";
  var gate = document.getElementById("gate"), content = document.getElementById("pt-content");
  var target = location.hash.replace(/^#/, "");

  function check(raw) {
    var digits = String(raw || "").replace(/\D/g, "");
    return crypto.subtle.digest("SHA-256", new TextEncoder().encode(digits)).then(function (b) {
      return Array.prototype.map.call(new Uint8Array(b), function (x) { return ("0" + x.toString(16)).slice(-2); }).join("") === CODE_HASH;
    });
  }
  function openTarget(id) {
    var el = id && document.getElementById(id);
    if (el && el.classList.contains("pt")) { el.open = true; el.scrollIntoView(); }
  }
  function unlock() {
    gate.hidden = true; content.hidden = false;
    content.querySelectorAll(".pt-letter img").forEach(function (i) { i.loading = "eager"; });
    try { sessionStorage.setItem("rk-pt", "1"); } catch (e) { }
    openTarget(target);
  }
  var ok = false;
  try { ok = sessionStorage.getItem("rk-pt") === "1"; } catch (e) { }
  if (ok) unlock();
  document.getElementById("gate-form").addEventListener("submit", function (e) {
    e.preventDefault();
    var input = document.getElementById("gate-code"), err = document.getElementById("gate-err");
    check(input.value).then(function (good) {
      err.hidden = good;
      if (!good) { input.select(); return; }
      unlock();
      if (!target) window.scrollTo(0, 0);
    });
  });
  window.addEventListener("hashchange", function () {
    target = location.hash.replace(/^#/, "");
    if (!content.hidden) openTarget(target);
  });

  var items = Array.prototype.slice.call(content.querySelectorAll(".pt"));
  document.getElementById("pt-q").addEventListener("input", function () {
    var words = this.value.toLowerCase().split(/\s+/).filter(Boolean), any = false;
    items.forEach(function (d) {
      var t = d.querySelector("summary").textContent.toLowerCase() + " " + d.id.replace(/-/g, " ");
      d.hidden = !words.every(function (w) { return t.indexOf(w) > -1; });
      if (!d.hidden) any = true;
    });
    content.querySelectorAll(".pt-group").forEach(function (g) { g.hidden = !g.querySelector(".pt:not([hidden])"); });
    content.querySelectorAll(".pt-set").forEach(function (s) { s.hidden = !content.querySelector('.pt-group[data-set="' + s.id + '"]:not([hidden])'); });
    document.getElementById("pt-none").hidden = any;
  });

  content.addEventListener("click", function (e) {
    if (!e.target.classList.contains("pt-print")) return;
    var d = e.target.closest(".pt");
    items.forEach(function (x) { x.classList.toggle("printing", x === d); });
    // The letterhead is hidden on screen, so a lazy image would never load: load it now, and never wait long for it.
    var img = d.querySelector("img"), done = false;
    function go() { if (!done) { done = true; window.print(); } }
    img.loading = "eager";
    if (img.complete && img.naturalWidth) { go(); return; }
    img.addEventListener("load", go);
    img.addEventListener("error", go);
    setTimeout(go, 1500);
  });
})();
