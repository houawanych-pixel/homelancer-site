'use strict';
const menuButton = document.querySelector('.menu-toggle');
const menu = document.getElementById('mobile-menu');
function closeMenu(returnFocus = false) {
  menu.hidden = true;
  menuButton.setAttribute('aria-expanded', 'false');
  menuButton.setAttribute('aria-label', 'Open navigation');
  if (returnFocus) menuButton.focus();
}
menuButton.addEventListener('click', () => {
  const open = menu.hidden;
  menu.hidden = !open;
  menuButton.setAttribute('aria-expanded', String(open));
  menuButton.setAttribute('aria-label', open ? 'Close navigation' : 'Open navigation');
});
menu.addEventListener('click', event => { if (event.target.closest('a')) closeMenu(); });
document.addEventListener('keydown', event => { if (event.key === 'Escape' && !menu.hidden) closeMenu(true); });
document.addEventListener('click', event => { if (!event.target.closest('.site-header')) closeMenu(); });
window.addEventListener('hashchange', () => closeMenu());
matchMedia('(min-width:761px)').addEventListener('change', event => { if (event.matches) closeMenu(); });
const choices = [...document.querySelectorAll('.faction-choice')];
const factions = [
  {
    "name": "Elyza",
    "slug": "elyza",
    "accent": "#7fa2ff"
  },
  {
    "name": "Unity",
    "slug": "unity",
    "accent": "#5fe4ff"
  },
  {
    "name": "Solarion",
    "slug": "solarion",
    "accent": "#ffb84a"
  },
  {
    "name": "Imperium",
    "slug": "imperium",
    "accent": "#ff5a6e"
  },
  {
    "name": "Covenant",
    "slug": "covenant",
    "accent": "#c49bff"
  },
  {
    "name": "Orion",
    "slug": "orion",
    "accent": "#4fe39a"
  },
  {
    "name": "Savagers",
    "slug": "savagers",
    "accent": "#ff8a45"
  },
  {
    "name": "Liberator",
    "slug": "liberator",
    "accent": "#3fe0cf"
  },
  {
    "name": "Solrath",
    "slug": "solrath",
    "accent": "#ff3b55"
  },
  {
    "name": "Gadversee",
    "slug": "gadversee",
    "accent": "#8fff4a"
  },
  {
    "name": "Arctides",
    "slug": "arctides",
    "accent": "#a8e8ff"
  },
  {
    "name": "Cybermorphs",
    "slug": "cybermorphs",
    "accent": "#ff5ce0"
  },
  {
    "name": "Phenom",
    "slug": "phenom",
    "accent": "#b88bff"
  },
  {
    "name": "Kaijurai",
    "slug": "kaijurai",
    "accent": "#eeff4d"
  }
];
let selected = 0;
function showFaction(index) {
  selected = (index + factions.length) % factions.length;
  const faction = factions[selected];
  const image = document.getElementById('faction-image');
  image.src = `assets/factions/${faction.slug}.webp`;
  image.alt = `${faction.name} faction concept art`;
  document.getElementById('faction-name').textContent = faction.name.toUpperCase();
  document.getElementById('faction-index').textContent = `Faction archive / ${String(selected + 1).padStart(2, '0')}`;
  choices.forEach((button, i) => button.setAttribute('aria-pressed', String(i === selected)));
  if (matchMedia('(max-width:760px)').matches) {
    const rail = document.querySelector('.faction-list');
    const button = choices[selected];
    rail.scrollTo({left:button.offsetLeft - rail.offsetLeft - 3, behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'instant':'smooth'});
  }
}
choices.forEach((button, i) => button.addEventListener('click', () => showFaction(i)));
document.getElementById('faction-prev').addEventListener('click', () => showFaction(selected - 1));
document.getElementById('faction-next').addEventListener('click', () => showFaction(selected + 1));
document.querySelector('.faction-display').addEventListener('keydown', event => {
  if (event.key === 'ArrowLeft' || event.key === 'ArrowRight') { event.preventDefault(); showFaction(selected + (event.key === 'ArrowRight' ? 1 : -1)); }
});

// Native dialog gives the artwork room to breathe and supports Escape/focus return.
const artDialog = document.querySelector('.art-dialog');
const artDialogImage = document.getElementById('art-dialog-image');
document.querySelectorAll('.artwork-open').forEach(button => {
  button.addEventListener('click', () => {
    artDialogImage.src = button.dataset.artwork;
    artDialogImage.alt = button.querySelector('img').alt;
    artDialog.showModal();
  });
});
document.querySelector('.art-close').addEventListener('click', () => artDialog.close());
artDialog.addEventListener('click', event => {
  if (event.target !== artDialog) return;
  const rect = artDialog.getBoundingClientRect();
  if (event.clientX < rect.left || event.clientX > rect.right || event.clientY < rect.top || event.clientY > rect.bottom) artDialog.close();
});
