/* TEATRO — progressive interactions, no dependencies */
(function () {
  'use strict';

  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var lang = document.documentElement.lang || 'ar';
  var isAr = lang.indexOf('ar') === 0;

  /* year */
  document.querySelectorAll('[data-year]').forEach(function (el) {
    el.textContent = new Date().getFullYear();
  });

  /* sticky header */
  var hdr = document.querySelector('.hdr');
  if (hdr) {
    var onScroll = function () { hdr.classList.toggle('is-stuck', window.scrollY > 12); };
    window.addEventListener('scroll', onScroll, { passive: true });
    onScroll();
  }

  /* mobile nav */
  var burger = document.querySelector('.burger');
  var nav = document.getElementById('nav');
  if (burger && nav) {
    var setNav = function (open) {
      burger.setAttribute('aria-expanded', String(open));
      nav.classList.toggle('open', open);
      document.body.style.overflow = open ? 'hidden' : '';
    };
    burger.addEventListener('click', function () {
      setNav(burger.getAttribute('aria-expanded') !== 'true');
    });
    nav.addEventListener('click', function (e) { if (e.target.closest('a')) setNav(false); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') setNav(false); });
  }

  /* reveal */
  var items = document.querySelectorAll('[data-reveal]');
  if ('IntersectionObserver' in window && !reduce) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); }
      });
    }, { rootMargin: '0px 0px -6% 0px', threshold: 0.08 });
    items.forEach(function (el) { io.observe(el); });
  } else {
    items.forEach(function (el) { el.classList.add('in'); });
  }

  /* active category in the menu page nav */
  var catLinks = document.querySelectorAll('.catnav a[href^="#"]');
  if (catLinks.length && 'IntersectionObserver' in window) {
    var targets = [];
    catLinks.forEach(function (a) {
      var t = document.querySelector(a.getAttribute('href'));
      if (t) targets.push({ link: a, el: t });
    });
    var spy = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) return;
        targets.forEach(function (t) {
          t.link.setAttribute('aria-current', String(t.el === en.target));
        });
      });
    }, { rootMargin: '-42% 0px -52% 0px' });
    targets.forEach(function (t) { spy.observe(t.el); });
  }

  /* lightbox (menu covers, full size) */
  var box = document.getElementById('lightbox');
  if (box) {
    var lbImg = box.querySelector('img');
    var lbCap = box.querySelector('figcaption');
    var lbX = box.querySelector('.lightbox__x');
    var lastFocus = null;

    var openBox = function (src, cap, alt) {
      lastFocus = document.activeElement;
      lbImg.src = src;
      lbImg.alt = alt || cap || '';
      lbCap.textContent = cap || '';
      box.hidden = false;
      requestAnimationFrame(function () { box.classList.add('open'); });
      document.body.style.overflow = 'hidden';
      if (lbX) lbX.focus();
    };
    var shutBox = function () {
      box.classList.remove('open');
      document.body.style.overflow = '';
      window.setTimeout(function () { box.hidden = true; lbImg.removeAttribute('src'); }, 300);
      if (lastFocus && lastFocus.focus) lastFocus.focus();
    };

    document.querySelectorAll('[data-lightbox]').forEach(function (el) {
      el.addEventListener('click', function () {
        openBox(el.getAttribute('data-lightbox'),
                el.getAttribute('data-caption'),
                el.getAttribute('data-alt'));
      });
    });
    if (lbX) lbX.addEventListener('click', shutBox);
    box.addEventListener('click', function (e) { if (e.target === box) shutBox(); });

    /* keep keyboard focus inside the dialog while it is open */
    var focusables = function () {
      return Array.prototype.filter.call(
        box.querySelectorAll('a[href], button:not([disabled]), [tabindex]:not([tabindex="-1"])'),
        function (el) { return el.offsetParent !== null; });
    };
    box.addEventListener('keydown', function (e) {
      if (e.key !== 'Tab') return;
      var f = focusables();
      if (!f.length) return;
      var first = f[0], last = f[f.length - 1];
      if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && !box.hidden) shutBox();
    });
    /* clicking a menu cover should also be keyboard-operable */
    document.querySelectorAll('[data-lightbox]').forEach(function (el) {
      if (el.tagName === 'BUTTON') return;
      el.setAttribute('tabindex', '0');
      el.setAttribute('role', 'button');
      el.addEventListener('keydown', function (e) {
        if (e.key === 'Enter' || e.key === ' ') {
          e.preventDefault();
          openBox(el.getAttribute('data-lightbox'), el.getAttribute('data-caption'), el.getAttribute('data-alt'));
        }
      });
    });
  }

  /* booking → WhatsApp */
  var form = document.getElementById('bookForm');
  if (form) {
    var hint = document.getElementById('formHint');
    var WA = form.getAttribute('data-wa') || '201070555706';
    var hintDefault = hint ? hint.textContent : '';
    var dateEl = form.querySelector('#fDate');
    if (dateEl) {
      var t = new Date();
      var iso = new Date(t.getTime() - t.getTimezoneOffset() * 60000).toISOString().slice(0, 10);
      dateEl.min = iso;
      dateEl.value = iso;
    }
    /* the kitchen closes at 2 AM, so the time picker starts at 09:00 */
    var timeEl = form.querySelector('#fTime');
    if (timeEl) timeEl.min = '09:00';
    var say = function (msg, kind) {
      if (!hint) return;
      hint.textContent = msg;
      hint.className = 'hint' + (kind ? ' ' + kind : '');
    };
    form.addEventListener('input', function () {
      if (hint && !/\bhint\b\s*$/.test(hint.className)) say(hintDefault, '');
    });
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var d = new FormData(form);
      var name = String(d.get('name') || '').trim();
      var phone = String(d.get('phone') || '').replace(/[^\d+]/g, '');
      var date = String(d.get('date') || '');
      var time = String(d.get('time') || '');
      var guests = String(d.get('guests') || '');
      var areaSel = form.querySelector('#fArea');
      var areaText = areaSel ? areaSel.options[areaSel.selectedIndex].textContent.trim() : '';
      var note = String(d.get('note') || '').trim();

      if (name.length < 2) { say(isAr ? 'اكتب اسمك الأول على الأقل 🙏' : 'Please enter your name.', 'bad'); form.querySelector('#fName').focus(); return; }
      if (phone.replace(/\D/g, '').length < 10) { say(isAr ? 'رقم الموبايل مش مظبوط.' : 'Please check the phone number.', 'bad'); form.querySelector('#fPhone').focus(); return; }
      if (!date || !time) { say(isAr ? 'اختار التاريخ والوقت.' : 'Pick a date and time.', 'bad'); return; }

      /* the venue is open 9:00 → 02:00, so validate against real opening hours */
      var when = new Date(date + 'T' + time);
      if (isNaN(when.getTime())) { say(isAr ? 'التاريخ أو الوقت مش مظبوط.' : 'Please check the date and time.', 'bad'); return; }
      if (when.getTime() < Date.now() - 60000) {
        say(isAr ? 'الوقت ده فات — اختار وقت جاي.' : 'That time has passed — pick an upcoming slot.', 'bad'); return;
      }
      var hh = when.getHours(), mm = when.getMinutes();
      var openNow = (hh > 9 || (hh === 9 && mm >= 0)) || hh < 2 || (hh === 2 && mm === 0);
      if (!openNow) {
        say(isAr ? 'إحنا بنفتح من ٩ ص لحد ٢ ص — اختار وقت في المواعيد دي.' : 'We are open 9 AM – 2 AM — please pick a time within opening hours.', 'bad'); return;
      }
      var phoneDigits = phone.replace(/\D/g, '');
      if (!/^(01[0125]\d{8}|2010[125]\d{8})$/.test(phoneDigits)) {
        say(isAr ? 'اكتب رقم موبايل مصري صحيح (01xxxxxxxxx).' : 'Enter a valid Egyptian mobile number (01xxxxxxxxx).', 'bad');
        form.querySelector('#fPhone').focus(); return;
      }

      var lines = isAr
        ? ['مرحبًا TEATRO 👋', 'عايز أحجز طاولة:', '• الاسم: ' + name, '• الموبايل: ' + phone,
           '• التاريخ: ' + date, '• الوقت: ' + time, '• العدد: ' + guests, '• المكان: ' + areaText]
        : ['Hello TEATRO 👋', "I'd like a table:", '• Name: ' + name, '• Phone: ' + phone,
           '• Date: ' + date, '• Time: ' + time, '• Guests: ' + guests, '• Area: ' + areaText];
      if (note) lines.push((isAr ? '• ملاحظات: ' : '• Notes: ') + note);

      say(isAr ? 'تمام! بنفتح واتساب عشان تبعت رسالة الحجز ✦' : 'Opening WhatsApp with your request ✦', 'ok');
      window.open('https://wa.me/' + WA + '?text=' + encodeURIComponent(lines.join('\n')), '_blank', 'noopener');
    });
  }

  /* ── rate-your-visit: send happy guests to Google, others to WhatsApp ── */
  var rate = document.querySelector('.rate');
  if (rate) {
    var stars = Array.prototype.slice.call(rate.querySelectorAll('.rate__s'));
    var hint = document.getElementById('rateHint');
    var out = document.getElementById('rateOut');
    var gBtn = document.getElementById('rateGoogle');
    var waBtn = document.getElementById('rateWa');

    var paint = function (n) {
      stars.forEach(function (s, i) { s.classList.toggle('is-on', i < n); });
    };

    stars.forEach(function (star, i) {
      var n = i + 1;
      star.addEventListener('mouseenter', function () { paint(n); });
      star.addEventListener('focus', function () { paint(n); });
      star.addEventListener('click', function () {
        paint(n);
        if (!hint || !out) return;
        if (n >= 4) {
          hint.textContent = isAr ? 'شكرًا! تقييمك على جوجل بيساعد ناس تانية تلاقينا ✦' : 'Thank you! A Google review helps others find us ✦';
          if (gBtn) gBtn.hidden = false;
          if (waBtn) waBtn.hidden = true;
        } else {
          hint.textContent = isAr ? 'آسفين إن التجربة مكانتش أحسن — قولنا إيه اللي حصل ونصلحه.' : "Sorry the visit fell short — tell us what happened and we'll fix it.";
          if (gBtn) gBtn.hidden = true;
          if (waBtn) waBtn.hidden = false;
        }
        out.hidden = false;
      });
    });

    rate.addEventListener('mouseleave', function () {
      var on = stars.filter(function (s) { return s.classList.contains('is-on'); }).length;
      if (!on) paint(0);
    });
  }

  /* print button (QR kit) */
  var printBtn = document.getElementById('printBtn');
  if (printBtn) printBtn.addEventListener('click', function () { window.print(); });

  /* smooth anchors with header offset */
  document.addEventListener('click', function (e) {
    var a = e.target.closest('a[href^="#"]');
    if (!a) return;
    var id = a.getAttribute('href');
    if (!id || id.length < 2) return;
    var target = document.querySelector(id);
    if (!target) return;
    e.preventDefault();
    var top = target.getBoundingClientRect().top + window.scrollY - 72;
    window.scrollTo({ top: top, behavior: reduce ? 'auto' : 'smooth' });
    history.replaceState(null, '', id);
  });
})();
