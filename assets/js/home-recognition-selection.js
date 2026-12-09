(function(){
  'use strict';
  // Measure an original-homepage archive link selection. Never block navigation.
  // Both destinations are part of the same first-party blog.
  var routes={
    en:'/portfolio/recognition/',
    ko:'/portfolio/recognition/ko/'
  };
  Array.from(document.querySelectorAll('.project-showcase-proof-link[data-recognition-locale]')).forEach(function(link){
    var locale=link.getAttribute('data-recognition-locale');
    if(!Object.prototype.hasOwnProperty.call(routes,locale))return;
    if(link.getAttribute('href')!==routes[locale])return;
    link.addEventListener('click',function(){
      if(navigator.doNotTrack==='1'||window.doNotTrack==='1'||navigator.msDoNotTrack==='1')return;
      if(typeof window.gtag!=='function')return;
      window.gtag('event','select_content',{
        content_type:'homepage_recognition_archive',
        item_id:locale
      });
    });
  });
  // A first-party route choice, not an inferred conversion from page views.
  // Keep the original anchor navigation: events are optional and click-only.
  var localeRoutes = {
    '/': {href:'/ko/', hreflang:'ko', direction:'en_to_ko'},
    '/ko/': {href:'/', hreflang:'en-US', direction:'ko_to_en'}
  };
  var currentPath = window.location && window.location.pathname;
  var localeRoute = Object.prototype.hasOwnProperty.call(localeRoutes,currentPath)
    ? localeRoutes[currentPath] : null;
  var languageSwitch = document.querySelector('.home-language-switch a');
  if(localeRoute && languageSwitch &&
      languageSwitch.getAttribute('href')===localeRoute.href &&
      languageSwitch.getAttribute('hreflang')===localeRoute.hreflang){
    languageSwitch.addEventListener('click',function(){
      if(navigator.doNotTrack==='1'||window.doNotTrack==='1'||navigator.msDoNotTrack==='1')return;
      if(typeof window.gtag!=='function')return;
      window.gtag('event','select_content',{
        content_type:'homepage_language_switch_'+localeRoute.direction,
        item_id:localeRoute.direction
      });
    });
  }
  // Count only a reader selecting the contextual archive link beside recent
  // posts. Reuse the existing first-party GA4 and DNT rules, with no query,
  // destination, locale, identity or other visitor data in the event.
  var archiveSearchLink=document.querySelector('.home-archive-search a');
  var archiveExpectedHref=currentPath==='/ko/'?'/ko/archive/':'/archive/';
  if(localeRoute&&archiveSearchLink&&
      archiveSearchLink.getAttribute('href')===archiveExpectedHref){
    archiveSearchLink.addEventListener('click',function(){
      if(navigator.doNotTrack==='1'||window.doNotTrack==='1'||navigator.msDoNotTrack==='1')return;
      if(typeof window.gtag!=='function')return;
      window.gtag('event','home_archive_search_select');
    });
  }
})();
