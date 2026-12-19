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

// Carry reading context only between a paired page selected by the reader.
const languageLink = document.querySelector('.language-link');
languageLink?.addEventListener('click', () => {
  const target = new URL(languageLink.href);
  if (target.pathname.endsWith('/posts/') && location.pathname.includes('/posts/')) return;
  if (location.hash) target.hash = location.hash;
  languageLink.href = target.href;
  try {
    const travel = document.documentElement.scrollHeight - innerHeight;
    sessionStorage.setItem('language-reading-position', JSON.stringify({
      path: target.pathname,
      fraction: travel > 0 ? scrollY / travel : 0
    }));
  } catch {
    // Paired page links still work with storage disabled.
  }
});
window.addEventListener('load', () => {
  try {
    const saved = sessionStorage.getItem('language-reading-position');
    if (!saved) return;
    sessionStorage.removeItem('language-reading-position');
    const position = JSON.parse(saved);
    if (position.path !== location.pathname) return;
    if (location.hash) {
      const section = document.getElementById(decodeURIComponent(location.hash.slice(1)));
      if (section) { section.scrollIntoView(); return; }
    }
    scrollTo(0, position.fraction * (document.documentElement.scrollHeight - innerHeight));
  } catch {
    // Reading starts at the ordinary page destination.
  }
}, { once: true });

// Keep native captions clear of tray corners and contact markers near the floor.
for (const track of document.querySelectorAll('figure[data-media-id^="tray-"] video track')) {
  const line = track.closest('figure').dataset.mediaId === 'tray-touch' ? 18 : 5;
  const positionCaptions = () => {
    for (const cue of Array.from(track.track.cues || [])) {
      cue.snapToLines = false;
      cue.line = line;
    }
  };
  if (track.readyState === HTMLTrackElement.LOADED) positionCaptions();
  else track.addEventListener('load', positionCaptions, { once: true });
}
