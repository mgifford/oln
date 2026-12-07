/* Inline this small bootstrap in the shared head before stylesheet/paint. */
(function () {
  var mode = 'system';
  try { var value = localStorage.getItem('oln.theme'); if (value === 'light' || value === 'dark') mode = value; } catch (_) {}
  var media = matchMedia('(prefers-color-scheme: dark)');
  var resolved = mode === 'system' ? (media.matches ? 'dark' : 'light') : mode;
  var root = document.documentElement;
  root.dataset.themeMode = mode;
  root.dataset.theme = resolved;
  root.style.colorScheme = resolved;
}());
