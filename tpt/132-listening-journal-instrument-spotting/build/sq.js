
const { chromium } = require('playwright'); const url = require('url');
(async () => {
  const b = await chromium.launch(); const out = {};
  for (const f of process.argv.slice(2)) {
    const p = await b.newPage({ viewport: { width: 1000, height: 1000 } });
    await p.goto(url.pathToFileURL(f).href, { waitUntil: 'load' });
    await p.evaluate(() => document.fonts.ready);
    out[f] = await p.evaluate(() => {
      const errs = []; const M = 26;
      const rc = e => e.getBoundingClientRect();
      const named = ['.shot', '.rib', '.rib2', '.callout', '.step', '.card', '.pill', '.wk', '.hd', '.sub', '.store', '.lbl', '.art'];
      for (const sel of named) for (const e of document.querySelectorAll(sel)) {
        let r = rc(e); if (r.width === 0) continue;
        if (['.hd', '.sub', '.store', '.lbl'].includes(sel)) { const rg = document.createRange(); rg.selectNodeContents(e); r = rg.getBoundingClientRect(); }
        if (r.left < M - 0.5 || r.right > 1000 - M + 0.5 || r.top < 18) errs.push(sel + ' too near an image edge: ' + [r.left, r.top, r.right, r.bottom].map(Math.round));
        if (!e.classList.contains('pg') && e.scrollWidth > e.clientWidth + 2 && getComputedStyle(e).overflow !== 'visible') errs.push(sel + ' text wider than its box');
      }
      const band = document.querySelector('.band'); const bt = band ? rc(band).top : 1000;
      for (const sel of named) for (const e of document.querySelectorAll(sel)) { const r = rc(e); if (r.width && r.bottom > bt - 22) errs.push(sel + ' within 22px of the band: ' + Math.round(r.bottom) + ' vs ' + Math.round(bt)); }
      for (const box of document.querySelectorAll('.callout, .wk, .pill')) {
        const br = rc(box);
        for (const c of box.querySelectorAll('*')) { if (c.closest('svg') && c.tagName.toLowerCase() !== 'svg') continue; const r = rc(c); if (!r.width) continue;
          if (r.left < br.left - 2 || r.right > br.right + 2 || r.top < br.top - 2 || r.bottom > br.bottom + 2) { errs.push('content pokes out of its box: ' + c.tagName + ' ' + box.className); break; } }
      }
      const ribs = [...document.querySelectorAll('.rib')].map(rc); const ttl = document.querySelector('.ttl');
      if (ribs.length && ttl) { const gap = rc(ttl.querySelector('.hd')).top - Math.max(...ribs.map(r => r.bottom)); if (gap < 40) errs.push('banner only ' + Math.round(gap) + 'px above the title text'); }
      const cards = [...document.querySelectorAll('.cvr .card, .cvr .pill')].map(rc);
      for (let i = 0; i < cards.length; i++) for (let j = i + 1; j < cards.length; j++) { const a = cards[i], c = cards[j]; if (!(a.right <= c.left || c.right <= a.left || a.bottom <= c.top || c.bottom <= a.top)) errs.push('two cover cards overlap'); }
      const panel = document.querySelector('.panel');
      if (panel) { const pr = rc(panel); for (const c of document.querySelectorAll('.panel .card')) { const r = rc(c); if (r.top < pr.top + 12 || r.bottom > pr.bottom - 12) errs.push('cover card within 12px of the colour panel edge'); } }
      return errs;
    });
  }
  console.log(JSON.stringify(out)); await b.close();
})();
