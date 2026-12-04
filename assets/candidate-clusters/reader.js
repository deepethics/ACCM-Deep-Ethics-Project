(() => {
  const form = document.getElementById('vector-filters');
  const search = document.getElementById('find-vector');
  const filter = document.getElementById('filter-cluster');
  const bridge = document.getElementById('include-bridges');
  const status = document.getElementById('vector-status');
  const vectors = Array.from(document.querySelectorAll('.vector'));
  const normalize = value => value.normalize('NFKC').toLowerCase();
  const text = vectors.map(v => normalize(v.querySelector('h3').textContent + ' ' + v.querySelector('.direction').textContent + ' ' + v.querySelector('.vector-attribute').textContent));
  function update() {
    const terms = normalize(search.value).trim().split(/\s+/).filter(Boolean);
    let shown = 0;
    for (const [i,v] of vectors.entries()) {
      const match = !filter.value || v.dataset.lead === filter.value ||
        (bridge.checked && v.dataset.bridges.split(' ').includes(filter.value));
      v.hidden = !match || !terms.every(term => text[i].includes(term));
      shown += Number(!v.hidden);
    }
    status.textContent = 'Showing ' + shown + ' of ' + vectors.length + ' vectors';
  }
  form.hidden = false;
  status.hidden = false;
  form.addEventListener('submit', event => event.preventDefault());
  search.addEventListener('input', update);
  filter.addEventListener('change', update);
  bridge.addEventListener('change', update);
  document.getElementById('clear-vectors').addEventListener('click', () => {
    form.reset();
    update();
    search.focus();
  });
  document.querySelectorAll('[data-filter]').forEach(link => link.addEventListener('click', () => {
    form.reset();
    filter.value = link.dataset.filter;
    bridge.checked = false;
    update();
  }));
  function revealAnchor() {
    const target = document.getElementById(location.hash.slice(1));
    const vector = target && target.closest('.vector');
    if (vector && vector.hidden) {
      form.reset();
      update();
      target.scrollIntoView();
    }
  }
  window.addEventListener('hashchange', revealAnchor);
  update();
})();
