'use strict';
// Three-state theme control, following the OCC pattern: the inline head script sets
// the theme before paint; this file wires the group of buttons.
(function () {
  var KEY = 'oln.theme';
  var modes = ['system', 'light', 'dark'];
  var root = document.documentElement;
  var buttons = Array.prototype.slice.call(document.querySelectorAll('.theme-mode-btn'));
  var selector = document.querySelector('#theme-selector');
  var media = window.matchMedia('(prefers-color-scheme: dark)');
  var current = stored();

  function stored() {
    try {
      var value = localStorage.getItem(KEY);
      return modes.indexOf(value) !== -1 ? value : 'system';
    } catch (e) { return 'system'; }
  }
  function resolve(mode) {
    return mode === 'system' ? (media.matches ? 'dark' : 'light') : mode;
  }
  function apply(mode) {
    current = mode;
    var theme = resolve(mode);
    root.setAttribute('data-theme-mode', mode);
    root.setAttribute('data-theme', theme);
    root.style.colorScheme = theme;
    for (var i = 0; i < buttons.length; i++) {
      var pressed = buttons[i].getAttribute('data-theme-value') === mode;
      buttons[i].setAttribute('aria-pressed', pressed ? 'true' : 'false');
    }
  }
  function save(mode) {
    try { localStorage.setItem(KEY, mode); } catch (e) {}
  }
  buttons.forEach(function (button) {
    button.addEventListener('click', function () {
      var mode = button.getAttribute('data-theme-value');
      save(mode);
      apply(mode);
    });
  });
  function systemChanged() {
    if (current === 'system') apply('system');
  }
  if (media.addEventListener) media.addEventListener('change', systemChanged);
  else if (media.addListener) media.addListener(systemChanged);
  window.addEventListener('storage', function (event) {
    if (event.key === KEY) apply(stored());
  });
  if (selector) selector.hidden = false;
  apply(current);
}());
