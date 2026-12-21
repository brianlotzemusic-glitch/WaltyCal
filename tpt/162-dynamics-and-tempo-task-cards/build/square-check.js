
const { chromium } = require('playwright');
const url = require('url');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1000, height: 1000 } });
  await p.goto(url.pathToFileURL(process.argv[2]).href, { waitUntil: 'load' });
  await p.evaluate(() => document.fonts.ready);
  const kind = process.argv[3];
  const r = await p.evaluate((kind) => {
    const out = [];
    const R = e => e.getBoundingClientRect();
    const hit = (a, b, m) => !(a.right + m <= b.left || b.right + m <= a.left || a.bottom + m <= b.top || b.bottom + m <= a.top);
    const band = R(document.querySelector('.band'));
    const sel = kind === 'cover' ? '.cwrap, .hd, .sub, .store, .rib' : '.frame, .hd, .sub, .store, .lbl, .stepc .num';
    const items = [...document.querySelectorAll(sel)].map(e => [e, R(e)]);
    items.forEach(([e, r]) => {
      if (r.left < 14 && !e.matches('.cwrap') || r.right > 986 && !e.matches('.cwrap')) out.push(e.className + ' too close to a side edge');
      if (e.scrollWidth > e.clientWidth + 1 && e.matches('.hd,.sub,.lbl')) out.push('text clipped: ' + e.innerText);
      if (r.bottom > band.top - 6) out.push((e.className || e.tagName) + ' touches the bottom band');
      if (r.top < 10) out.push((e.className || e.tagName) + ' touches the top edge');
    });
    for (let i = 0; i < items.length; i++) for (let j = i + 1; j < items.length; j++) {
      if (items[i][0].contains(items[j][0]) || items[j][0].contains(items[i][0])) continue;
      if (hit(items[i][1], items[j][1], 4)) out.push('overlap or touch: ' + (items[i][0].className || items[i][0].tagName) + ' / ' + (items[j][0].className || items[j][0].tagName) + ' ' + (items[i][0].innerText || '').slice(0, 20));
    }
    if (kind === 'cover') {
      const w = R(document.querySelector('.cwrap'));
      const cards = [...document.querySelectorAll('.ccard')];
      if (cards.length !== 3) out.push('cover needs exactly three cards');
      cards.forEach((c, i) => {
        const r = R(c);
        if (r.left < w.left + 14 || r.right > w.right - 14 || r.top < w.top + 14 || r.bottom > w.bottom - 14) out.push('cover card ' + i + ' is closer than 14px to the colour block edge');
        cards.forEach((d, j) => { if (j > i && hit(r, R(d), 12)) out.push('cover cards ' + i + ' and ' + j + ' are closer than 12px'); });
        const cr = R(c);
        c.querySelectorAll('*').forEach(e => {
          if (e.closest('svg') && !e.matches('svg')) return;
          const q = e.getBoundingClientRect(); if (q.width === 0) return;
          // rotated cards: compare in the card's own frame by using offset sizes
        });
        const own = c.querySelector('.cstage').firstElementChild;
        const stg = c.querySelector('.cstage');
        if (own.scrollWidth > own.clientWidth + 1 && !own.matches('svg')) out.push('cover card text wider than its box');
        const ow = own.getBoundingClientRect(), sw = stg.getBoundingClientRect();
        const ccw = c.getBoundingClientRect();
        if (own.getBoundingClientRect().width > 292 - 32 - 8) out.push('cover card ' + i + ' art wider than the card interior');
        c.querySelectorAll('.cc').forEach(cc => { if (cc.scrollWidth > cc.clientWidth + 1) out.push('cover choice text overflows: ' + cc.innerText); const k = cc.firstElementChild; });
        const cstage = c.querySelector('.cstage'), ask = c.querySelector('.cask'), row = c.querySelector('.crow');
        if (cstage.scrollHeight > cstage.clientHeight + 1) out.push('cover card ' + i + ': art taller than its stage');
        if (ask.scrollHeight > ask.clientHeight + 1) out.push('cover card ' + i + ': question overflows');
      });
      const heads = [...document.querySelectorAll('.hd')].map(e => parseFloat(getComputedStyle(e).fontSize));
      if (Math.max(...heads) < 120) out.push('big title line is under 12% of the height');
    } else {
      document.querySelectorAll('.frame').forEach((fr, i) => {
        const im = fr.querySelector('img'), a = R(fr), c = R(im);
        const m = [c.left - a.left, c.top - a.top, a.right - c.right, a.bottom - c.bottom];
        if (Math.min(...m) < 10) out.push('frame ' + i + ': image margin inside the frame is ' + Math.min(...m).toFixed(1) + 'px on one edge (needs >= 10)');
        const nat = im.naturalWidth / im.naturalHeight, shown = c.width / c.height;
        if (!im.naturalWidth || Math.abs(nat - shown) / nat > 0.01) out.push('frame ' + i + ': image is cropped or stretched');
        if (a.left < 20 || a.right > 980) out.push('frame ' + i + ' too close to a side edge');
      });
    }
    return out;
  }, kind);
  console.log(JSON.stringify(r));
  await b.close();
})().catch(e => { console.error(e); process.exit(1); });
