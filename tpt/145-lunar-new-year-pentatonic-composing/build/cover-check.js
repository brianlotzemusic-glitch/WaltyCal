
const { chromium } = require('playwright');
const url = require('url');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1000, height: 1000 } });
  await p.goto(url.pathToFileURL(process.argv[2]).href, { waitUntil: 'load' });
  await p.evaluate(() => document.fonts.ready);
  const r = await p.evaluate(() => {
    const out = [];
    const sq = document.querySelector('.sq').getBoundingClientRect();
    const items = [...document.querySelectorAll('.rib, .shot, .hd, .sub, .store, img')].map(e => [e, e.getBoundingClientRect()]);
    items.forEach(([e, r]) => {
      if (e.matches('.shot') ) { if (r.left < 14 || r.right > 986) out.push('mockup too close to the image edge'); }
      if (r.left < 12 && !e.closest('.panel2')) out.push(e.className + ' too close to the left edge');
      if (r.right > 988 && !e.closest('.panel2')) out.push(e.className + ' too close to the right edge');
      if (e.scrollWidth > e.clientWidth + 1 && e.matches('.hd,.sub')) out.push('text clipped: ' + e.innerText);
    });
    const band = document.querySelector('.band').getBoundingClientRect();
    items.forEach(([e, r]) => { if (r.bottom > band.top - 6 && !e.matches('.band')) out.push((e.className || e.tagName) + ' touches the bottom band'); });
    const shot = document.querySelector('.shot'), rib = [...document.querySelectorAll('.rib')], disc = document.querySelector('.panel2 > div');
    if (shot && disc) { const s = shot.getBoundingClientRect(); rib.forEach(rb => { const q = rb.getBoundingClientRect(); if (!(q.right < s.left || q.left > s.right || q.bottom < s.top || q.top > s.bottom)) out.push('a ribbon covers the page mockup'); });
      const d = disc.getBoundingClientRect(); if (!(s.left > d.right - 30)) out.push('mockup covers the hero disc'); }
    const ribs = rib.map(x => x.getBoundingClientRect()); for (let i = 0; i < ribs.length; i++) for (let j = i + 1; j < ribs.length; j++) if (!(ribs[i].right < ribs[j].left || ribs[j].right < ribs[i].left)) out.push('ribbons overlap');
    rib.forEach(rb => { const q = rb.getBoundingClientRect(); if (q.left < 14 || q.right > 986) out.push('ribbon too close to the edge'); });
    const heads = [...document.querySelectorAll('.hd')].map(e => parseFloat(getComputedStyle(e).fontSize));
    if (Math.max(...heads) < 120) out.push('big title line is under 12% of the height');
    return out;
  });
  console.log(JSON.stringify(r));
  await b.close();
})().catch(e => { console.error(e); process.exit(1); });
