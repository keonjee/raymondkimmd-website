// Mobile menu
document.querySelectorAll('.menu-toggle').forEach(function (btn) {
  btn.addEventListener('click', function () {
    var nav = document.getElementById('nav');
    var open = nav.classList.toggle('open');
    btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    var ko = document.documentElement.lang === 'ko';
    btn.textContent = open ? (ko ? '닫기' : 'Close') : (ko ? '메뉴' : 'Menu');
  });
});

// Footer year
document.querySelectorAll('[data-year]').forEach(function (el) {
  el.textContent = new Date().getFullYear();
});

// Conditions library: region chips + search
(function () {
  var lib = document.getElementById('library');
  if (!lib) return;
  var chips = document.querySelectorAll('.chip');
  var search = document.getElementById('cond-search');
  var empty = document.getElementById('cond-empty');
  var region = 'all';

  function apply() {
    var q = (search.value || '').trim().toLowerCase();
    var anyShown = false;
    lib.querySelectorAll('.region').forEach(function (sec) {
      var inRegion = region === 'all' || sec.dataset.region === region;
      var shownHere = 0;
      sec.querySelectorAll('.cond').forEach(function (c) {
        var hit = !q || c.textContent.toLowerCase().indexOf(q) !== -1 || plainText(c.dataset.terms || '').indexOf(plainText(q) || q) !== -1;
        c.style.display = inRegion && hit ? '' : 'none';
        if (inRegion && hit) shownHere++;
      });
      var treat = sec.querySelector('.treat');
      if (treat) treat.style.display = q ? 'none' : '';
      sec.style.display = shownHere ? '' : 'none';
      if (shownHere) anyShown = true;
    });
    empty.style.display = anyShown ? 'none' : 'block';
  }

  chips.forEach(function (chip) {
    chip.addEventListener('click', function () {
      chips.forEach(function (c) { c.setAttribute('aria-pressed', 'false'); });
      chip.setAttribute('aria-pressed', 'true');
      region = chip.dataset.region;
      apply();
    });
  });
  search.addEventListener('input', apply);
  function fromHash() {
    var hash = location.hash.replace('#', '');
    if (!hash) return;
    var target = document.querySelector('.chip[data-region="' + hash + '"]');
    if (target) target.click();
  }
  fromHash();
  window.addEventListener('hashchange', fromHash);
})();

// Close the mobile menu after picking a section link
document.querySelectorAll('.nav a').forEach(function (a) {
  a.addEventListener('click', function () {
    var nav = document.getElementById('nav'), btn = document.querySelector('.menu-toggle');
    if (nav.classList.contains('open') && btn) btn.click();
  });
});

// Open collapsible questions on guide pages while printing, then close them again
(function () {
  var opened = [];
  window.addEventListener("beforeprint", function () {
    document.querySelectorAll(".guide-body details:not([open])").forEach(function (d) { d.open = true; opened.push(d); });
  });
  window.addEventListener("afterprint", function () {
    opened.forEach(function (d) { d.open = false; });
    opened = [];
  });
})();

// Plain form for searching: lower case, no accents, apostrophes or punctuation
function plainText(t) {
  return t.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').normalize('NFC').replace(/['\u2018\u2019]/g, '').replace(/[^\p{L}\p{N}]+/gu, ' ').trim();
}

// After Surgery & Self-Care: find a guide by title, summary or everyday words (data-terms)
(function () {
  var q = document.getElementById('hub-q');
  if (!q) return;
  var none = document.getElementById('hub-none');
  var cards = Array.prototype.map.call(document.querySelectorAll('.hub .res'), function (c) {
    return { el: c, text: plainText(c.textContent + ' ' + (c.dataset.terms || '')) };
  });
  function apply() {
    var words = plainText(q.value).split(' ').filter(Boolean);
    var shown = 0;
    cards.forEach(function (c) {
      var hit = words.every(function (w) { return c.text.indexOf(w) !== -1; });
      c.el.hidden = !hit;
      if (hit) shown++;
    });
    document.querySelectorAll('.hub .res-grid').forEach(function (g) {
      var any = !!g.querySelector('.res:not([hidden])');
      g.hidden = !any;
      g.previousElementSibling.hidden = !any;
    });
    none.hidden = shown > 0;
  }
  q.addEventListener('input', apply);
  apply();
})();
