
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
        if (pg.classList.contains('cover')) return;
        pg.querySelectorAll('*').forEach(el => {
          if (ft && ft.contains(el)) return;
          if (el.closest('.wm') || el.classList.contains('wm')) return;
          if (el.closest('svg') && !el.matches('svg')) return;
          const r = el.getBoundingClientRect();
          if (r.height === 0 || r.width === 0) return;
          if (r.bottom > ftop - 3) res.push(`page ${i + 1}: ${el.tagName}.${el.className && el.className.baseVal !== undefined ? el.className.baseVal : el.className} bottom is ${(r.bottom - ftop).toFixed(1)}px vs the footer rule (needs <= -3)`);
          if (r.right > pr.right - 0.35 * 96 + 0.5 || r.left < pr.left + 0.35 * 96 - 0.5) res.push(`page ${i + 1}: ${el.tagName}.${el.className && el.className.baseVal !== undefined ? el.className.baseVal : el.className} too close to the page edge`);
        });
        pg.querySelectorAll('.card').forEach(cd => {
          const cr = cd.getBoundingClientRect();
          cd.querySelectorAll('*').forEach(e => {
            if (e.closest('svg') && !e.matches('svg')) return;
            const r = e.getBoundingClientRect();
            if (r.height === 0) return;
            if (r.bottom > cr.bottom - 3 || r.top < cr.top || r.right > cr.right - 2 || r.left < cr.left) res.push(`page ${i + 1}: card ${cd.dataset.n}: ${e.tagName}.${e.className} leaves the card`);
          });
          const row = cd.querySelector('.row'), stf = cd.querySelector('.stf'), ask = cd.querySelector('.ask, .opts');
          if (stf && row && stf.firstElementChild && stf.firstElementChild.getBoundingClientRect().top < row.getBoundingClientRect().bottom + 2) res.push(`page ${i + 1}: card ${cd.dataset.n}: picture touches the number row`);
          if (stf && ask && stf.lastElementChild && stf.lastElementChild.getBoundingClientRect().bottom > ask.getBoundingClientRect().top - 2) res.push(`page ${i + 1}: card ${cd.dataset.n}: picture touches the prompt`);
          cd.querySelectorAll('.brow').forEach(br => {
            const lt = br.querySelector('.lt').getBoundingClientRect(), sv = br.querySelector('svg').getBoundingClientRect();
            if (sv.left - lt.right < 8) res.push(`page ${i + 1}: card ${cd.dataset.n}: bar letter is within 8px of the bar`);
          });
        });
        pg.querySelectorAll('td, th').forEach(td => {
          if (td.scrollWidth > td.clientWidth + 1) res.push(`page ${i + 1}: text overflows a table cell: "${td.innerText.trim().slice(0, 30)}"`);
        });
        pg.querySelectorAll('.rr').forEach(rr => {
          const q = rr.getBoundingClientRect();
          rr.querySelectorAll('*').forEach(e => { if (e.closest('svg') && !e.matches('svg')) return; const r = e.getBoundingClientRect(); if (r.height === 0) return; if (r.right > q.right - 3 || r.bottom > q.bottom || r.top < q.top) res.push(`page ${i + 1}: record row ${rr.dataset.n}: ${e.tagName}.${e.className} leaves the row`); });
        });
        pg.querySelectorAll('.sign').forEach(sg => {
          const q = sg.getBoundingClientRect();
          if (sg.scrollHeight > sg.clientHeight + 1) res.push(`page ${i + 1}: sign ${sg.dataset.sign} text overflows`);
        });
        pg.querySelectorAll('.keyt td svg').forEach(sv => {
          const td = sv.closest('td').getBoundingClientRect(), r = sv.getBoundingClientRect();
          if (r.right > td.right - 2) res.push(`page ${i + 1}: key sample wider than its cell`);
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
