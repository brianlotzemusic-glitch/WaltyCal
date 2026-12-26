
const { chromium } = require('playwright'); const url = require('url');
(async () => { const files = JSON.parse(process.argv[2]); const b = await chromium.launch(); const out = [];
 for (const f of files) { const p = await (await b.newContext({viewport:{width:1000,height:1000}})).newPage();
  await p.goto(url.pathToFileURL(f).href, {waitUntil:'load'}); await p.evaluate(() => document.fonts.ready);
  out.push(await p.evaluate(() => { const band = document.querySelector('.band').getBoundingClientRect().top;
   const R = e => { const r = e.getBoundingClientRect(); return [r.left, r.top, r.right, r.bottom]; };
   const chk = [...document.querySelectorAll('.chk')].map(e => ({ r: R(e), edge: e.dataset.edge === '1', cls: e.className, txt: (e.textContent || '').trim().slice(0, 24),
      fs: parseFloat(getComputedStyle(e).fontSize), own: [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim()),
      anc: [...document.querySelectorAll('.chk')].findIndex(a => a !== e && a.contains(e)) }));
   const shots = [...document.querySelectorAll('.shot')].map(s => { const sr = s.getBoundingClientRect(); const im = s.querySelector('img'); const ir = im.getBoundingClientRect();
      return { sr: [sr.left, sr.top, sr.right, sr.bottom], ir: [ir.left, ir.top, ir.right, ir.bottom], nat: im.naturalHeight / im.naturalWidth, w: im.clientWidth, h: im.clientHeight }; });
   const svgs = [...document.querySelectorAll('.hero2 svg, .lcard svg')].map(s => { const sr = s.getBoundingClientRect(); const par = s.parentElement.getBoundingClientRect();
      return { r: [sr.left, sr.top, sr.right, sr.bottom], p: [par.left, par.top, par.right, par.bottom], w: parseFloat(s.dataset.w), pxu: parseFloat(s.dataset.pxu) }; });
   const mk = document.querySelector('.mock'); const mock = mk ? R(mk) : null;
   const rbn = [...document.querySelectorAll('.rbn')].map(e => ({ r: R(e), fs: parseFloat(getComputedStyle(e).fontSize), txt: e.textContent, sw: e.scrollWidth, cw: e.clientWidth }));
   const blk = document.querySelector('.blk') ? R(document.querySelector('.blk')) : null;
   const hero = document.querySelector('.hero2') ? R(document.querySelector('.hero2')) : null;
   return { band, chk, shots, svgs, mock, rbn, blk, hero, wm: document.querySelectorAll('.swm,.wm').length }; })); }
 console.log(JSON.stringify(out)); await b.close(); })();
