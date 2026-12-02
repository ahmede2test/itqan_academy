/* TEATRO — menu page: live search within categories + rail scroll-spy */
(function () {
  'use strict';

  var isAr = (document.documentElement.lang || 'ar').indexOf('ar') === 0;

  /* ── search ─────────────────────────────────────────────── */
  var input = document.getElementById('menuSearch');
  var empty = document.getElementById('menuEmpty');
  var sections = Array.prototype.slice.call(document.querySelectorAll('.mp-sec'));
  var items = Array.prototype.slice.call(document.querySelectorAll('.mp-item'));

  function norm(s) {
    return (s || '')
      .replace(/[\u064B-\u065F\u0670]/g, '')      // Arabic diacritics
      .replace(/[أإآٱ]/g, 'ا')
      .replace(/ى/g, 'ي')
      .replace(/ة/g, 'ه')
      .replace(/[ـ]/g, '')
      .toLowerCase()
      .trim();
  }

  /* pre-index each item's searchable text */
  items.forEach(function (el) {
    el.setAttribute('data-search', norm(el.textContent));
  });

  var filter = function (q) {
    var query = norm(q);
    var anyVisible = false;

    sections.forEach(function (sec) {
      var hits = 0;
      Array.prototype.forEach.call(sec.querySelectorAll('.mp-item'), function (it) {
        var match = !query || it.getAttribute('data-search').indexOf(query) !== -1;
        it.hidden = !match;
        if (match) hits++;
      });
      /* keep a section only when it has visible items (or nothing is being searched) */
      var keep = !query || hits > 0;
      sec.hidden = !keep;
      if (keep && hits > 0) anyVisible = true;
    });

    if (empty) empty.style.display = (query && !anyVisible) ? 'block' : 'none';
  };

  if (input) {
    var t = null;
    input.addEventListener('input', function () {
      window.clearTimeout(t);
      t = window.setTimeout(function () { filter(input.value); }, 120);
    });
    input.addEventListener('search', function () { filter(input.value); });
    /* Esc clears the search */
    input.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') { input.value = ''; filter(''); }
    });
  }

  /* ── rail scroll-spy ────────────────────────────────────── */
  var railLinks = Array.prototype.slice.call(document.querySelectorAll('[data-rail]'));
  if (railLinks.length && 'IntersectionObserver' in window) {
    var map = {};
    railLinks.forEach(function (a) { map[a.getAttribute('data-rail')] = a; });

    var spy = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) return;
        railLinks.forEach(function (a) { a.removeAttribute('aria-current'); });
        var link = map[en.target.id];
        if (link) link.setAttribute('aria-current', 'true');
      });
    }, { rootMargin: '-38% 0px -55% 0px' });

    sections.forEach(function (s) { spy.observe(s); });
  }

  /* keep the active pill in view on narrow screens */
  if (railLinks.length) {
    var scroller = document.querySelector('.mp-rail__in');
    if (scroller) {
      var mo = new MutationObserver(function () {
        var cur = scroller.querySelector('[aria-current="true"]');
        if (!cur) return;
        var r = cur.getBoundingClientRect();
        var sr = scroller.getBoundingClientRect();
        if (r.left < sr.left || r.right > sr.right) {
          cur.scrollIntoView({ inline: 'center', block: 'nearest', behavior: 'smooth' });
        }
      });
      railLinks.forEach(function (a) {
        mo.observe(a, { attributes: true, attributeFilter: ['aria-current'] });
      });
    }
  }
})();
