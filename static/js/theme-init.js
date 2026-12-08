try {
  const theme = localStorage.getItem('pref-theme');
  if (theme === 'light' || theme === 'dark') document.documentElement.dataset.theme = theme;
} catch {
  // The system preference still applies when storage is unavailable.
}
