/* TEATRO — menu tabs + search
   WAI-ARIA tabs (arrow keys, Home/End, deep links) with an in-tab search. */
(function () {
  'use strict';

  var root = document.documentElement;
  var lang = root.lang || 'ar';
  var isAr = lang.indexOf('ar') === 0;
  var STORE = 'teatro.menu.tab';

  var tabs = Array.prototype.slice.call(document.querySelectorAll('.mpt'));
  var panels = Array.prototype.slice.call(document.querySelectorAll('.mp-panel'));
  if (!tabs.length || !panels.length) return;

  var input = document.getElementById('menuSearch');
  var empty = document.getElementById('menuEmpty');
  var bar = document.querySelector('.mp-bar');
  var current = 0;

  var panelFor = function (id) { return document.getElementById('panel-' + id); };
  var tabFor = function (id) { return document.getElementById('tab-' + id); };

  /* ── normalisation for Arabic search ────────────────────── */
  function norm(s) {
    return (s || '')
      .replace(/[\u064B-\u065F\u0670]/g, '')
      .replace(/[أإآٱ]/g, 'ا')
      .replace(/ى/g, 'ي')
      .replace(/ة/g, 'ه')
      .replace(/ـ/g, '')
      .toLowerCase()
      .trim();
  }

  /* ── tab switching ──────────────────────────────────────── */
  function select(index, opts) {
    opts = opts || {};
    if (index < 0 || index >= tabs.length) return;
    current = index;

    tabs.forEach(function (t, i) {
      var on = i === index;
      t.setAttribute('aria-selected', on ? 'true' : 'false');
      t.tabIndex = on ? 0 : -1;
    });
    panels.forEach(function (p, i) {
      p.hidden = i !== index;
    });

    /* keep the active pill visible on narrow screens */
    var t = tabs[index];
    if (bar && t) {
      var wrap = bar.querySelector('.mpt-wrap');
      if (wrap) {
        var r = t.getBoundingClientRect();
        var wr = wrap.getBoundingClientRect();
        if (r.left < wr.left || r.right > wr.right) {
          t.scrollIntoView({ inline: 'center', block: 'nearest', behavior: opts.instant ? 'auto' : 'smooth' });
        }
      }
    }

    /* clear any leftover search state when the user changes tab */
    if (input && input.value && !opts.keepSearch) {
      input.value = '';
      resetSearch();
    }

    try { sessionStorage.setItem(STORE, tabs[index].getAttribute('data-tab')); } catch (e) { /* ignore */ }

    /* update the URL hash without jumping */
    var id = tabs[index].getAttribute('data-tab');
    if (opts.updateUrl !== false && history.replaceState) {
      history.replaceState(null, '', '#' + id);
    }
    if (opts.focus) tabs[index].focus();
  }

  tabs.forEach(function (t, i) {
    t.addEventListener('click', function () { select(i); });

    t.addEventListener('keydown', function (e) {
      var k = e.key;
      var rtl = root.dir === 'rtl';
      var next = null;
      if (k === 'ArrowRight') next = rtl ? i - 1 : i + 1;
      else if (k === 'ArrowLeft') next = rtl ? i + 1 : i - 1;
      else if (k === 'Home') next = 0;
      else if (k === 'End') next = tabs.length - 1;
      else if (k === 'Enter' || k === ' ') { e.preventDefault(); select(i); return; }
      if (next === null) return;
      e.preventDefault();
      if (next < 0) next = tabs.length - 1;
      if (next >= tabs.length) next = 0;
      select(next, { focus: true });
    });
  });

  /* ── search inside the active panel ─────────────────────── */
  function resetSearch() {
    if (empty) empty.hidden = true;
    panels.forEach(function (p) {
      Array.prototype.forEach.call(p.querySelectorAll('.mp-grp'), function (g) { g.hidden = false; });
      Array.prototype.forEach.call(p.querySelectorAll('.mp-item'), function (it) { it.hidden = false; });
    });
  }

  function search(q) {
    var query = norm(q);
    if (!query) { resetSearch(); return; }

    var panel = panels[current];
    var hits = 0;

    Array.prototype.forEach.call(panel.querySelectorAll('.mp-grp'), function (grp) {
      var visible = 0;
      Array.prototype.forEach.call(grp.querySelectorAll('.mp-item'), function (it) {
        var hay = it.getAttribute('data-search') || norm(it.textContent);
        var match = hay.indexOf(query) !== -1;
        it.hidden = !match;
        if (match) visible++;
      });
      grp.hidden = visible === 0;
      hits += visible;
    });

    if (empty) empty.hidden = hits !== 0;
  }

  if (input) {
    var timer = null;
    input.addEventListener('input', function () {
      window.clearTimeout(timer);
      timer = window.setTimeout(function () { search(input.value); }, 110);
    });
    input.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') { input.value = ''; resetSearch(); input.blur(); }
    });
  }

  /* ── deep link / restore ────────────────────────────────── */
  function fromHash() {
    var h = (location.hash || '').replace('#', '');
    if (!h) return -1;
    for (var i = 0; i < tabs.length; i++) {
      if (tabs[i].getAttribute('data-tab') === h) return i;
    }
    return -1;
  }

  var initial = fromHash();
  if (initial < 0) {
    try {
      var saved = sessionStorage.getItem(STORE);
      if (saved) {
        for (var i = 0; i < tabs.length; i++) {
          if (tabs[i].getAttribute('data-tab') === saved) { initial = i; break; }
        }
      }
    } catch (e) { /* ignore */ }
  }
  select(initial < 0 ? 0 : initial, { updateUrl: false, instant: true });

  window.addEventListener('hashchange', function () {
    var idx = fromHash();
    if (idx >= 0 && idx !== current) select(idx, { updateUrl: false });
  });

  /* ── "jump to the items" button in the hero ─────────────── */
  Array.prototype.forEach.call(document.querySelectorAll('[data-jump]'), function (btn) {
    btn.addEventListener('click', function (e) {
      e.preventDefault();
      var body = document.querySelector('.mp-body');
      if (!body) return;
      var y = body.getBoundingClientRect().top + window.pageYOffset - 78;
      window.scrollTo({ top: y, behavior: 'smooth' });
      var p = panels[current];
      if (p) p.focus({ preventScroll: true });
    });
  });

  /* ── nav links that point at a category (menu.html#food) ── */
  window.addEventListener('load', function () {
    var idx = fromHash();
    if (idx >= 0 && idx !== current) select(idx, { updateUrl: false });
  });
})();
