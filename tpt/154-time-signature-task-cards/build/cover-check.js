
const { chromium } = require('playwright');
const url = require('url');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1000, height: 1000 } });
  await p.goto(url.pathToFileURL(process.argv[2]).href, { waitUntil: 'load' });
  await p.evaluate(() => document.fonts.ready);
  const r = await p.evaluate(() => {
    const out = [];
    const items = [...document.querySelectorAll('.rib, .shot, .hd, .sub, .store, .stepc, .lbl')].map(e => [e, e.getBoundingClientRect()]);
    items.forEach(([e, r]) => {
      if (r.left < 14 || r.right > 986) out.push(e.className + ' too close to a side edge');
      if (e.scrollWidth > e.clientWidth + 1 && e.matches('.hd,.sub')) out.push('text clipped: ' + e.innerText);
    });
    const band = document.querySelector('.band').getBoundingClientRect();
    items.forEach(([e, r]) => { if (r.bottom > band.top - 6) out.push((e.className || e.tagName) + ' touches the bottom band'); });
    const ribs = [...document.querySelectorAll('.rib')].map(x => x.getBoundingClientRect());
    for (let i = 0; i < ribs.length; i++) for (let j = i + 1; j < ribs.length; j++) if (!(ribs[i].right < ribs[j].left || ribs[j].right < ribs[i].left || ribs[i].bottom < ribs[j].top || ribs[j].bottom < ribs[i].top)) out.push('ribbons overlap');
    const shot = document.querySelector('.panel2 .shot');
    if (shot) { const s = shot.getBoundingClientRect(); ribs.forEach(q => { if (!(q.right < s.left || q.left > s.right || q.bottom < s.top || q.top > s.bottom)) out.push('a ribbon covers the page mockup'); });
      if (s.bottom > band.top) out.push('mockup runs into the band'); }
    const heads = [...document.querySelectorAll('.hd')].map(e => parseFloat(getComputedStyle(e).fontSize));
    if (document.querySelector('.panel2') && Math.max(...heads) < 120) out.push('big title line is under 12% of the height');
    const hs = [...document.querySelectorAll('.hd')].map(e => e.getBoundingClientRect());
    for (let i = 0; i < hs.length; i++) for (let j = i + 1; j < hs.length; j++) if (!(hs[i].bottom <= hs[j].top + 2 || hs[j].bottom <= hs[i].top + 2)) out.push('title lines overlap');
    return out;
  });
  console.log(JSON.stringify(r));
  await b.close();
})().catch(e => { console.error(e); process.exit(1); });
