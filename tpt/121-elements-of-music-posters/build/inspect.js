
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
      const A2 = (l, fn) => [...l].map(fn);
      const pageNo = el => { const pg = el.closest('.page'); return pg ? +pg.dataset.page : 0; };
      const d = {};
      d.pages = A('.page', pg => ({ n: +pg.dataset.page, kind: pg.dataset.kind, name: pg.dataset.name, wms: pg.querySelectorAll('.wm').length, imgs: pg.querySelectorAll('img').length }));
      d.els = A('[data-el]', e => ({ n: pageNo(e), key: e.dataset.el, name: T(e.querySelector('[data-name]')), text: T(e),
        def: T(e.querySelector('.def p')), one: T(e.querySelector('.one p')), listen: T(e.querySelector('.listen p')), cap: T(e.querySelector('.dcap')),
        words: A2(e.querySelectorAll('[data-word]'), w => T(w)), svgs: e.querySelectorAll('svg').length, imgs: e.querySelectorAll('img').length,
        fams: A2(e.querySelectorAll('[data-family]'), x => x.dataset.family) }));
      d.svgs = A('svg[data-draw]', s => ({ kind: s.dataset.draw, mini: +s.dataset.mini, page: pageNo(s),
        els: [...s.querySelectorAll('*')].map(e => ({ tag: e.tagName, cls: e.getAttribute('class') || '', a: Object.fromEntries([...e.attributes].map(a => [a.name, a.value])), txt: e.tagName === 'text' ? e.textContent : '' })) }));
      d.glance = A('[data-glance]', e => ({ key: e.dataset.glance, text: T(e), minis: e.querySelectorAll('svg[data-mini="1"]').length, fam: e.querySelectorAll('.minifam span').length }));
      d.cards = A('[data-card]', e => ({ key: e.dataset.card, text: T(e) }));
      d.acts = A('[data-act]', e => ({ key: e.dataset.act, text: T(e) }));
      d.qs = A('[data-qn]', e => ({ n: +e.dataset.qn, type: e.dataset.qtype, text: T(e.querySelector('.qh span:nth-child(2)')), page: pageNo(e),
        opts: A2(e.querySelectorAll('[data-opt]'), o => ({ l: o.dataset.opt, val: o.dataset.val, txt: T(o).replace(/^[A-D]\s*/, '') })),
        items: A2(e.querySelectorAll('[data-item]'), o => ({ k: o.dataset.item, blanks: o.querySelectorAll('.bk').length, txt: T(o) })),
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
          if (pg.classList.contains('doc')) continue;
          const gx = Math.max(A1.left, C1.left) - Math.min(A1.right, C1.right);
          const gy = Math.max(A1.top, C1.top) - Math.min(A1.bottom, C1.bottom);
          if (gx < 0 && gy < -1) res.push(`page ${n}: ${boxes[a][0].className} and ${boxes[c][0].className} overlap`);
        }
        d.gaps.push(Math.round(ftop - low));
        pg.querySelectorAll('.nm, .def p, .one p, .listen p, .wd, .wd b, .wd span, .dcap, .gc p, .gc b, .cn, .cd p, .cd .cw, .lstrip, .cchip b, .ctitle .b, .ctitle .a, td, th, .q .op, .q .it, .kq p, .tag .lv, .fam .fr p, .fam .fr b').forEach(el => {
          if (el.scrollWidth > el.clientWidth + 2 && getComputedStyle(el).display !== 'inline') res.push(`page ${n}: text clipped horizontally in ${el.tagName}.${el.className} ${el.innerText.slice(0, 30)}`);
          const range = document.createRange(); range.selectNodeContents(el);
          for (const rc of range.getClientRects()) if (rc.left < pr.left + 0.35 * 96 || rc.right > pr.right - 0.35 * 96) { res.push(`page ${n}: text reaches the page edge in ${el.className}`); break; }
        });
        pg.querySelectorAll('.def, .one, .listen, .wd, .gc, .cd, .fr, .fam, .cchip').forEach(el => {
          if (el.scrollHeight > el.clientHeight + 2) res.push(`page ${n}: text clipped vertically in ${el.className}`);
        });
        pg.querySelectorAll('svg[data-draw]').forEach(sv => {
          if (sv.dataset.mini === '1') return;
          const sr = sv.getBoundingClientRect();
          const ts = [...sv.querySelectorAll('text.lab')].filter(t => t.getBoundingClientRect().width > 0);
          const rs = ts.map(t => { const r = t.getBoundingClientRect(); const ins = r.height * 0.22; return { left: r.left, right: r.right, top: r.top + ins, bottom: r.bottom - ins }; });
          ts.forEach((t, k) => {
            const r = rs[k];
            if (r.left < sr.left + 3 || r.right > sr.right - 3 || r.top < sr.top + 2 || r.bottom > sr.bottom - 2) res.push(`page ${n}: label '${t.textContent}' leaves its drawing box`);
            for (let m = k + 1; m < ts.length; m++) {
              const q = rs[m];
              if (r.left < q.right - 1 && q.left < r.right - 1 && r.top < q.bottom - 1 && q.top < r.bottom - 1) res.push(`page ${n}: labels '${t.textContent}' and '${ts[m].textContent}' overlap`);
            }
          });
        });
      });
      d.layout = res;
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
