
const { chromium } = require('playwright');
const url = require('url');
(async () => {
  const b = await chromium.launch();
  const out = {};
  for (const f of process.argv.slice(2)) {
    const p = await b.newPage({ viewport: { width: 816, height: 1056 } });
    await p.goto(url.pathToFileURL(f).href, { waitUntil: 'load' });
    await p.evaluate(() => document.fonts.ready);
    out[f.split('/').pop()] = await p.evaluate(() => {
      const T = el => el ? el.innerText.replace(/\s+/g, ' ').trim() : '';
      const A = (sel, fn) => [...document.querySelectorAll(sel)].map(fn);
      const pageNo = el => { const pg = el.closest('.page'); return pg ? +pg.dataset.page : 0; };
      const d = {};
      d.pages = A('.page', pg => ({ n: +pg.dataset.page, kind: pg.dataset.kind, name: pg.dataset.name, wms: pg.querySelectorAll('.wm').length }));
      d.posters = A('[data-composer]', e => {
        const pg = e.closest('.page');
        const track = e.querySelector('.trk'); const lb = e.querySelector('.lb');
        const tr = track.getBoundingClientRect(); const lr = lb.getBoundingClientRect();
        return { n: +pg.dataset.page, key: e.dataset.composer, text: T(e), first: T(e.querySelector('.first')), last: T(e.querySelector('.last')),
          born: +e.querySelector('.yrs').dataset.born, died: +e.querySelector('.yrs').dataset.died, yrs: T(e.querySelector('.yrs')),
          chips: A2(e.querySelectorAll('.chip'), T), facts: A2(e.querySelectorAll('[data-fact]'), T), works: A2(e.querySelectorAll('.works li'), T), listen: T(e.querySelector('.listen p')),
          eras: A2(e.querySelectorAll('.es'), x => ({ era: x.dataset.era, on: x.classList.contains('on'), txt: T(x) })),
          lb: { b: +lb.dataset.b, d: +lb.dataset.d, left: (lr.left - tr.left) / tr.width, width: lr.width / tr.width, ax0: +track.dataset.ax0, ax1: +track.dataset.ax1 },
          ticks: A2(e.querySelectorAll('.tk'), x => ({ t: +T(x), x: (x.getBoundingClientRect().left + x.getBoundingClientRect().width / 2 - tr.left) / tr.width })) };
      });
      function A2(l, fn) { return [...l].map(fn); }
      const pl = document.querySelector('.plot');
      if (pl) { const pr = pl.getBoundingClientRect();
        d.tl = { ax0: +pl.dataset.ax0, ax1: +pl.dataset.ax1, rows: A('[data-row]', r => { const bar = r.querySelector('.bar'); const br = bar.getBoundingClientRect();
          return { key: r.dataset.row, b: +bar.dataset.b, d: +bar.dataset.d, left: (br.left - pr.left) / pr.width, width: br.width / pr.width, top: r.getBoundingClientRect().top, name: T(r.querySelector('.nm')), yl: T(r.querySelector('.yl')) }; }),
          gl: (() => { const g = document.querySelector('.gl').getBoundingClientRect(); return (g.left - pr.left) / pr.width; })(),
          alive: A('[data-alive]', e => ({ y: +e.dataset.alive, names: e.dataset.names, txt: T(e) }))[0],
          axis: A('.axis span', s => ({ t: +T(s), x: (s.getBoundingClientRect().left + s.getBoundingClientRect().width / 2 - pr.left) / pr.width })) }; }
      d.refrows = A('[data-refrow]', e => ({ k: e.dataset.refrow, born: +e.dataset.born, died: +e.dataset.died, cells: A2(e.querySelectorAll('td'), T), page: pageNo(e) }));
      d.qs = A('[data-qn]', e => ({ n: +e.dataset.qn, type: e.dataset.qtype, text: T(e.querySelector('.qh span:nth-child(2)')), page: pageNo(e),
        opts: A2(e.querySelectorAll('[data-opt]'), o => ({ l: o.dataset.opt, val: o.dataset.val, txt: T(o).replace(/^[A-D]\s*/, '') })),
        items: A2(e.querySelectorAll('[data-item]'), o => ({ k: o.dataset.item, blanks: o.querySelectorAll('.bk').length })),
        letters: A2(e.querySelectorAll('[data-letter]'), o => ({ l: o.dataset.letter, val: o.dataset.val })), pts: T(e.querySelector('.pt1')) }));
      d.keys = A('[data-keyq]', e => ({ n: +e.dataset.keyq, answer: e.dataset.answer || '', seq: e.dataset.seq || '', page: pageNo(e),
        items: A2(e.querySelectorAll('[data-keyitem]'), o => ({ k: o.dataset.keyitem, a: o.dataset.answer })), txt: T(e) }));
      d.refs = A('[data-ref]', e => ({ page: pageNo(e), kind: e.dataset.ref, n: +e.dataset.n, kind2: e.dataset.ref2 || '', n2: +(e.dataset.n2 || 0), txt: T(e) }));
      d.pagetext = A('.page', pg => { const c = pg.cloneNode(true); c.querySelectorAll('.foot,.wm').forEach(x => x.remove()); return c.innerText.replace(/\s+/g, ' ').trim(); });
      const res = []; d.gaps = [];
      document.querySelectorAll('.page').forEach((pg, i) => {
        const n = i + 1, pr = pg.getBoundingClientRect();
        const ft = pg.querySelector('.foot');
        const ftop = ft ? ft.getBoundingClientRect().top : pr.bottom;
        if (pg.scrollHeight > pg.clientHeight + 1) res.push(`page ${n}: content overflows the page`);
        let low = 0; const boxes = [];
        pg.querySelectorAll('.blk, .doc p, .doc li, .doc h2').forEach(el => {
          if (ft && ft.contains(el)) return;
          const r = el.getBoundingClientRect();
          if (r.height === 0) return;
          low = Math.max(low, r.bottom);
          if (r.bottom > ftop - 9) res.push(`page ${n}: ${el.tagName}.${el.className} bottom ${(r.bottom - ftop).toFixed(1)}px vs footer rule (needs <= -9)`);
          if (r.right > pr.right - 0.35 * 96 + 0.5 || r.left < pr.left + 0.35 * 96 - 0.5) res.push(`page ${n}: ${el.tagName}.${el.className} too close to the page edge`);
          if (el.matches('.blk')) boxes.push([el, r]);
        });
        for (let a = 0; a < boxes.length; a++) for (let c = a + 1; c < boxes.length; c++) {
          const A1 = boxes[a][1], C1 = boxes[c][1];
          if (boxes[a][0].contains(boxes[c][0]) || boxes[c][0].contains(boxes[a][0])) continue;
          if (pg.classList.contains('doc') ) continue;
          const gx = Math.max(A1.left, C1.left) - Math.min(A1.right, C1.right);
          const gy = Math.max(A1.top, C1.top) - Math.min(A1.bottom, C1.bottom);
          if (gx < 0 && gy < -1 && !(boxes[a][0].closest('.plot') && boxes[c][0].closest('.plot'))) res.push(`page ${n}: ${boxes[a][0].className} and ${boxes[c][0].className} overlap`);
        }
        d.gaps.push(Math.round(ftop - low));
        pg.querySelectorAll('.last, .first, .yrs, .chip, .fact p, .works li, .listen p, .es, .cchip b, .ctitle .b, .ctitle .a, .nm, .yl, .lt, .tk, td, th, .q .op, .q .it, .kq p, .tag .lv').forEach(el => {
          if (el.scrollWidth > el.clientWidth + 2 && getComputedStyle(el).display !== 'inline') res.push(`page ${n}: text clipped horizontally in ${el.tagName}.${el.className} ${el.innerText.slice(0, 30)}`);
          const range = document.createRange(); range.selectNodeContents(el);
          for (const rc of range.getClientRects()) if (rc.left < pr.left + 0.35 * 96 || rc.right > pr.right - 0.35 * 96) { res.push(`page ${n}: text reaches the page edge in ${el.className}`); break; }
        });
        pg.querySelectorAll('.fact, .works, .listen, .es, .chip, .cchip').forEach(el => {
          if (el.scrollHeight > el.clientHeight + 2) res.push(`page ${n}: text clipped vertically in ${el.className}`);
        });
        pg.querySelectorAll('.trk .lt, .tlp .yl').forEach(el => {
          const r = el.getBoundingClientRect(); const par = el.parentElement.getBoundingClientRect();
          if (r.left < par.left - 1 || r.right > par.right + 1) res.push(`page ${n}: year label outside its track (${el.innerText})`);
        });
        // tick labels and year labels must not run into the bar of the same row
        pg.querySelectorAll('.tlp .row').forEach(row => {
          const bar = row.querySelector('.bar').getBoundingClientRect(), yl = row.querySelector('.yl').getBoundingClientRect();
          if (!(yl.right <= bar.left - 3 || yl.left >= bar.right + 3)) res.push(`page ${n}: year label touches its bar (${row.dataset.row})`);
        });
        pg.querySelectorAll('.trk').forEach(trk => {
          const lt = trk.querySelector('.lt').getBoundingClientRect(), lb = trk.querySelector('.lb').getBoundingClientRect();
          if (lt.bottom > lb.top - 1) res.push(`page ${n}: years label touches the lifespan bar`);
        });
      });
      d.layout = res;
      // cover square geometry (only present in cover.html)
      const cov = document.querySelector('[data-cover]');
      if (cov) {
        const ribs = A('[data-rib]', r => r.getBoundingClientRect());
        const title = document.querySelector('[data-title]').getBoundingClientRect();
        const panel = document.querySelector('.panel2').getBoundingClientRect();
        const shot = document.querySelector('.panel2 .shot').getBoundingClientRect();
        const chips = document.querySelector('.chipg').getBoundingClientRect();
        d.cover = { ribBottom: Math.max(...ribs.map(r => r.bottom)), titleTop: title.top, ribTops: ribs.map(r => r.top), panel: [panel.top, panel.bottom], shot: [shot.top, shot.bottom, shot.left, shot.right], chips: [chips.left, chips.right, chips.top, chips.bottom] };
      }
      return d;
    });
    await p.close();
  }
  await b.close();
  console.log(JSON.stringify(out));
})().catch(e => { console.error(e); process.exit(1); });
