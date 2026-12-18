/* Vaishno Devi Yatra Blog — dark/light theme toggle.
   The early inline script in <head> sets data-theme before first
   paint (localStorage 'vd-theme', else prefers-color-scheme).
   This file injects the toggle button into header .topin,
   persists the choice, and keeps meta theme-color in sync. */
(function () {
  'use strict';

  var KEY = 'vd-theme';
  var META = { light: '#5e0f0b', dark: '#160a08' };
  var SUN = '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false">' +
    '<circle cx="12" cy="12" r="4.2"/>' +
    '<path d="M12 2.5v2.4M12 19.1v2.4M2.5 12h2.4M19.1 12h2.4' +
    'M5 5l1.7 1.7M17.3 17.3 19 19M19 5l-1.7 1.7M6.7 17.3 5 19"/></svg>';
  var MOON = '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false">' +
    '<path d="M20.5 14.5A8.5 8.5 0 1 1 9.5 3.5a7 7 0 0 0 11 11Z"/></svg>';

  function stored() {
    try {
      var t = window.localStorage.getItem(KEY);
      return (t === 'dark' || t === 'light') ? t : null;
    } catch (e) { return null; }
  }

  function current() {
    return document.documentElement.getAttribute('data-theme') === 'dark'
      ? 'dark' : 'light';
  }

  var btn = null;

  function apply(theme, save) {
    document.documentElement.setAttribute('data-theme', theme);
    var meta = document.querySelector('meta[name="theme-color"]');
    if (!meta) {
      meta = document.createElement('meta');
      meta.setAttribute('name', 'theme-color');
      document.head.appendChild(meta);
    }
    meta.setAttribute('content', META[theme]);
    if (btn) {
      var dark = theme === 'dark';
      btn.innerHTML = dark ? SUN : MOON;
      btn.setAttribute('aria-label',
        dark ? 'Switch to light mode' : 'Switch to dark mode');
      btn.setAttribute('aria-pressed', dark ? 'true' : 'false');
      btn.title = dark ? 'Light mode' : 'Dark mode';
    }
    if (save) {
      try { window.localStorage.setItem(KEY, theme); } catch (e) { /* private mode */ }
    }
  }

  function init() {
    if (document.querySelector('.theme-toggle')) return;
    btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'theme-toggle';
    btn.addEventListener('click', function () {
      apply(current() === 'dark' ? 'light' : 'dark', true);
    });
    var host = document.querySelector('header .topin') ||
               document.querySelector('header') || document.body;
    host.appendChild(btn);
    apply(current(), false);

    /* Follow the OS setting live until the visitor picks a side. */
    if (window.matchMedia) {
      var mq = window.matchMedia('(prefers-color-scheme: dark)');
      var onChange = function (e) {
        if (!stored()) apply(e.matches ? 'dark' : 'light', false);
      };
      if (mq.addEventListener) mq.addEventListener('change', onChange);
      else if (mq.addListener) mq.addListener(onChange);
    }
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();
