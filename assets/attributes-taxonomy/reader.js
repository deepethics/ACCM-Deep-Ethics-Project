(() => {
  const form = document.getElementById('profile-controls');
  const search = document.getElementById('page-search');
  const attr = document.getElementById('attribute-filter');
  const leadOnly = document.getElementById('lead-only');
  const status = document.getElementById('profile-status');
  const items = Array.from(document.querySelectorAll('.profile'));
  const normalize = value => value.normalize('NFKC').toLowerCase();
  const searchText = items.map(item => normalize(
    item.querySelector('h3').textContent + ' ' + item.querySelector('.profile-note').textContent
  ));
  function applyFilters() {
    const terms = normalize(search.value).trim().split(/\s+/).filter(Boolean);
    let shown = 0;
    for (const [index, item] of items.entries()) {
      const match = !attr.value || (leadOnly.checked
        ? item.dataset.lead === attr.value
        : item.dataset.tags.split(' ').includes(attr.value));
      item.hidden = !match || !terms.every(term => searchText[index].includes(term));
      shown += Number(!item.hidden);
    }
    status.textContent = shown === items.length
      ? 'Showing all ' + items.length + ' page profiles'
      : 'Showing ' + shown + ' of ' + items.length + ' page profiles';
  }
  form.hidden = false;
  status.hidden = false;
  form.addEventListener('submit', event => event.preventDefault());
  search.addEventListener('input', applyFilters);
  attr.addEventListener('change', applyFilters);
  leadOnly.addEventListener('change', applyFilters);
  document.getElementById('clear-filters').addEventListener('click', () => {
    form.reset();
    applyFilters();
    search.focus();
  });
  document.querySelectorAll('[data-filter]').forEach(link => {
    link.addEventListener('click', () => {
      form.reset();
      attr.value = link.dataset.filter;
      applyFilters();
    });
  });
  window.addEventListener('hashchange', () => {
    const target = document.getElementById(location.hash.slice(1));
    if (target && target.classList.contains('profile') && target.hidden) {
      form.reset();
      applyFilters();
      target.scrollIntoView();
    }
  });
  applyFilters();
})();
