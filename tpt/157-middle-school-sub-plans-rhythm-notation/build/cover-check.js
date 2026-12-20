
const { chromium } = require('playwright');
const url = require('url');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1000, height: 1000 } });
  await p.goto(url.pathToFileURL(process.argv[2]).href, { waitUntil: 'load' });
  await p.evaluate(() => document.fonts.ready);
  const r = await p.evaluate(() => {
    const out = [];
    const q = s => [...document.querySelectorAll(s)];
    q('.tt1').forEach(e => { const r = e.getBoundingClientRect(); if (r.left < 24 || r.right > 976) out.push('title line too wide: ' + e.innerText + ' ' + r.left.toFixed(0) + '-' + r.right.toFixed(0)); });
    const big = q('.tt1.hd')[0];
    if (big && parseFloat(getComputedStyle(big).fontSize) < 120) out.push('big title line is under 12% of the height');
    const blk = q('.hcard, .rib2, .shot, .num2').map(e => [e, e.getBoundingClientRect()]);
    blk.forEach(([e, r]) => { if (r.left < 40 || r.right > 960) out.push(e.className + ' outside the colour block sides'); });
    const rb = q('.rib2').map(e => e.getBoundingClientRect());
    const sh = q('.shot')[0];
    if (sh) { const s = sh.getBoundingClientRect(); rb.forEach(x => { if (!(x.right < s.left || x.left > s.right || x.bottom < s.top || x.top > s.bottom)) out.push('a ribbon covers the page mockup'); }); }
    const card = q('.hcard')[0].getBoundingClientRect();
    if (sh) { const s = sh.getBoundingClientRect(); if (s.left < card.right + 4) out.push('page mockup touches the excerpt card'); }
    rb.forEach(x => { if (x.left < card.right + 4) out.push('a ribbon touches the excerpt card'); });
    const titleTop = q('.tt1')[0].getBoundingClientRect().top;
    q('.hcard svg, .hcard').forEach(e => { if (e.getBoundingClientRect().bottom > titleTop - 8) out.push('excerpt card runs into the title'); });
    const ser = document.querySelector('.ser'), band = document.querySelector('.band');
    const sub = q('.sub')[0].getBoundingClientRect();
    if (ser && sub.bottom > ser.getBoundingClientRect().top - 6) out.push('subtitle touches the series bar');
    if (ser && ser.getBoundingClientRect().bottom > band.getBoundingClientRect().top - 6) out.push('series bar touches the band');
    return out;
  });
  console.log(JSON.stringify(r));
  await b.close();
})().catch(e => { console.error(e); process.exit(1); });
