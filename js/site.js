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
        var hit = !q || c.textContent.toLowerCase().indexOf(q) !== -1;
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
