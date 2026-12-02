/* TEATRO — owner dashboard (local-only, no backend)
   Everything is measured and stored in this browser: no data leaves the device. */
(function () {
  'use strict';

  var KEY = 'teatro.owner.v1';
  var DAY = 86400000;

  /* ── storage helpers ────────────────────────────────────── */
  function read() {
    try {
      var raw = localStorage.getItem(KEY);
      var d = raw ? JSON.parse(raw) : null;
      if (!d || typeof d !== 'object') throw new Error('bad');
      d.reservations = d.reservations || [];
      d.settings = d.settings || {};
      return d;
    } catch (e) {
      return { reservations: [], settings: {}, created: Date.now() };
    }
  }
  function write(d) {
    try { localStorage.setItem(KEY, JSON.stringify(d)); } catch (e) { /* private mode */ }
  }
  var db = read();
  if (!db.created) { db.created = Date.now(); write(db); }

  /* ── today's clock / open-closed ────────────────────────── */
  function openState() {
    var h = new Date().getHours();
    var open = h >= 9 || h < 2;               /* 9 AM → 2 AM */
    return { open: open, label: open ? 'مفتوح الآن' : 'مقفول الآن', css: open ? 'is-open' : 'is-closed' };
  }

  /* ── number formatting (Arabic-Indic digits for ar) ─────── */
  var isAr = (document.documentElement.lang || 'ar').indexOf('ar') === 0;
  function num(n) {
    var s = String(n);
    return isAr ? s.replace(/\d/g, function (d) { return '٠١٢٣٤٥٦٧٨٩'[d]; }) : s;
  }
  function money(n) {
    n = Number(n) || 0;
    var s = n.toLocaleString('en-US');
    return (isAr ? num(s) : s) + ' ج.م';
  }

  /* ── date helpers ───────────────────────────────────────── */
  function iso(d) {
    return new Date(d.getTime() - d.getTimezoneOffset() * 60000).toISOString().slice(0, 10);
  }
  var today = new Date();
  var todayIso = iso(today);
  var weekAgo = iso(new Date(today.getTime() - 6 * DAY));

  /* ── KPI render ─────────────────────────────────────────── */
  var st = openState();
  var stateEl = document.getElementById('dashState');
  if (stateEl) { stateEl.textContent = st.label; stateEl.className = 'dash-state ' + st.css; }

  function count(list, test) { return list.filter(test).length; }

  var res = db.reservations;
  var todayList = res.filter(function (r) { return r.date === todayIso; });
  var weekList = res.filter(function (r) { return r.date >= weekAgo; });
  var guestsToday = todayList.reduce(function (a, r) { return a + (Number(r.guests) || 0); }, 0);
  var guestsWeek = weekList.reduce(function (a, r) { return a + (Number(r.guests) || 0); }, 0);
  var covers = guestsWeek;

  var set = function (id, val) { var el = document.getElementById(id); if (el) el.textContent = val; };
  set('kToday', num(todayList.length));
  set('kGuests', num(guestsToday));
  set('kWeek', num(weekList.length));
  set('kCovers', num(covers));

  /* funnel: opens → bookings started → bookings sent */
  var views = (function () {
    var v = 0;
    try { v = Number(sessionStorage.getItem('teatro.views') || 0); } catch (e) { v = 0; }
    return v;
  })();
  var sent = res.length;
  set('fViews', num(Math.max(views, 1)));
  set('fStart', num(sent + 0));
  set('fDone', num(sent));
  var pct = function (a, b) { return b > 0 ? Math.round((a / b) * 100) : 0; };
  set('fRate', num(pct(sent, Math.max(views, 1))) + '%');

  /* simple 7-day sparkline from real reservations */
  var bars = document.getElementById('spark');
  if (bars) {
    var days = [];
    for (var i = 6; i >= 0; i--) {
      var d = iso(new Date(today.getTime() - i * DAY));
      days.push({ d: d, n: res.filter(function (r) { return r.date === d; }).length });
    }
    var max = Math.max.apply(null, days.map(function (x) { return x.n; }).concat([1]));
    bars.innerHTML = days.map(function (x) {
      var h = Math.max(4, Math.round((x.n / max) * 100));
      return '<span class="spark__b" style="height:' + h + '%" title="' + (isAr ? num(x.n) : x.n) + '"></span>';
    }).join('');
  }

  /* ── table render ───────────────────────────────────────── */
  var tbody = document.getElementById('resRows');
  var emptyRow = document.getElementById('resEmpty');
  function render() {
    if (!tbody) return;
    var rows = db.reservations.slice().sort(function (a, b) {
      return (b.date + b.time).localeCompare(a.date + a.time);
    });
    tbody.innerHTML = rows.map(function (r, i) {
      return '<tr>' +
        '<td><b>' + esc(r.name || '—') + '</b></td>' +
        '<td><a href="tel:' + esc(r.phone || '') + '" dir="ltr">' + esc(r.phone || '—') + '</a></td>' +
        '<td dir="ltr">' + esc(r.date || '') + '</td>' +
        '<td dir="ltr">' + esc(r.time || '') + '</td>' +
        '<td>' + esc(r.guests || '—') + '</td>' +
        '<td>' + esc(r.area || '—') + '</td>' +
        '<td><span class="pill-mini">' + esc(r.status || 'جديد') + '</span></td>' +
        '<td><button type="button" class="row-x" data-i="' + i + '" aria-label="حذف">✕</button></td>' +
      '</tr>';
    }).join('');
    if (emptyRow) emptyRow.hidden = rows.length > 0;
  }

  function esc(s) {
    return String(s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }

  /* delete a reservation */
  if (tbody) {
    tbody.addEventListener('click', function (e) {
      var btn = e.target.closest('.row-x');
      if (!btn) return;
      var rows = db.reservations.slice().sort(function (a, b) {
        return (b.date + b.time).localeCompare(a.date + a.time);
      });
      var victim = rows[Number(btn.getAttribute('data-i'))];
      db.reservations = db.reservations.filter(function (r) { return r !== victim; });
      write(db);
      render();
    });
  }

  render();

  /* ── add reservation manually ───────────────────────────── */
  var addForm = document.getElementById('dashForm');
  if (addForm) {
    addForm.addEventListener('submit', function (e) {
      e.preventDefault();
      var f = new FormData(addForm);
      var name = String(f.get('name') || '').trim();
      if (name.length < 2) { addForm.querySelector('#dName').focus(); return; }
      db.reservations.push({
        name: name,
        phone: String(f.get('phone') || '').trim(),
        date: String(f.get('date') || todayIso),
        time: String(f.get('time') || '20:00'),
        guests: String(f.get('guests') || '2'),
        area: String(f.get('area') || '—'),
        status: 'مؤكد',
        created: Date.now()
      });
      write(db);
      addForm.reset();
      location.reload();
    });
  }

  /* ── CSV export ─────────────────────────────────────────── */
  var exportBtn = document.getElementById('exportCsv');
  if (exportBtn) {
    exportBtn.addEventListener('click', function () {
      var head = ['name', 'phone', 'date', 'time', 'guests', 'area', 'status'];
      var lines = [head.join(',')].concat(db.reservations.map(function (r) {
        return head.map(function (k) {
          return '"' + String(r[k] == null ? '' : r[k]).replace(/"/g, '""') + '"';
        }).join(',');
      }));
      var blob = new Blob(['\ufeff' + lines.join('\n')], { type: 'text/csv;charset=utf-8' });
      var a = document.createElement('a');
      a.href = URL.createObjectURL(blob);
      a.download = 'teatro-reservations-' + todayIso + '.csv';
      a.click();
      URL.revokeObjectURL(a.href);
    });
  }

  /* ── demo data (clearly labelled) ───────────────────────── */
  var demoBtn = document.getElementById('loadDemo');
  if (demoBtn) {
    demoBtn.addEventListener('click', function () {
      var names = ['أحمد', 'منة', 'يوسف', 'سارة', 'خالد', 'نور', 'محمود', 'هبة'];
      var areas = ['جوه الصالة', 'الهوا الطلق', 'منطقة الشيشة', 'مش فارقة'];
      for (var i = 0; i < 9; i++) {
        var d = new Date(today.getTime() - Math.floor(Math.random() * 6) * DAY);
        db.reservations.push({
          name: names[Math.floor(Math.random() * names.length)] + ' (تجريبي)',
          phone: '010' + String(10000000 + Math.floor(Math.random() * 89999999)).slice(0, 8),
          date: iso(d),
          time: (17 + Math.floor(Math.random() * 6)) + ':00',
          guests: String(2 + Math.floor(Math.random() * 6)),
          area: areas[Math.floor(Math.random() * areas.length)],
          status: 'مؤكد',
          demo: true,
          created: Date.now()
        });
      }
      write(db);
      location.reload();
    });
  }

  /* ── danger: wipe ───────────────────────────────────────── */
  var wipe = document.getElementById('wipeAll');
  if (wipe) {
    wipe.addEventListener('click', function () {
      if (!window.confirm(isAr ? 'هتمسح كل الحجوزات المسجلة. متأكد؟' : 'This deletes every stored reservation. Sure?')) return;
      db.reservations = [];
      write(db);
      location.reload();
    });
  }

  /* ── settings (persisted for the owner) ─────────────────── */
  var settingsForm = document.getElementById('settingsForm');
  if (settingsForm) {
    Object.keys(db.settings).forEach(function (k) {
      var el = settingsForm.querySelector('[name="' + k + '"]');
      if (el) el.value = db.settings[k];
    });
    settingsForm.addEventListener('submit', function (e) {
      e.preventDefault();
      var f = new FormData(settingsForm);
      f.forEach(function (v, k) { db.settings[k] = String(v); });
      write(db);
      var note = document.getElementById('savedNote');
      if (note) { note.hidden = false; window.setTimeout(function () { note.hidden = true; }, 2600); }
    });
  }
})();
