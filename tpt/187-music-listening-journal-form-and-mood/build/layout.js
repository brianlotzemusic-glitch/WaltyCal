
const { chromium } = require('playwright'); const fs = require('fs'), url = require('url');
(async () => {
  const jobs = JSON.parse(fs.readFileSync(process.argv[2], 'utf8')); const browser = await chromium.launch(); const out = {};
  for (const j of jobs) {
    const page = await browser.newPage({ viewport: { width: j.width || 1000, height: j.height || 1000 } });
    await page.goto(url.pathToFileURL(j.html).href, { waitUntil: 'load' });
    await page.evaluate(() => document.fonts.ready);
    out[j.html] = await page.evaluate((mode) => {
      const errs = [], R = e => e.getBoundingClientRect();
      const gap = (a, b) => { const dx = Math.max(b.left - a.right, a.left - b.right, 0), dy = Math.max(b.top - a.bottom, a.top - b.bottom, 0); return Math.hypot(dx, dy); };
      const name = e => (e.className && e.className.baseVal === undefined ? e.className : '') + ':' + (e.textContent || '').trim().slice(0, 24);
      if (mode === 'square') {
        const els = [...document.querySelectorAll('.chk')];
        for (const e of els) {
          const r = R(e); const edge = e.dataset.edge;
          if (!edge && (r.left < 24 || r.right > 976 || r.top < 12 || r.bottom > 976)) errs.push('too close to the image edge: ' + name(e) + ' ' + [r.left, r.top, r.right, r.bottom].map(v => Math.round(v)).join(','));
          if (e.scrollWidth > e.clientWidth + 1 && getComputedStyle(e).display !== 'inline') errs.push('text wider than its box: ' + name(e));
          if (e.scrollHeight > e.clientHeight + 1 && /(shot|card|hero|blk|lvrow|gridc)/.test(e.className)) errs.push('content taller than its box: ' + name(e));
          for (const img of e.querySelectorAll('img')) { const ir = R(img); const er = R(e); if (ir.bottom > er.bottom + 0.5 || ir.right > er.right + 0.5 || img.naturalWidth === 0) errs.push('image cut by its frame: ' + name(e)); }
        }
        for (let i = 0; i < els.length; i++) for (let k = i + 1; k < els.length; k++) {
          const a = els[i], b = els[k]; if (a.contains(b) || b.contains(a)) continue;
          const g = gap(R(a), R(b)); if (g < 10) errs.push('elements closer than 10px (' + Math.round(g) + '): ' + name(a) + ' | ' + name(b));
        }
        for (const p of els) for (const c of els) { if (p !== c && p.contains(c)) { const pr = R(p), cr = R(c); const m = Math.min(cr.left - pr.left, pr.right - cr.right, cr.top - pr.top, pr.bottom - cr.bottom); if (m < 14) errs.push('child has less than 14px padding inside its parent (' + Math.round(m) + '): ' + name(c) + ' in ' + name(p)); } }
        for (const s of document.querySelectorAll('svg')) { const r = R(s); const par = s.parentElement ? R(s.parentElement) : r; if (r.right > par.right + 0.5 || r.left < par.left - 0.5) errs.push('svg wider than its parent'); }
        const mk = document.querySelector('.cover .mock'); if (mk) { const r = R(mk), c = R(document.querySelector('.cover .card')); if (r.right > c.right || r.bottom > c.bottom || r.top < c.top) errs.push('mock-up leaves the card'); }
      } else {
        const pgs = [...document.querySelectorAll('.page')];
        for (const pg of pgs) {
          const pr = R(pg); const pn = 1 + pgs.indexOf(pg);
          if (pg.scrollHeight > pg.clientHeight + 1) errs.push('page content overflows (page ' + pn + ' ' + pg.dataset.kind + '): ' + (pg.scrollHeight - pg.clientHeight) + 'px');
          const kids = [...pg.children].filter(c => !c.classList.contains('wm'));
          for (let i = 1; i < kids.length; i++) if (R(kids[i]).top < R(kids[i - 1]).bottom - 0.5) errs.push('overlap between blocks on page ' + pn + ': ' + name(kids[i - 1]) + ' | ' + name(kids[i]));
          const f = pg.querySelector('.foot'); if (f && R(f).bottom > pr.bottom - 0.3 * 96 + 2) errs.push('footer too low on page ' + pn);
          for (const s of pg.querySelectorAll('svg.gr')) { const r = R(s); if (r.left < pr.left + 0.45 * 96 || r.right > pr.right - 0.45 * 96) errs.push('drawing outside the page margins on page ' + pn); if (f && r.bottom > R(f).top - 3) errs.push('drawing runs into the footer on page ' + pn); }
          for (const e of pg.querySelectorAll('td, th, .tag, .top, li, p, .how')) { if (e.scrollWidth > e.clientWidth + 1) errs.push('text clipped on page ' + pn + ' in ' + name(e)); }
          for (const s of pg.querySelectorAll('svg text')) { const sr = R(s.ownerSVGElement); const r = R(s); if (r.right > sr.right + 1 || r.left < sr.left - 1) errs.push('svg text outside its drawing on page ' + pn + ': ' + name(s)); }
        }
      }
      return errs;
    }, j.mode);
    await page.close();
  }
  await browser.close(); console.log(JSON.stringify(out));
})().catch(e => { console.error(e); process.exit(1); });
