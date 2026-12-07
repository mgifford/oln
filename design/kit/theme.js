(function () {
  'use strict';
  var root = document.documentElement;
  var control = document.querySelector('.theme-control');
  if (!control) return;
  var trigger = control.querySelector('#theme-trigger');
  var label = control.querySelector('#theme-trigger-label');
  var panel = control.querySelector('#theme-panel');
  var radios = Array.from(panel.querySelectorAll('input[name="theme"]'));
  var media = matchMedia('(prefers-color-scheme: dark)');
  var modes = ['system', 'light', 'dark'];
  var mode = 'system';
  try { var stored = localStorage.getItem('oln.theme'); if (modes.includes(stored)) mode = stored; } catch (_) {}
  function apply(next, persist) {
    mode = modes.includes(next) ? next : 'system';
    var resolved = mode === 'system' ? (media.matches ? 'dark' : 'light') : mode;
    root.dataset.themeMode = mode;
    root.dataset.theme = resolved;
    root.dataset.resolvedTheme = resolved;
    root.style.colorScheme = resolved;
    var name = 'Theme: ' + mode[0].toUpperCase() + mode.slice(1);
    label.textContent = name;
    trigger.setAttribute('aria-label', name + '. Choose light or dark mode.');
    radios.forEach(function (radio) { radio.checked = radio.value === mode; });
    if (persist) { try { localStorage.setItem('oln.theme', mode); } catch (_) {} }
    document.dispatchEvent(new CustomEvent('oln-themechange', { detail: { mode: mode, resolved: resolved } }));
  }
  function close(restore) { panel.hidden = true; trigger.setAttribute('aria-expanded', 'false'); if (restore) trigger.focus(); }
  trigger.addEventListener('click', function () { if (!panel.hidden) { close(true); return; } panel.hidden = false; trigger.setAttribute('aria-expanded', 'true'); var selected = radios.find(function (r) { return r.checked; }); if (selected) selected.focus(); });
  radios.forEach(function (r) { r.addEventListener('change', function () { apply(r.value, true); }); });
  control.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !panel.hidden) { e.preventDefault(); close(true); } });
  control.addEventListener('focusout', function (e) { if (!panel.hidden && !control.contains(e.relatedTarget)) close(false); });
  document.addEventListener('click', function (e) { if (!panel.hidden && !control.contains(e.target)) close(false); });
  function systemChanged() { if (mode === 'system') apply(mode, false); }
  if (media.addEventListener) media.addEventListener('change', systemChanged); else if (media.addListener) media.addListener(systemChanged);
  window.addEventListener('storage', function (e) { if (e.key === 'oln.theme') apply(e.newValue, false); });
  apply(mode, false); control.hidden = false;
}());
