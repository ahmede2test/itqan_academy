/* TEATRO — shared chrome (header, footer, floating, lightbox) injected per page
   so every page stays in perfect sync. Content itself lives in the HTML. */
(function () {
  'use strict';
  var lang = (document.documentElement.lang || 'ar').slice(0, 2) === 'en' ? 'en' : 'ar';
  var root = document.documentElement.getAttribute('data-root') || '';

  var LOGO = '<a class="logo" href="' + root + (lang === 'ar' ? 'index.html' : 'en/index.html') + '" aria-label="TEATRO">' +
    '<img src="' + root + 'assets/img/brand/monogram.png" alt="" width="60" height="80">' +
    '<span class="logo-txt"><b>TEATRO</b><span>Enjoy the golden vibes</span></span></a>';

  var AR = {
    nav: [['index.html', 'الرئيسية'], ['menu.html', 'المنيو'], ['about.html', 'الحكاية'], ['visit.html', 'زيارتنا'], ['reserve.html', 'الحجز']],
    langLabel: 'English', langHref: 'en/index.html',
    open: 'مفتوح يوميًا حتى ٢:٠٠ ص',
    call: 'اتصل',
    book: 'احجز طاولة',
    footTag: 'Enjoy the golden vibes ✦',
    rights: 'جميع الحقوق محفوظة'
  };
  var EN = {
    nav: [['index.html', 'Home'], ['menu.html', 'Menu'], ['about.html', 'Our story'], ['visit.html', 'Visit'], ['reserve.html', 'Reserve']],
    langLabel: 'العربية', langHref: '../index.html',
    open: 'Open daily until 2:00 AM',
    call: 'Call',
    book: 'Book a table',
    footTag: 'Enjoy the golden vibes ✦',
    rights: 'All rights reserved'
  };
  var T = lang === 'ar' ? AR : EN;

  function isCurrent(href) {
    var page = location.pathname.split('/').pop() || 'index.html';
    return href === page || (page === '' && href === 'index.html');
  }

  var navHtml = T.nav.map(function (n) {
    var cur = isCurrent(n[0]) ? ' aria-current="page"' : '';
    return '<a href="' + n[0] + '"' + cur + '>' + n[1] + '</a>';
  }).join('');

  var flag = lang === 'ar'
    ? '<svg viewBox="0 0 16 12" aria-hidden="true"><rect width="16" height="12" fill="#012169"/><path d="M0 0l16 12M16 0L0 12" stroke="#fff" stroke-width="2.4"/><path d="M0 0l16 12M16 0L0 12" stroke="#C8102E" stroke-width="1.2"/><path d="M8 0v12M0 6h16" stroke="#fff" stroke-width="4"/><path d="M8 0v12M0 6h16" stroke="#C8102E" stroke-width="2.2"/></svg>'
    : '';

  var header = '<div class="topline"><div class="shell">' +
    '<p class="topline__note"><span class="dot"></span>' + T.open + '</p>' +
    '<div class="topline__right"><a class="topline__tel" href="tel:+201070555706" dir="ltr">010 7055 5706</a>' +
    '<a href="https://wa.me/201070555706" target="_blank" rel="noopener">WhatsApp</a></div></div></div>' +
    '<header class="hdr"><div class="shell">' + LOGO +
    '<nav class="nav" id="nav" aria-label="' + (lang === 'ar' ? 'التنقل' : 'Main') + '">' + navHtml + '</nav>' +
    '<div class="hdr__end"><a class="lang" href="' + T.langHref + '" hreflang="' + (lang === 'ar' ? 'en' : 'ar') + '">' +
    flag + T.langLabel + '</a>' +
    '<a class="btn btn--light btn--sm" href="reserve.html">' + T.book + '</a>' +
    '<button class="burger" aria-expanded="false" aria-controls="nav" aria-label="' + (lang === 'ar' ? 'القائمة' : 'Menu') + '"><i></i><i></i></button>' +
    '</div></div></header>';

  var cols = lang === 'ar'
    ? [['الموقع', [['menu.html', 'المنيو'], ['about.html', 'الحكاية'], ['visit.html', 'زيارتنا'], ['reserve.html', 'الحجز']]],
       ['تواصل', [['tel:+201070555706', '010 7055 5706'], ['tel:+201070555708', '010 7055 5708'], ['mailto:info@teatroegy.com', 'info@teatroegy.com']]],
       ['السوشيال', [['https://www.facebook.com/TeatroEgyCom/', 'Facebook'], ['https://www.instagram.com/teatroegy/', 'Instagram'], ['https://m.me/108740528481074', 'Messenger']]]]
    : [['Explore', [['menu.html', 'Menu'], ['about.html', 'Our story'], ['visit.html', 'Visit'], ['reserve.html', 'Reserve']]],
       ['Contact', [['tel:+201070555706', '010 7055 5706'], ['tel:+201070555708', '010 7055 5708'], ['mailto:info@teatroegy.com', 'info@teatroegy.com']]],
       ['Social', [['https://www.facebook.com/TeatroEgyCom/', 'Facebook'], ['https://www.instagram.com/teatroegy/', 'Instagram'], ['https://m.me/108740528481074', 'Messenger']]]];

  var footHtml = '<footer class="foot"><div class="shell"><div class="foot__grid">' +
    '<div class="foot__brand"><img src="' + root + 'assets/img/brand/logo-full.png" alt="TEATRO" width="120" height="156">' +
    '<p>' + (lang === 'ar'
      ? 'تياترو — شارع جمال عبد الناصر، أمام مبنى إدارة الجامعة، شبين الكوم، المنوفية.'
      : 'TEATRO — Gamal Abd El Nasser St., in front of the University administration building, Shibin El Kom.') + '</p></div>' +
    cols.map(function (c) {
      return '<div class="foot__col"><h4>' + c[0] + '</h4>' +
        c[1].map(function (l) { return '<a href="' + l[0] + '"' + (l[0].indexOf('http') === 0 ? ' target="_blank" rel="noopener"' : '') + '>' + l[1] + '</a>'; }).join('') +
        '</div>';
    }).join('') +
    '</div><div class="foot__end"><p>© <span data-year>2026</span> TEATRO — ' + T.rights + '.</p>' +
    '<p class="tag">' + T.footTag + '</p></div></div></footer>';

  var floatHtml = '<div class="float">' +
    '<a class="wa" href="https://wa.me/201070555706?text=' + encodeURIComponent(lang === 'ar' ? 'عايز أحجز طاولة في TEATRO' : "I'd like a table at TEATRO") + '" target="_blank" rel="noopener" aria-label="WhatsApp">' +
    '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12.04 2a10 10 0 0 0-8.6 15.1L2 22l5.05-1.32A10 10 0 1 0 12.04 2zm5.7 14.1c-.24.68-1.4 1.3-1.93 1.35-.5.05-1.1.1-1.78-.11a13 13 0 0 1-1.62-.6c-2.85-1.23-4.7-4.1-4.85-4.3-.14-.2-1.15-1.53-1.15-2.92 0-1.4.73-2.08 1-2.37.26-.3.57-.37.76-.37h.55c.18 0 .42-.06.65.5.24.58.8 2 .87 2.14.07.15.12.32.02.51-.1.2-.35.5-.53.7-.18.2-.3.3-.15.55.15.24.66 1.1 1.42 1.78.97.87 1.8 1.14 2.05 1.27.24.12.39.1.53-.06.15-.16.62-.72.78-.97.16-.24.32-.2.54-.12.22.08 1.4.66 1.64.78.24.12.4.18.46.28.05.1.05.6-.19 1.28z"/></svg></a>' +
    '<a class="book" href="reserve.html">' + (lang === 'ar' ? 'احجز' : 'Book') + '</a></div>';

  var lightboxHtml = '<div class="lightbox" id="lightbox" role="dialog" aria-modal="true" hidden>' +
    '<button class="lightbox__x" aria-label="' + (lang === 'ar' ? 'إغلاق' : 'Close') + '">✕</button>' +
    '<figure><img src="" alt=""><figcaption></figcaption></figure></div>';

  var h = document.getElementById('site-header');
  var f = document.getElementById('site-footer');
  if (h) h.innerHTML = header;
  if (f) f.innerHTML = footHtml + floatHtml + lightboxHtml;
})();
