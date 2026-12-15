const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const bad = []; const seen = new Set(); let n = 0;
for (const p of ['index.html','lore.html','factions.html','help/']) {
  const pg = await b.newPage(); const errs = []; pg.on('pageerror', e => errs.push(e.message));
  await pg.goto((process.argv[2] || 'http://localhost:8088') + '/' + p, { waitUntil: 'load' }); await pg.waitForTimeout(500);
  const links = await pg.evaluate(() => [...document.querySelectorAll('a[href]')].map(a => a.href));
  for (const l of links) { const u = new URL(l);
    if (u.host === new URL(process.argv[2] || 'http://localhost:8088').host) { const key = u.pathname; if (seen.has(key)) {} else { seen.add(key); const r = await pg.request.get(u.origin + u.pathname); n++; if (r.status() >= 400) bad.push(p + ' -> ' + l + ' ' + r.status()); }
      if (u.hash) { const ok = await pg.request.get(u.origin + u.pathname).then(r => r.text()).then(t => t.includes('id="' + u.hash.slice(1) + '"')); if (!ok) bad.push(p + ' -> missing anchor ' + l); } }
    else if (!/houawanych-pixel\.github\.io|homelancergame\.com/.test(u.host)) bad.push('external ' + l); }
  console.log(p, 'links', links.length, 'pageerrors', errs);
  // mobile menu
  await pg.close(); }
const m = await b.newPage({ viewport: { width: 390, height: 844 } }); await m.goto('http://localhost:8088/lore.html');
await m.click('.menu-toggle'); const vis = await m.isVisible('#mobile-menu'); await m.keyboard.press('Escape'); const hid = await m.isHidden('#mobile-menu');
await m.click('.zoom >> nth=0'); const dlg = await m.evaluate(() => document.querySelector('.art-dialog').open);
console.log('checked', n, 'internal files; bad:', bad, 'menu open/close', vis, hid, 'dialog', dlg); await b.close(); })();
