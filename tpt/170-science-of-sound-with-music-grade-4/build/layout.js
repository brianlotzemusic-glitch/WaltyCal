
const { chromium } = require('playwright');
const url = require('url');
(async () => {
  const b = await chromium.launch();
  const out = [];
  for (const f of process.argv.slice(2)) {
    const p = await b.newPage({ viewport: { width: 1000, height: 1056 }, deviceScaleFactor: 1 });
    await p.goto(url.pathToFileURL(f).href, { waitUntil: 'load' });
    await p.evaluate(() => document.fonts.ready);
    const r = await p.evaluate(() => {
      const res = [];
      const BOX = '.drawbox, .two, .kvg, .box, .top, .doc table, .doc p, .doc ul, .doc ol, .trow, .sorti, .stc, .wcard, .tkt, .vstrip, .diag, .pair, .meta, .steps, table.t, .wall, .stp, .sortg';
      const FILL = '.trow, .sorti, .stc, .wcard, .tkt, .vstrip, .diag, .pair, .drawbox, .kvg, .keyh, .box, .meta, .steps, table, .ln2, .fl, .tix2, .wall, .stp, .sortg, .part2, .how, .cut, .sc2, p, ul, ol, h2';
      document.querySelectorAll('.page').forEach((pg, i) => {
        const pr = pg.getBoundingClientRect();
        const ft = pg.querySelector('.foot');
        if (pg.scrollHeight > pg.clientHeight + 1) res.push(`page ${i + 1}: content overflows the page`);
        if (!ft) return;
        const ftop = ft.getBoundingClientRect().top;
        const skip = el => ft.contains(el) || el.closest('.wm');
        pg.querySelectorAll(BOX + ', svg, img').forEach(el => {
          if (skip(el)) return;
          const r = el.getBoundingClientRect();
          if (r.height === 0) return;
          if (r.bottom > ftop - 8) res.push(`page ${i + 1}: ${el.tagName}.${el.getAttribute('class')} bottom ${(r.bottom - ftop).toFixed(1)}px vs footer rule (needs <= -8)`);
          if (r.right > pr.right - 0.35 * 96 + 0.5 || r.left < pr.left + 0.35 * 96 - 0.5) res.push(`page ${i + 1}: ${el.tagName}.${el.getAttribute('class')} too close to the page edge`);
        });
        pg.querySelectorAll('*').forEach(el => {
          if (skip(el) || el.children.length || !(el.textContent || '').trim() || el.closest('svg')) return;
          const r = el.getBoundingClientRect();
          if (r.height && r.bottom > ftop - 8) res.push(`page ${i + 1}: text "${el.textContent.trim().slice(0, 30)}" ends ${(r.bottom - ftop).toFixed(1)}px from the footer rule`);
        });
        pg.querySelectorAll('.box, .tkt, .stc, .wcard, .sorti, .trow, .drawbox, .vstrip > div').forEach(bx => {
          if (bx.scrollWidth > bx.clientWidth + 1 || bx.scrollHeight > bx.clientHeight + 1) res.push(`page ${i + 1}: content overflows a ${bx.className} box`);
          const br = bx.getBoundingClientRect();
          bx.querySelectorAll(':scope > *').forEach(ch => { const r = ch.getBoundingClientRect(); if (r.height && (r.bottom > br.bottom + 0.5 || r.right > br.right + 0.5)) res.push(`page ${i + 1}: a child spills out of a ${bx.className} box`); });
        });
        // svg drawings: nothing may touch or leave its own view box
        pg.querySelectorAll('svg').forEach(sv => {
          const vb = sv.viewBox && sv.viewBox.baseVal; if (!vb || !vb.width || vb.width <= 20) return;
          let bb; try { bb = sv.getBBox(); } catch (e) { return; }
          if (bb.x < vb.x + 1.6 || bb.y < vb.y + 1.6 || bb.x + bb.width > vb.x + vb.width - 1.6 || bb.y + bb.height > vb.y + vb.height - 1.6)
            res.push(`page ${i + 1}: a drawing touches or leaves its view box (bbox ${bb.x.toFixed(1)},${bb.y.toFixed(1)} ${bb.width.toFixed(1)}x${bb.height.toFixed(1)} in ${vb.width}x${vb.height})`);
        });
        let maxb = 0;
        pg.querySelectorAll('*').forEach(el => { if (skip(el)) return; const r = el.getBoundingClientRect(); if (r.height > 0 && r.width > 0 && ((el.children.length === 0 && ((el.textContent || '').trim() || el.matches('svg, img'))) || el.matches(FILL))) maxb = Math.max(maxb, r.bottom); });
        if (i > 0 && ftop - maxb > 105) res.push(`page ${i + 1}: blank band of ${(ftop - maxb).toFixed(0)}px above the footer (over 10% of the page)`);
        // watermark must not run over answer boxes
        pg.querySelectorAll('.wm').forEach(w => {
          const wr = w.getBoundingClientRect();
          const cx = wr.left + wr.width / 2, cy = wr.top + wr.height / 2;
          const ww = w.offsetWidth, hh = w.offsetHeight * 0.74, th = -38 * Math.PI / 180;
          let hits = 0;
          pg.querySelectorAll('.ab').forEach(e => {
            const r = e.getBoundingClientRect(); if (!r.width) return;
            let hit = false;
            for (let a = 0; a <= 4 && !hit; a++) for (let c = 0; c <= 2 && !hit; c++) {
              const dx = r.left + r.width * a / 4 - cx, dy = r.top + r.height * c / 2 - cy;
              const lx = dx * Math.cos(-th) - dy * Math.sin(-th), ly = dx * Math.sin(-th) + dy * Math.cos(-th);
              if (Math.abs(lx) < ww / 2 && Math.abs(ly) < hh / 2) hit = true;
            }
            if (hit) hits++;
          });
          if (hits) res.push(`page ${i + 1}: the PREVIEW watermark runs over ${hits} answer box(es)`);
        });
      });
      document.querySelectorAll('.sq').forEach((sq, i) => {
        const sr = sq.getBoundingClientRect();
        const band = sq.querySelector('.band');
        const btop = band.getBoundingClientRect().top;
        const shots = [];
        sq.querySelectorAll('.shot').forEach(sh => {
          const r = sh.getBoundingClientRect();
          shots.push(r);
          if (r.left < sr.left + 24 || r.right + 8 > sr.right - 24) res.push(`square ${i + 1}: a page shot is too close to the side edge`);
          if (r.bottom + 8 > btop - 8) res.push(`square ${i + 1}: a page shot shadow is within 8px of the band`);
          if (r.top < sr.top + 20) res.push(`square ${i + 1}: a page shot is too close to the top edge`);
        });
        for (let a = 0; a < shots.length; a++) for (let c = a + 1; c < shots.length; c++) if (shots[a].right + 8 + 8 > shots[c].left && shots[a].left < shots[c].left && shots[a].bottom > shots[c].top) res.push(`square ${i + 1}: page shots lack a gutter`);
        sq.querySelectorAll('.lbl, .lbl span, .pill, .sub, .hd, .tg, .gtl').forEach(el => {
          const r = el.getBoundingClientRect();
          if (r.bottom > btop - 8) res.push(`square ${i + 1}: ${el.className} "${el.textContent.trim().slice(0, 24)}" within 8px of the band`);
          if (r.left < sr.left + 24 || r.right > sr.right - 24) res.push(`square ${i + 1}: text "${el.textContent.trim().slice(0, 24)}" too close to the side edge`);
        });
        sq.querySelectorAll('img').forEach(im => { if (!im.complete || im.naturalWidth === 0) res.push(`square ${i + 1}: an image did not load`); });
        // cover: nothing may overlap anything else (hero card, page mock-up, ribbons, title, bars)
        const parts = [...sq.querySelectorAll('.herocard, .rib, .shot, .ser, .hd')].map(e => [e, e.getBoundingClientRect()]);
        if (sq.querySelector('.herocard')) {
          for (let a = 0; a < parts.length; a++) for (let c = a + 1; c < parts.length; c++) {
            const A = parts[a][1], B = parts[c][1];
            if (A.left < B.right && B.left < A.right && A.top < B.bottom && B.top < A.bottom)
              res.push(`square ${i + 1}: ${parts[a][0].className.split(' ')[0]} overlaps ${parts[c][0].className.split(' ')[0]}`);
          }
          sq.querySelectorAll('.rib').forEach(e => { const r = e.getBoundingClientRect(); if (e.scrollWidth > e.clientWidth + 1) res.push(`square ${i + 1}: a ribbon overflows`); if (r.right > sr.right - 24) res.push(`square ${i + 1}: ribbon too close to the edge`); });
          const hc = sq.querySelector('.herocard').getBoundingClientRect();
          if (hc.height < 0.6 * sr.height - 1) res.push(`square ${i + 1}: hero box is under 60% of the height`);
          const big = sq.querySelector('.hd'); if (big && parseFloat(getComputedStyle(big).fontSize) < 0.12 * sr.height) res.push(`square ${i + 1}: big title line under 12% of the height`);
        }
      });
      document.querySelectorAll('.cover').forEach(pg => {
        const pr = pg.getBoundingClientRect();
        pg.querySelectorAll('.ctitle .b, .cband, .ctitle .c, img').forEach(el => {
          const r = el.getBoundingClientRect();
          if (r.left < pr.left + 0.45 * 96 || r.right > pr.right - 0.45 * 96) res.push(`cover: ${el.className || el.tagName} too close to the side edge`);
        });
        const kids = [...pg.children].map(c => c.getBoundingClientRect());
        for (let a = 0; a < kids.length - 1; a++) if (kids[a].bottom + 8 > kids[a + 1].top) res.push('cover: blocks lack a gutter');
      });
      return res;
    });
    out.push(...r.map(x => f.split('/').pop() + ': ' + x));
    await p.close();
  }
  await b.close();
  console.log(JSON.stringify(out));
})().catch(e => { console.error(e); process.exit(1); });
