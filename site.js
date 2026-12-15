'use strict';
// Homelancer website v3: mobile menu and the artwork viewer. Pages work without this script.
(() => {
  const btn = document.querySelector('.menu-toggle');
  const menu = document.getElementById('mobile-menu');
  if (btn && menu) {
    const close = (focus = false) => {
      menu.hidden = true; btn.setAttribute('aria-expanded', 'false'); btn.setAttribute('aria-label', 'Open menu');
      if (focus) btn.focus();
    };
    btn.addEventListener('click', () => {
      const open = menu.hidden;
      menu.hidden = !open; btn.setAttribute('aria-expanded', String(open)); btn.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
    });
    menu.addEventListener('click', e => { if (e.target.closest('a')) close(); });
    document.addEventListener('keydown', e => { if (e.key === 'Escape' && !menu.hidden) close(true); });
    document.addEventListener('click', e => { if (!e.target.closest('.site-header')) close(); });
    matchMedia('(min-width:1081px)').addEventListener('change', e => { if (e.matches) close(); });
  }
  const dlg = document.querySelector('.art-dialog');
  if (dlg && typeof dlg.showModal === 'function') {
    const img = dlg.querySelector('img');
    document.addEventListener('click', e => {
      const z = e.target.closest('.zoom');
      if (!z) return;
      e.preventDefault();
      img.src = z.dataset.full; img.alt = z.querySelector('img')?.alt || '';
      dlg.showModal();
    });
    dlg.querySelector('.art-close').addEventListener('click', () => dlg.close());
    dlg.addEventListener('click', e => { if (e.target === dlg) dlg.close(); });
    dlg.addEventListener('close', () => { img.removeAttribute('src'); });
  }
})();
