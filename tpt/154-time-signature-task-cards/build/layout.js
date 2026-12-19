
const { chromium } = require('playwright');
const url = require('url');
(async () => {
  const b = await chromium.launch();
  const out = [];
  for (const f of process.argv.slice(2)) {
    const p = await b.newPage({ viewport: { width: 816, height: 1056 } });
    await p.goto(url.pathToFileURL(f).href, { waitUntil: 'load' });
    await p.evaluate(() => document.fonts.ready);
    const r = await p.evaluate(() => {
      const res = [];
      document.querySelectorAll('.page').forEach((pg, i) => {
        const pr = pg.getBoundingClientRect();
        const ft = pg.querySelector('.foot');
        const ftop = ft ? ft.getBoundingClientRect().top : pr.bottom;
        if (pg.scrollHeight > pg.clientHeight + 1) res.push(`page ${i + 1}: content overflows the page`);
        pg.querySelectorAll('*').forEach(el => {
          if (ft && ft.contains(el)) return;
          if (el.closest('.wm') || el.classList.contains('wm')) return;
          if (el.closest('svg') && !el.matches('svg')) return;
          const r = el.getBoundingClientRect();
          if (r.height === 0 || r.width === 0) return;
          if (el.matches('.cover, .cover *')) return;
          if (r.bottom > ftop - 3) res.push(`page ${i + 1}: ${el.tagName}.${el.className && el.className.baseVal !== undefined ? el.className.baseVal : el.className} bottom is ${(r.bottom - ftop).toFixed(1)}px vs the footer rule (needs <= -3)`);
          if (r.right > pr.right - 0.35 * 96 + 0.5 || r.left < pr.left + 0.35 * 96 - 0.5) res.push(`page ${i + 1}: ${el.tagName}.${el.className} too close to the page edge`);
        });
        pg.querySelectorAll('.card').forEach(cd => {
          const cr = cd.getBoundingClientRect();
          cd.querySelectorAll('*').forEach(e => {
            if (e.closest('svg') && !e.matches('svg')) return;
            const r = e.getBoundingClientRect();
            if (r.bottom > cr.bottom - 3 || r.top < cr.top || r.right > cr.right - 2 || r.left < cr.left) res.push(`page ${i + 1}: card ${cd.dataset.n}: ${e.tagName}.${e.className && e.className.baseVal !== undefined ? e.className.baseVal : e.className} leaves the card`);
          });
          const sv = cd.querySelector('svg.ns'), ask = cd.querySelector('.ask'), row = cd.querySelector('.row');
          if (sv && ask && sv.getBoundingClientRect().bottom > ask.getBoundingClientRect().top - 2) res.push(`page ${i + 1}: card ${cd.dataset.n}: staff touches the prompt`);
          if (sv && row && sv.getBoundingClientRect().top < row.getBoundingClientRect().bottom + 1) res.push(`page ${i + 1}: card ${cd.dataset.n}: staff touches the number row`);
          if (ask) { const ar = ask.getBoundingClientRect(); if (ar.bottom > cr.bottom - 4) res.push(`page ${i + 1}: card ${cd.dataset.n}: prompt too close to the card bottom`); }
        });
        pg.querySelectorAll('td, th').forEach(td => {
          if (td.scrollWidth > td.clientWidth + 1) res.push(`page ${i + 1}: text overflows a table cell: "${td.innerText.trim().slice(0, 30)}"`);
        });
        pg.querySelectorAll('.rr').forEach(rr => {
          const q = rr.getBoundingClientRect();
          rr.querySelectorAll('*').forEach(e => { const r = e.getBoundingClientRect(); if (r.right > q.right - 3 || r.bottom > q.bottom || r.top < q.top) res.push(`page ${i + 1}: record row ${rr.dataset.n}: ${e.className} leaves the row`); });
        });
        pg.querySelectorAll('.refrow').forEach(rr => {
          const q = rr.getBoundingClientRect();
          rr.querySelectorAll('svg.ns').forEach(e => { const r = e.getBoundingClientRect(); if (r.right > q.right - 4 || r.left < q.left + 4) res.push(`page ${i + 1}: a reference staff leaves its box`); });
        });
      });
      return res;
    });
    out.push(...r.map(x => f.split('/').pop() + ': ' + x));
    await p.close();
  }
  await b.close();
  console.log(JSON.stringify(out));
})().catch(e => { console.error(e); process.exit(1); });
