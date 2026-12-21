
const { chromium } = require('playwright');
const url = require('url');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1000, height: 1000 } });
  await p.goto(url.pathToFileURL(process.argv[2]).href, { waitUntil: 'load' });
  await p.evaluate(() => document.fonts.ready);
  const r = await p.evaluate(() => {
    const out = [];
    const sel = '.hcw, .rib, .hd, .sub, .store, .arrow, .shot, .lbl';
    const isText = e => e.matches('.hd, .sub, .store, .lbl');
    const rectOf = e => { if (!isText(e)) return e.getBoundingClientRect(); const rg = document.createRange(); rg.selectNodeContents(e); return rg.getBoundingClientRect(); };
    const items = [...document.querySelectorAll(sel)].map(e => [e, rectOf(e)]);
    const band = document.querySelector('.band').getBoundingClientRect();
    const name = e => (e.getAttribute('class') || e.tagName) + ':' + (e.innerText || '').trim().slice(0, 14).replace(/\s+/g, ' ');
    items.forEach(([e, r]) => {
      if (r.left < 14 || r.right > 986) out.push(name(e) + ' too close to a side edge');
      if (r.bottom > band.top - 6) out.push(name(e) + ' touches the bottom band');
      if (e.scrollWidth > e.clientWidth + 1 && e.matches('.hd,.sub')) out.push('text clipped: ' + e.innerText);
    });
    for (let i = 0; i < items.length; i++) for (let j = i + 1; j < items.length; j++) {
      const A = items[i][1], B = items[j][1];
      if (items[i][0].contains(items[j][0]) || items[j][0].contains(items[i][0])) continue;
      if (isText(items[i][0]) && isText(items[j][0])) continue;
      const gx = Math.max(A.left, B.left) - Math.min(A.right, B.right);
      const gy = Math.max(A.top, B.top) - Math.min(A.bottom, B.bottom);
      if (gx < 8 && gy < 8) out.push('too close or overlapping: ' + name(items[i][0]) + ' / ' + name(items[j][0]));
    }
    const panel = document.querySelector('.panel');
    if (panel) {
      const pr = panel.getBoundingClientRect();
      document.querySelectorAll('.hcw, .arrow').forEach(e => { const q = e.getBoundingClientRect();
        if (q.left < pr.left + 16 || q.right > pr.right - 16 || q.top < pr.top + 16 || q.bottom > pr.bottom - 16) out.push(name(e) + ' lacks 16px padding inside the colour panel'); });
      const heads = [...document.querySelectorAll('.hd')].map(e => parseFloat(getComputedStyle(e).fontSize));
      if (Math.max(...heads) < 120) out.push('big title line is under 12% of the height');
    }
    document.querySelectorAll('.card').forEach(cd => {
      const box = cd.getBoundingClientRect();
      cd.querySelectorAll('svg, .cn, .mk, .mkr, .wh, .lab, .lvt').forEach(ch => { const s = ch.getBoundingClientRect();
        if (s.left < box.left + 5 || s.right > box.right - 5 || s.top < box.top + 3 || s.bottom > box.bottom - 3) out.push('card content too close to the card edge: ' + ch.getAttribute('class')); });
    });
    return out;
  });
  console.log(JSON.stringify(r));
  await b.close();
})().catch(e => { console.error(e); process.exit(1); });
