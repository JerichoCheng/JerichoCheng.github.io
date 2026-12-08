const themeSelect = document.querySelector('#color-theme');
themeSelect.value = document.documentElement.dataset.theme;
themeSelect.hidden = false;
themeSelect.addEventListener('change', () => {
  const theme = themeSelect.value;
  document.documentElement.dataset.theme = theme;
  try {
    localStorage.setItem('pref-theme', theme);
  } catch {
    // Keep the selection for the current page.
  }
});

const menu = document.querySelector('#mobile-navigation');
const summary = menu.querySelector('summary');
summary.setAttribute('aria-expanded', String(menu.open));
menu.addEventListener('toggle', () => summary.setAttribute('aria-expanded', String(menu.open)));
document.addEventListener('keydown', event => {
  if (event.key === 'Escape' && menu.open && summary.getClientRects().length) {
    event.stopImmediatePropagation();
    menu.open = false;
    summary.focus();
  }
}, true);

const articleContents = document.querySelector('.post-single > details.toc');
if (articleContents && window.matchMedia('(min-width: 1024px)').matches) {
  articleContents.open = true;
}
