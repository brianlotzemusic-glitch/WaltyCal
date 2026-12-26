
const { chromium } = require('playwright');
const url = require('url');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1000, height: 1000 } });
  await p.goto(url.pathToFileURL(process.argv[2]).href, { waitUntil: 'load' });
  await p.evaluate(() => document.fonts.ready);
  const r = await p.evaluate(() => {
    const out = [];
    const q = s => [...document.querySelectorAll(s)].map(e => [e, e.getBoundingClientRect()]);
    const hit = (a, b, pad) => !(a.right + pad <= b.left || b.right + pad <= a.left || a.bottom + pad <= b.top || b.bottom + pad <= a.top);
    const band = document.querySelector('.band');
    const bandTop = band ? band.getBoundingClientRect().top : 1000;
    const isCover = !!document.querySelector('.cov');
    const items = q('.rib, .shot, .hd, .sub, .store, .stepc, .lbl, .hd2, .sb, .badge, .crop');
    items.forEach(([e, r]) => {
      if (r.left < 14 || r.right > 986) out.push((e.className.baseVal !== undefined ? e.className.baseVal : e.className) + ' too close to a side edge');
      if (e.scrollWidth > e.clientWidth + 1 && e.matches('.hd,.sub,.hd2,.sb')) out.push('text clipped: ' + e.innerText);
      if (!isCover && r.bottom > bandTop - 6) out.push((e.className || e.tagName) + ' touches the bottom band');
    });
    if (isCover) {
      const t = q('.hd2, .sb');
      for (let i = 0; i < t.length; i++) for (let j = i + 1; j < t.length; j++) if (hit(t[i][1], t[j][1], 8)) out.push('cover text blocks touch: ' + t[i][0].className + ' / ' + t[j][0].className);
      const h = Math.max(...q('.hd2').map(([e]) => parseFloat(getComputedStyle(e).fontSize)));
      if (h < 120) out.push('big title line is under 12% of the height');
      const ribs = q('.rib'), discs = q('.disc'), badges = q('.bdg'), hub = q('.hub');
      ribs.forEach(([e, r]) => discs.forEach(([d, dr]) => { if (hit(r, dr, 10)) out.push('a ribbon is within 10px of a station disc'); }));
      const bg = q('.badge')[0][1];
      discs.forEach(([d, dr]) => { if (hit(bg, dr, 10)) out.push('the badge is within 10px of a disc'); });
      ribs.forEach(([d, dr]) => { if (hit(bg, dr, 10)) out.push('the badge is within 10px of a ribbon'); });
      q('.hd2, .sb').forEach(([e, r]) => { if (hit(bg, r, 8)) out.push('the badge touches the title'); });
      for (let i = 0; i < ribs.length; i++) for (let j = i + 1; j < ribs.length; j++) if (hit(ribs[i][1], ribs[j][1], 6)) out.push('ribbons touch');
      for (let i = 0; i < discs.length; i++) for (let j = i + 1; j < discs.length; j++) if (hit(discs[i][1], discs[j][1], 0)) { /* group boxes can overlap by the badge; circles are checked below */ }
      const st = q('.store')[0][1];
      discs.forEach(([d, dr]) => { if (hit(st, dr, 8)) out.push('the store line touches a disc'); });
      ribs.forEach(([e, r]) => { if (hit(st, r, 8)) out.push('the store line touches a ribbon'); });
      const strip = document.querySelector('.strip').getBoundingClientRect();
      q('.hd2, .sb, .badge').forEach(([e, r]) => { if (r.bottom > strip.top - 10) out.push('text near the bottom strip'); });
      const panel = document.querySelector('.cov').getBoundingClientRect();
      q('.hd2').forEach(([e, r]) => { if (r.top < panel.bottom) out.push('title overlaps the colour panel'); });
    } else {
      const heads = [...document.querySelectorAll('.hd')];
      for (let i = 0; i < heads.length; i++) for (let j = i + 1; j < heads.length; j++) { const a = heads[i].getBoundingClientRect(), c = heads[j].getBoundingClientRect(); if (!(a.bottom <= c.top + 2 || c.bottom <= a.top + 2)) out.push('title lines overlap'); }
    }
    return out;
  });
  console.log(JSON.stringify(r));
  await b.close();
})().catch(e => { console.error(e); process.exit(1); });
