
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
      const cn = e => (e.className && e.className.baseVal !== undefined ? e.className.baseVal : e.className);
      document.querySelectorAll('.page').forEach((pg, i) => {
        const pr = pg.getBoundingClientRect();
        const ft = pg.querySelector('.foot');
        const ftop = ft ? ft.getBoundingClientRect().top : pr.bottom;
        if (pg.scrollHeight > pg.clientHeight + 1) res.push(`page ${i + 1}: content overflows the page`);
        pg.querySelectorAll('*').forEach(el => {
          if (ft && ft.contains(el)) return;
          if (el.closest('.wm') || el.classList.contains('wm')) return;
          if (el.closest('svg') && !el.matches('svg')) return;
          if (el.closest('.cover')) return;
          const r = el.getBoundingClientRect();
          if (r.height === 0 || r.width === 0) return;
          if (r.bottom > ftop - 3) res.push(`page ${i + 1}: ${el.tagName}.${cn(el)} bottom is ${(r.bottom - ftop).toFixed(1)}px vs the footer rule (needs <= -3)`);
          if (r.right > pr.right - 0.35 * 96 + 0.5 || r.left < pr.left + 0.35 * 96 - 0.5) res.push(`page ${i + 1}: ${el.tagName}.${cn(el)} too close to the page edge`);
        });
        pg.querySelectorAll('.card').forEach(cd => {
          const cr = cd.getBoundingClientRect();
          cd.querySelectorAll('*').forEach(e => {
            if (e.closest('svg') && !e.matches('svg')) return;
            const r = e.getBoundingClientRect();
            if (r.width === 0) return;
            if (r.bottom > cr.bottom - 3 || r.top < cr.top || r.right > cr.right - 3 || r.left < cr.left + 3) res.push(`page ${i + 1}: card ${cd.dataset.n}: ${e.tagName}.${cn(e)} leaves the card`);
            if (e.scrollWidth > e.clientWidth + 1 && e.matches('.chp, .chp span, .itm, .term, .mean, .qbig, .ask')) res.push(`page ${i + 1}: card ${cd.dataset.n}: text overflows ${cn(e)}`);
          });
          const st = cd.querySelector('.stage'), ask = cd.querySelector('.ask'), row = cd.querySelector('.row');
          const kids = [...st.children];
          kids.forEach(k => { const kr = k.getBoundingClientRect(), sr = st.getBoundingClientRect();
            if (kr.top < sr.top - 0.5 || kr.bottom > sr.bottom + 0.5) res.push(`page ${i + 1}: card ${cd.dataset.n}: stage content taller than its box`);
            if (kr.top < row.getBoundingClientRect().bottom + 1) res.push(`page ${i + 1}: card ${cd.dataset.n}: stage touches the number row`);
            if (kr.bottom > ask.getBoundingClientRect().top - 1) res.push(`page ${i + 1}: card ${cd.dataset.n}: stage touches the question`); });
          const chs = cd.querySelectorAll('.chp');
          chs.forEach((c1, a) => { const x = c1.getBoundingClientRect(); chs.forEach((c2, bb) => { if (bb <= a) return; const y = c2.getBoundingClientRect(); if (!(x.right <= y.left + 0.5 || y.right <= x.left + 0.5)) res.push(`page ${i + 1}: card ${cd.dataset.n}: choices overlap`); }); });
        });
        pg.querySelectorAll('td, th').forEach(td => { if (td.scrollWidth > td.clientWidth + 1) res.push(`page ${i + 1}: text overflows a table cell: "${td.innerText.trim().slice(0, 30)}"`); });
        pg.querySelectorAll('.rr').forEach(rr => {
          const q = rr.getBoundingClientRect();
          rr.querySelectorAll('*').forEach(e => { const r = e.getBoundingClientRect(); if (r.right > q.right - 3 || r.bottom > q.bottom || r.top < q.top) res.push(`page ${i + 1}: record row ${rr.dataset.n}: ${cn(e)} leaves the row`); });
        });
        pg.querySelectorAll('.ex, .ladder').forEach(bx => {
          const q = bx.getBoundingClientRect();
          bx.querySelectorAll('svg, p, .lx').forEach(e => { const r = e.getBoundingClientRect(); if (r.right > q.right - 4 || r.left < q.left + 4 || r.top < q.top + 2 || r.bottom > q.bottom - 2) res.push(`page ${i + 1}: ${cn(e)} leaves its box`); });
        });
        pg.querySelectorAll('.ladder').forEach(l => { const xs = [...l.children].map(c => c.getBoundingClientRect()); xs.forEach((a, k) => xs.forEach((c, m) => { if (m > k && !(a.right <= c.left + 0.5 || c.right <= a.left + 0.5)) res.push(`page ${i + 1}: ladder items overlap`); })); });
      });
      return res;
    });
    out.push(...r.map(x => f.split('/').pop() + ': ' + x));
    await p.close();
  }
  await b.close();
  console.log(JSON.stringify(out));
})().catch(e => { console.error(e); process.exit(1); });
