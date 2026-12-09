/* Inline this small bootstrap in the shared head before stylesheet/paint. */
(function () {
  var mode = 'system';
  try {
    var value = localStorage.getItem('oln.theme');
    if (value === 'light' || value === 'dark') mode = value;
  } catch (_) {}
  var root = document.documentElement;
  root.dataset.themeMode = mode;
  // System is the absence of data-theme: the CSS media query follows the device.
  if (mode === 'light' || mode === 'dark') root.dataset.theme = mode;
}());
