
const { chromium } = require('playwright'); const url = require('url');
(async () => { const f = process.argv[2]; const b = await chromium.launch();
 const p = await (await b.newContext({viewport:{width:900,height:1200}})).newPage();
 await p.goto(url.pathToFileURL(f).href, {waitUntil:'load'}); await p.evaluate(() => document.fonts.ready);
 const out = await p.evaluate(() => { const res = []; const pages = [...document.querySelectorAll('.page')];
  pages.forEach((pg, i) => { const r = pg.getBoundingClientRect(); let worstB = 0, worstR = 0, worstL = 99999, worstT = 99999;
   pg.querySelectorAll('*').forEach(e => { if (e.closest('.wm') || e.closest('.sqwrap')) return; if (e.closest('svg') && !e.matches('svg')) return;
     const q = e.getBoundingClientRect(); if (!q.width || !q.height) return;
     worstB = Math.max(worstB, q.bottom - r.top); worstR = Math.max(worstR, q.right - r.left); worstL = Math.min(worstL, q.left - r.left); worstT = Math.min(worstT, q.top - r.top); });
   const foot = pg.querySelector('.foot'); const fb = foot ? foot.getBoundingClientRect().bottom - r.top : 0;
   const kids = [...pg.children].filter(c => !c.classList.contains('wm') && c.getBoundingClientRect().height);
   let ov = 0; for (let k = 1; k < kids.length; k++) if (kids[k].getBoundingClientRect().top < kids[k-1].getBoundingClientRect().bottom - 0.5) ov++;
   let clipTxt = 0; pg.querySelectorAll('.ch, .qt, .tt, .ti, td, th, li, p').forEach(e => { if (e.scrollWidth > e.clientWidth + 1) clipTxt++; });
   let wide = 0; pg.querySelectorAll('svg.ns, svg.ex').forEach(s => { const q = s.getBoundingClientRect(); if (q.right > r.right - 0.45*96 || q.left < r.left + 0.45*96) wide++; });
   res.push({i: i + 1, h: r.height, w: r.width, worstB, worstR, worstL, worstT, fb, sh: pg.scrollHeight, ch: pg.clientHeight, sw: pg.scrollWidth, cw: pg.clientWidth, cover: pg.classList.contains('pcover'), ov, clipTxt, wide}); });
  return res; });
 console.log(JSON.stringify(out)); await b.close(); })();
