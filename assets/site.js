(() => {
  const root = document.documentElement;
  const toggle = document.querySelector('.theme-toggle');
  if (toggle) toggle.addEventListener('click', () => {
    const next = root.dataset.theme === 'dark' ? 'light' : 'dark';
    root.dataset.theme = next;
    try { localStorage.setItem('swifthaul-theme', next); } catch (e) {}
  });
  const navToggle = document.querySelector('.nav-toggle');
  const nav = document.querySelector('.site-nav');
  if (navToggle && nav) navToggle.addEventListener('click', () => {
    const open = nav.classList.toggle('open');
    navToggle.setAttribute('aria-expanded', String(open));
  });
  const check = document.querySelector('#tracking-check');
  if (check) check.addEventListener('click', () => {
    const ref = document.querySelector('#tracking-id').value.trim();
    document.querySelector('#tracking-result').textContent = ref
      ? 'Tracking is not live yet, so reference ' + ref + ' cannot be checked here. No status has been invented.'
      : 'Enter a reference first. Tracking is not live yet, so no status can be checked here.';
  });
  const build = document.querySelector('#quote-build');
  if (build) build.addEventListener('click', () => {
    const get = id => document.querySelector(id).value.trim() || 'Not stated';
    document.querySelector('#quote-result').textContent =
      'Pickup: ' + get('#q-pickup') + '. Drop: ' + get('#q-drop') + '. Goods: ' + get('#q-goods') +
      '. Weight and size: ' + get('#q-weight') + '. Timing: ' + get('#q-time') +
      '. Contact details and prices remain Not stated. Nothing was sent.';
  });
})();
