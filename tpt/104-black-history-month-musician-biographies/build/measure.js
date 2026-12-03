
const { chromium } = require('playwright'); const url = require('url');
(async () => {
  const [, , file, mode] = process.argv;
  const b = await chromium.launch(); const pg = await b.newPage({ viewport: { width: mode === 'sq' ? 1000 : 816, height: mode === 'sq' ? 1000 : 1056 } });
  await pg.goto(url.pathToFileURL(file).href, { waitUntil: 'load' }); await pg.evaluate(() => document.fonts.ready);
  const errs = await pg.evaluate((mode) => {
    const e = [];
    if (mode === 'pages') {
      document.querySelectorAll('.page').forEach((p, i) => {
        const pr = p.getBoundingClientRect(); const foot = p.querySelector('.foot'); const ft = foot ? foot.getBoundingClientRect().top : pr.bottom - 36;
        if (p.scrollHeight > p.clientHeight + 1) e.push(`page ${i + 1}: content taller than the page`);
        for (const c of p.children) {
          if (c === foot || c.classList.contains('wm')) continue;
          const r = c.getBoundingClientRect();
          if (r.bottom > ft - 3) e.push(`page ${i + 1}: .${c.className || c.tagName} bottom ${r.bottom.toFixed(0)} is past the footer rule ${ft.toFixed(0)}`);
          if (r.right > pr.right - 0.35 * 96 + 1 || r.left < pr.left + 0.35 * 96 - 1) { if (!c.querySelector('svg.tlsvg') && !/page doc/.test(p.className) ) e.push(`page ${i + 1}: .${c.className || c.tagName} is within 0.35in of the side edge`); }
        }
        p.querySelectorAll('*').forEach(el => {
          if (el.closest('.wm')) return;
          const r = el.getBoundingClientRect(); if (r.width === 0) return;
          if (r.right > pr.right - 0.35 * 96 + 2 || r.left < pr.left + 0.35 * 96 - 2) e.push(`page ${i + 1}: <${el.tagName.toLowerCase()}.${(el.className && el.className.baseVal === undefined) ? el.className : ''}> leaves the 0.35in margin`);
          if (el.scrollWidth > el.clientWidth + 1 && getComputedStyle(el).display !== 'inline' && el.tagName !== 'svg' && !(el instanceof SVGElement)) e.push(`page ${i + 1}: <${el.tagName.toLowerCase()}> text wider than its box`);
        });
        // text that wraps over a sibling: question numbers, ribbon rows are flex; check overlaps among direct children
        const kids = [...p.children].filter(c => c !== foot && !c.classList.contains('wm'));
        for (let a = 0; a < kids.length; a++) for (let c = a + 1; c < kids.length; c++) {
          const ra = kids[a].getBoundingClientRect(), rc = kids[c].getBoundingClientRect();
          if (ra.bottom > rc.top + 1 && rc.bottom > ra.top + 1 && ra.height > 0 && rc.height > 0) e.push(`page ${i + 1}: blocks ${a} and ${c} overlap`);
        }
      });
    } else {
      document.querySelectorAll('.chk').forEach(el => {
        const r = el.getBoundingClientRect(); const nm = el.dataset.name || el.className;
        const full = nm === 'block';
        if (!full && (r.left < 24 || r.top < 24 || r.right > 976 || r.bottom > 976)) e.push(`${nm}: within 24px of the image edge (${r.left.toFixed(0)},${r.top.toFixed(0)},${r.right.toFixed(0)},${r.bottom.toFixed(0)})`);
      });
      document.querySelectorAll('[data-nowrap]').forEach(el => { const r = el.getBoundingClientRect(); if (el.scrollWidth > el.clientWidth + 1 || r.left < 24 || r.right > 976) e.push(`title wider than the square: ${r.left.toFixed(0)}..${r.right.toFixed(0)}`); });
      const sq = document.querySelector('.sq'); if (sq.scrollHeight > sq.clientHeight + 1) e.push('square content overflows');
      const band = document.querySelector('.band'); const bt = band ? band.getBoundingClientRect().top : 1000;
      document.querySelectorAll('.sq > *').forEach(c => { if (c === band) return; const r = c.getBoundingClientRect(); if (r.bottom > bt - 8 && !c.classList.contains('store')) e.push(`.${c.className || c.tagName} runs into the band (bottom ${r.bottom.toFixed(0)}, band ${bt.toFixed(0)})`); });
      const nodes = [...document.querySelectorAll('.cov .nm, .cov .chk[data-name=mock], .cov .rib')];
      const mock = document.querySelector('[data-name=mock]'); const names = document.querySelectorAll('.cov .nm');
      if (mock) { const rm = mock.getBoundingClientRect(); names.forEach(n => { const rn = n.querySelector('span').getBoundingClientRect(); if (rn.right > rm.left - 8 && rn.bottom > rm.top && rn.top < rm.bottom) e.push('page mock-up covers a name'); }); }
    }
    return e;
  }, mode);
  console.log(JSON.stringify(errs)); await b.close();
})();
