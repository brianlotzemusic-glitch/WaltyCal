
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
      for (const img of document.querySelectorAll('img')) if (img.naturalWidth === 0) errs.push('broken image: ' + img.getAttribute('src'));
      const MINPX = 8 * 96 / 250 + 0.5;   // 8 px at 250 dpi plus a little
      if (mode === 'square') {
        const els = [...document.querySelectorAll('.chk')];
        for (const e of els) {
          const r = R(e); const edge = e.dataset.edge;
          if (!edge && (r.left < 24 || r.right > 976 || r.top < 12 || r.bottom > 976)) errs.push('too close to the image edge: ' + name(e) + ' ' + [r.left, r.top, r.right, r.bottom].map(v => Math.round(v)).join(','));
          if (e.scrollWidth > e.clientWidth + 1 && getComputedStyle(e).display !== 'inline') errs.push('text wider than its box: ' + name(e));
          if (e.scrollHeight > e.clientHeight + 1 && /(shot|card|cc|sqcard|panel)/.test(e.className)) errs.push('content taller than its box: ' + name(e));
        }
        for (let i = 0; i < els.length; i++) for (let k = i + 1; k < els.length; k++) {
          const a = els[i], b = els[k]; if (a.contains(b) || b.contains(a)) continue;
          const g = gap(R(a), R(b)); if (g < 10) errs.push('elements closer than 10px (' + Math.round(g) + '): ' + name(a) + ' | ' + name(b));
        }
        // text blocks that sit on the cover panel need 14px inside the panel; the cover mock-up and cards must not collide with the title text
        for (const e of document.querySelectorAll('.t1,.t2,.t3,.lvl,.rib1,.rib2,.mock')) {
          for (const f of document.querySelectorAll('.t1,.t2,.t3,.lvl,.rib1,.rib2,.mock,.cards,.series')) {
            if (e === f) continue; const g = gap(R(e), R(f)); if (g < 8 && !(e.matches('.t1,.t2,.t3') && f.matches('.t1,.t2,.t3'))) errs.push('cover elements closer than 8px (' + Math.round(g) + '): ' + name(e) + ' | ' + name(f));
          }
          const pn = document.querySelector('.panel'); if (pn) { const pr = R(pn), r = R(e); if (r.left < pr.left + 14 || r.right > pr.right - 14 || r.top < pr.top + 14 || r.bottom > pr.bottom - 14) errs.push('inside the panel with less than 14px: ' + name(e)); }
        }
        // tight text lines: cover title lines may not overlap each other's glyph boxes by more than line-height slack
        for (const box of document.querySelectorAll('.cc, .sqcard, .shot')) {
          const br = R(box);
          for (const k of box.querySelectorAll('*')) { if (k.closest('svg') && k.tagName !== 'svg') continue; const r = R(k); if (r.width === 0 && r.height === 0) continue; if (r.right > br.right + 0.5 || r.bottom > br.bottom + 0.5 || r.left < br.left - 0.5 || r.top < br.top - 0.5) errs.push('content leaves its box: ' + name(k) + ' in ' + name(box)); }
          const sv = box.querySelector('svg'); if (sv) { const sr = R(sv); for (const k of box.querySelectorAll('.cn,.ct,.cl,.ci,.co')) { const g2 = gap(sr, R(k)); if (g2 < 8) errs.push('label closer than 8px to the notation (' + Math.round(g2) + '): ' + name(k)); } }
        }
        for (const s of document.querySelectorAll('svg')) { const r = R(s); const par = s.parentElement ? R(s.parentElement) : r; if (r.right > par.right + 0.5 || r.left < par.left - 0.5) errs.push('svg wider than its parent'); }
      } else {
        const pages = [...document.querySelectorAll('.page')];
        for (const pg of pages) {
          const pn = 1 + pages.indexOf(pg); const pr = R(pg);
          if (pg.dataset.kind === 'cover') continue;
          if (pg.scrollHeight > pg.clientHeight + 1) errs.push('page content overflows (page ' + pn + ' ' + pg.dataset.kind + '): ' + (pg.scrollHeight - pg.clientHeight) + 'px');
          const kids = [...pg.children].filter(c => !c.classList.contains('wm'));
          for (let i = 1; i < kids.length; i++) if (R(kids[i]).top < R(kids[i - 1]).bottom - 0.5) errs.push('overlap between blocks on page ' + pn + ': ' + name(kids[i - 1]) + ' | ' + name(kids[i]));
          const f = pg.querySelector('.foot'); if (f && R(f).bottom > pr.bottom - 0.3 * 96 + 2) errs.push('footer too low on page ' + pn);
          for (const e of pg.querySelectorAll('td, th, li, p, .refcell, .ins, .ty, .tag, .ke .kt, .rr .tp')) { if (e.scrollWidth > e.clientWidth + 1 || e.scrollHeight > e.clientHeight + 2) errs.push('text clipped in ' + name(e) + ' on page ' + pn); }
          for (const c of pg.querySelectorAll('.cd')) {
            const cr = R(c), sv = c.querySelector('svg'), sr = R(sv);
            if (c.scrollHeight > c.clientHeight + 1 || c.scrollWidth > c.clientWidth + 1) errs.push('card ' + c.dataset.n + ' content overflows its card');
            if (sr.left < cr.left + 8 || sr.right > cr.right - 8) errs.push('card ' + c.dataset.n + ' notation too close to the card edge');
            for (const k of c.querySelectorAll('.num,.ty,.lvb,.ins,.opts')) {
              const kr = R(k); if (kr.left < cr.left + 3 || kr.right > cr.right - 3 || kr.top < cr.top + 3 || kr.bottom > cr.bottom - 3) errs.push('card ' + c.dataset.n + ': ' + name(k) + ' within 3px of the cut line');
              if (!k.matches('.ins,.opts')) { const g1 = gap(kr, sr); if (g1 < MINPX) errs.push('card ' + c.dataset.n + ': ' + name(k) + ' only ' + g1.toFixed(1) + 'px from the notation box'); }
            }
            const hs = [...c.querySelectorAll('.num,.ty,.lvb')]; for (let i = 0; i < hs.length; i++) for (let k = i + 1; k < hs.length; k++) { const g3 = gap(R(hs[i]), R(hs[k])); if (g3 < MINPX) errs.push('card ' + c.dataset.n + ': header items only ' + g3.toFixed(1) + 'px apart'); }
            const ins = c.querySelector('.ins'), opts = c.querySelector('.opts'); if (opts && gap(R(sv), R(opts)) < MINPX) errs.push('card ' + c.dataset.n + ': options too close to the staff');
            if (R(ins).bottom > sr.top + 0.5) errs.push('card ' + c.dataset.n + ': instruction overlaps the staff box');
          }
          const grid = pg.querySelector('.grid'); if (grid) { const cs = [...grid.querySelectorAll('.cd')]; if (cs.length !== 4) errs.push('card page ' + pn + ' has ' + cs.length + ' cards'); const w0 = R(cs[0]).width, h0 = R(cs[0]).height; for (const c of cs) if (Math.abs(R(c).width - w0) > 1 || Math.abs(R(c).height - h0) > 1) errs.push('cards differ in size on page ' + pn); }
          for (const s of pg.querySelectorAll('.ke svg, .exb svg')) { const r = R(s); if (r.left < pr.left + 0.45 * 96 || r.right > pr.right - 0.45 * 96) errs.push('notation outside the page margins on page ' + pn); }
          for (const k of pg.querySelectorAll('.ke')) { const sv = k.querySelector('svg'), kt = k.querySelector('.kt'), an = k.querySelector('.ans'); if (gap(R(sv), R(kt)) < MINPX || gap(R(sv), R(an)) < 2) errs.push('key entry ' + k.dataset.n + ': label too close to the notation'); if (k.scrollWidth > k.clientWidth + 1) errs.push('key entry ' + k.dataset.n + ' too wide'); }
          if (pg.dataset.kind === 'key') { const ks = pg.querySelector('.keys'); if (ks && ks.scrollHeight > ks.clientHeight + 1) errs.push('key grid overflows on page ' + pn); }
        }
      }
      return errs;
    }, j.mode);
    await page.close();
  }
  await browser.close(); console.log(JSON.stringify(out));
})().catch(e => { console.error(e); process.exit(1); });
