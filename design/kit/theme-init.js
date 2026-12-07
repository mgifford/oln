/* Inline this small bootstrap in the shared head before stylesheet/paint. */
(function () {
  var mode = 'system';
  try { var value = localStorage.getItem('theme-mode'); if (value === 'light' || value === 'dark') mode = value; } catch (_) {}
  var root = document.documentElement;
  root.dataset.themeMode = mode;
  if (mode !== 'system') root.dataset.theme = mode;
}());
