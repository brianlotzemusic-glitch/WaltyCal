
const { chromium } = require('playwright'); const url = require('url');
(async () => {
  const b = await chromium.launch(); const bad = [];
  for (const f of process.argv.slice(2)) {
    const ctx = await b.newContext({ viewport: { width: 1100, height: 1200 } }); const page = await ctx.newPage();
    await page.goto(url.pathToFileURL(f).href, { waitUntil: 'load' }); await page.evaluate(() => document.fonts.ready);
    const r = await page.evaluate(() => {
      const out = [];
      const over = (el, box, label) => {
        if (el.scrollHeight > el.clientHeight + 1 || el.scrollWidth > el.clientWidth + 1) out.push(label + ' scroll ' + el.scrollWidth + 'x' + el.scrollHeight + ' in ' + el.clientWidth + 'x' + el.clientHeight);
      };
      document.querySelectorAll('.page').forEach((p, i) => {
        over(p, p, 'page ' + (i + 1));
        const pr = p.getBoundingClientRect(); const foot = p.querySelector('.foot');
        p.querySelectorAll('*').forEach(e => { if (e.closest('svg') && e.tagName !== 'svg') return; if (e.closest('.wm') || e.closest('[data-kind=cover]')) return; const r = e.getBoundingClientRect();
          if (r.width && (r.right > pr.right - 24 || r.left < pr.left + 24 || r.bottom > pr.bottom - 20)) out.push('page ' + (i + 1) + ' element near the edge: ' + e.tagName + '.' + e.className);
          if (foot && !foot.contains(e) && r.height && r.bottom > foot.getBoundingClientRect().top + 0.5 && r.top < foot.getBoundingClientRect().bottom && !e.contains(foot) && e.className !== 'grid' && e.className !== 'keys' && !e.closest('.grid') && !e.closest('.keys')) out.push('page ' + (i + 1) + ' overlaps the footer: ' + e.tagName + '.' + e.className);
        });
      });
      document.querySelectorAll('.cd, .ke, .cc, .sqcard').forEach(e => {
        const er = e.getBoundingClientRect();
        e.querySelectorAll('*').forEach(c => { if ((c.closest('svg') && c.tagName !== 'svg') || c.classList.contains('ac')) return; const r = c.getBoundingClientRect(); if (r.width && (r.right > er.right + 0.5 || r.bottom > er.bottom + 0.5 || r.left < er.left - 0.5)) out.push(e.className + ' ' + (e.dataset.n || '') + ' child out of box: ' + c.tagName + '.' + c.className); }); });
      document.querySelectorAll('.sq .chk').forEach(e => { if (e.dataset.edge) return; const r = e.getBoundingClientRect(); if (!e.closest('.sq')) return; const s = e.closest('.sq').getBoundingClientRect();
        if (r.left < s.left + 8 || r.right > s.right - 8 || r.top < s.top + 8 || r.bottom > s.bottom + 0.5 && !e.dataset.edge) out.push('square element near the edge: ' + e.className + ' ' + Math.round(r.left - s.left) + ',' + Math.round(r.top - s.top)); });
      return out;
    });
    r.forEach(x => bad.push(f.split('/').pop() + ': ' + x)); await ctx.close();
  }
  await b.close(); console.log(bad.join('\n'));
})();
