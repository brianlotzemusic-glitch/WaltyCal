
const { chromium } = require('playwright');
const url = require('url');
(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1000, height: 1000 } });
  await page.goto(url.pathToFileURL(process.argv[2]).href, { waitUntil: 'load' });
  await page.evaluate(() => document.fonts.ready);
  const res = await page.evaluate(() => {
    const hero = document.querySelector('[data-hero]');
    if (!hero) return { hero: null };
    const h = hero.getBoundingClientRect();
    const out = [];
    document.querySelectorAll('.shot, .rib').forEach(el => {
      const r = el.getBoundingClientRect();
      const ox = Math.min(h.right, r.right) - Math.max(h.left, r.left), oy = Math.min(h.bottom, r.bottom) - Math.max(h.top, r.top);
      if (ox > 0 && oy > 0) out.push(el.className + ' overlaps the hero by ' + Math.round(ox) + 'x' + Math.round(oy));
    });
    return { hero: [h.left, h.top, h.right, h.bottom], out };
  });
  require('fs').writeFileSync(process.argv[3], JSON.stringify(res));
  await browser.close();
})().catch(e => { console.error(e); process.exit(1); });
