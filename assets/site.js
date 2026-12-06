document.querySelectorAll('[data-year]').forEach(el => {
  el.textContent = new Date().getFullYear();
});

document.querySelectorAll('[data-print]').forEach(el => {
  el.addEventListener('click', () => window.print());
});
