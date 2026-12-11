
const { chromium } = require('playwright'); const url = require('url');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto(url.pathToFileURL(process.argv[2]).href, { waitUntil: 'load' });
  await p.evaluate(() => document.fonts.ready);
  const res = await p.evaluate(() => {
    const errs = []; const start = document.querySelector('.tp');
    for (const t of document.querySelectorAll('.tp .tk')) {
      const n = t.dataset.n; const r = t.getBoundingClientRect();
      if (t.scrollHeight > t.clientHeight + 0.5 || t.scrollWidth > t.clientWidth + 0.5) errs.push('ticket ' + n + ' content overflows its cell by ' + (t.scrollHeight - t.clientHeight) + 'px');
      const qs = [...t.querySelectorAll('.tq')].map(e => e.getBoundingClientRect());
      const self = t.querySelector('.tself').getBoundingClientRect(); const head = t.querySelector('.tkh').getBoundingClientRect();
      for (let i = 0; i < qs.length; i++) {
        if (qs[i].top < head.bottom - 0.5) errs.push('ticket ' + n + ' question ' + (i + 1) + ' runs into the header');
        if (i && qs[i].top < qs[i - 1].bottom + 2) errs.push('ticket ' + n + ' questions ' + i + ' and ' + (i + 1) + ' closer than 2px');
        if (qs[i].bottom > self.top - 2) errs.push('ticket ' + n + ' question ' + (i + 1) + ' touches the I-feel row');
      }
      for (const e of t.querySelectorAll('svg, .op, .sqc, .wl2, .bx')) {
        const q = e.getBoundingClientRect();
        if (q.right > r.right - 8 || q.left < r.left + 8) errs.push('ticket ' + n + ': ' + (e.getAttribute('class') || e.tagName) + ' within 8px of the ticket side');
      }
    }
    for (const k of document.querySelectorAll('.ks')) {
      if (k.scrollHeight > k.clientHeight + 0.5) errs.push('key block overflows');
    }
    return errs;
  });
  console.log(JSON.stringify(res)); await b.close();
})();
