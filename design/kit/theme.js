'use strict';
// Three-state theme control, following the OCC pattern: the inline head script sets
// the theme before paint; this file wires the group of buttons.
(function () {
  var KEY = 'oln.theme';
  var modes = ['system', 'light', 'dark'];
  var root = document.documentElement;
  var buttons = Array.prototype.slice.call(document.querySelectorAll('.theme-mode-btn'));
  var selector = document.querySelector('#theme-selector');
  var status = document.querySelector('#theme-status');
  var warning = document.querySelector('#theme-warning');

  function stored() {
    try {
      var value = localStorage.getItem(KEY);
      return modes.indexOf(value) !== -1 ? value : 'system';
    } catch (e) { return 'system'; }
  }

  function message(text, isWarning) {
    if (status) status.textContent = text;
    if (warning) {
      warning.textContent = isWarning ? text : '';
      warning.hidden = !isWarning;
    }
  }

  function apply(mode) {
    root.setAttribute('data-theme-mode', mode);
    // System is the absence of data-theme, so the CSS media query keeps following
    // the device even if this script fails after the first paint.
    if (mode === 'system') {
      root.removeAttribute('data-theme');
    } else {
      root.setAttribute('data-theme', mode);
    }
    for (var i = 0; i < buttons.length; i++) {
      var pressed = buttons[i].getAttribute('data-theme-value') === mode;
      buttons[i].setAttribute('aria-pressed', pressed ? 'true' : 'false');
    }
  }

  function save(mode) {
    try {
      if (mode === 'system') {
        localStorage.removeItem(KEY);
        message('Theme reset to follow your device setting.', false);
      } else {
        localStorage.setItem(KEY, mode);
        message('Theme saved on this device.', false);
      }
    } catch (e) {
      if (mode === 'system') {
        message('Theme reset for this page, but the saved preference could not be cleared.', true);
      } else {
        message('Theme applied for this page but could not be saved.', true);
      }
    }
  }

  buttons.forEach(function (button) {
    button.addEventListener('click', function () {
      var mode = button.getAttribute('data-theme-value');
      save(mode);
      apply(mode);
    });
  });

  window.addEventListener('storage', function (event) {
    if (event.key === KEY || event.key === null) apply(stored());
  });

  if (selector) selector.hidden = false;
  apply(stored());
}());
