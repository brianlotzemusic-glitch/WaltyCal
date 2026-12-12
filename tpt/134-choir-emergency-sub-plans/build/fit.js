
const { chromium } = require('playwright');
const url = require('url');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1000, height: 1056 }, deviceScaleFactor: 1 });
  await p.goto(url.pathToFileURL(process.argv[2]).href, { waitUntil: 'load' });
  await p.evaluate(() => document.fonts.ready);
  const r = await p.evaluate(() => {
    const out = {};
    const over = m => { const l = m.lastElementChild; return m.scrollHeight > m.clientHeight + 1 || (l && l.getBoundingClientRect().bottom > m.getBoundingClientRect().bottom - 10); };
    document.querySelectorAll('.page').forEach((pg, i) => {
      const m = pg.querySelector('.main');
      if (!m) return;
      if (pg.dataset.fit) {
        const [prop, lo, hi, step] = pg.dataset.fit.split(',');
        let v = +hi;
        pg.style.setProperty(prop, v + 'pt');
        while (over(m) && v > +lo) { v = Math.round((v - +step) * 100) / 100; pg.style.setProperty(prop, v + 'pt'); }
        out[i] = [prop, v];
      }
      if (pg.dataset.grow) {
        const [prop, lo, hi, step] = pg.dataset.grow.split(',');
        let v = +lo;
        pg.style.setProperty(prop, v + 'pt');
        while (v < +hi) {
          const nv = v + +step;
          pg.style.setProperty(prop, nv + 'pt');
          if (over(m)) { pg.style.setProperty(prop, v + 'pt'); break; }
          v = nv;
        }
        out[i] = [prop, v];
      }
    });
    return out;
  });
  console.log(JSON.stringify(r));
  await b.close();
})().catch(e => { console.error(e); process.exit(1); });
