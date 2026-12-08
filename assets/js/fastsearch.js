/* Uses PaperMod's bundled Fuse.js. Result rendering uses text nodes. */
import * as params from '@params';

const searchBox = document.querySelector('#searchbox');
const input = searchBox.querySelector('#searchInput');
const results = searchBox.querySelector('#searchResults');
const status = searchBox.querySelector('#searchStatus');
let timer;

function render(fuse) {
  const query = input.value.trim();
  const matches = query ? fuse.search(query, { limit: 20 }) : [];
  const items = matches.map(({ item }) => {
    const li = document.createElement('li');
    const link = document.createElement('a');
    link.textContent = item.title;
    link.href = item.permalink;
    li.append(link);
    return li;
  });

  results.replaceChildren(...items);
  status.textContent = query && !matches.length ? searchBox.dataset.noResults : '';
}

async function setup() {
  try {
    const response = await fetch('../index.json');
    if (!response.ok) throw new Error('Search index unavailable');
    const entries = await response.json();
    const fuse = new Fuse(entries, {
      ignoreLocation: params.fuseOpts.ignorelocation,
      threshold: params.fuseOpts.threshold,
      minMatchCharLength: params.fuseOpts.minmatchcharlength,
      keys: params.fuseOpts.keys
    });

    input.disabled = false;
    input.addEventListener('input', () => {
      clearTimeout(timer);
      timer = setTimeout(() => render(fuse), 120);
    });

    searchBox.addEventListener('keydown', event => {
      const links = [...results.querySelectorAll('a')];
      const focused = links.indexOf(document.activeElement);
      if (event.key === 'Escape') {
        input.value = '';
        render(fuse);
        input.focus();
      } else if (event.key === 'ArrowDown' && links[focused + 1]) {
        event.preventDefault();
        links[focused + 1].focus();
      } else if (event.key === 'ArrowUp' && focused >= 0) {
        event.preventDefault();
        (links[focused - 1] || input).focus();
      }
    });
    render(fuse);
  } catch {
    status.textContent = searchBox.dataset.error;
  }
}

setup();
