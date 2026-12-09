(function () {
  'use strict';

  var lang = document.documentElement.lang;
  var pageByLang = {
    ko: '/epson-waste-ink-pad-reset-without-key/',
    en: '/en-epson-waste-ink-pad-reset-without-key/'
  };
  if (!pageByLang[lang] || window.location.pathname !== pageByLang[lang]) return;

  // Record only an allowlisted section category; no URL or reader-supplied text.
  var routeByFragment = {
    '#l3100l3156에서-리셋하려는-경우': 'model_support_checks',
    '#if-your-printer-is-an-l3100-or-l3156': 'model_support_checks',
    '#epson-l3106-korea-service': 'official_service_guidance',
    '#epson-l3106-historical-work': 'l3106_work_record'
  };
  Array.from(document.querySelectorAll('main nav.epson-reader-routes a[href^="#"]'))
    .forEach(function (link) {
      var routeId = routeByFragment[link.getAttribute('href')];
      if (!routeId) return;
      link.addEventListener('click', function () {
        if (navigator.doNotTrack === '1' || window.doNotTrack === '1' ||
            navigator.msDoNotTrack === '1') return;
        if (typeof window.gtag !== 'function') return;
        window.gtag('event', 'epson_model_route_select', {
          route_id: routeId,
          article_lang: lang
        });
      });
    });
})();
