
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
      const A = (sel, fn, root) => [...(root || document).querySelectorAll(sel)].map(fn);
      const pageNo = el => { const pg = el.closest('.page'); return pg ? +pg.dataset.page : 0; };
      const d = {};
      d.pages = A('.page', pg => ({ n: +pg.dataset.page, kind: pg.dataset.kind, name: pg.dataset.name, wms: pg.querySelectorAll('.wm').length }));
      d.pagetext = A('.page', pg => { const c = pg.cloneNode(true); c.querySelectorAll('.wm').forEach(x => x.remove()); return c.innerText.replace(/\s+/g, ' ').trim(); });
      d.posters = A('[data-poster]', e => ({ i: +e.dataset.poster, family: e.dataset.family, page: pageNo(e), text: T(e) }));
      d.posterText = A('.page.poster', pg => ({ page: +pg.dataset.page, text: T(pg).replace(/PREVIEW/g, '') }));
      // every drawn instrument, with the parts really present in its SVG
      const cnt = (svg, sel) => svg.querySelectorAll(sel).length;
      d.insts = A('svg[data-inst]', s => {
        const g = s.querySelector('g.art'); const gr = g.getBoundingClientRect(); const vb = s.viewBox.baseVal; const ct = s.getScreenCTM();
        const sr = { left: ct.e, top: ct.f, right: ct.e + vb.width * ct.a, bottom: ct.f + vb.height * ct.d, width: vb.width * ct.a }; const scale = ct.a; const sw = +s.dataset.sw * scale;
        const parts = {};
        s.querySelectorAll('[data-part]').forEach(e => { parts[e.dataset.part] = (parts[e.dataset.part] || 0) + 1; });
        return { kind: s.dataset.inst, page: pageNo(s), fig: !!s.closest('figure'), sw, w: sr.width,
                 margin: Math.min(gr.left - sr.left, gr.top - sr.top, sr.right - gr.right, sr.bottom - gr.bottom), parts,
                 sel: {
                   string: cnt(s, '[data-part="string"]'), bow: cnt(s, '[data-part="bow"]'), scroll: cnt(s, '[data-part="scroll"]'), endpin: cnt(s, '[data-part="endpin"]'),
                   key: cnt(s, '[data-part="keys"] > circle, [data-part="keys"] > ellipse'), 'embouchure hole': cnt(s, '[data-part="embouchure hole"]'),
                   mouthpiece: cnt(s, '[data-part="mouthpiece"]'), reed: cnt(s, '[data-part="reed"]'), bell: cnt(s, '[data-part="bell"]'),
                   valve: cnt(s, '[data-part="valves"] ellipse'), slide: cnt(s, '[data-part="slide"]'), drumhead: cnt(s, '[data-part="drumhead"]'),
                   snares: cnt(s, '[data-part="snares"]'), drumstick: cnt(s, '[data-part="drumsticks"] circle'), bar: cnt(s, '[data-part="bars"] > rect'),
                   mallet: cnt(s, '[data-part="mallets"] circle') } };
      });
      d.figs = A('figure[data-fig]', e => ({ kind: e.dataset.fig, page: pageNo(e), claims: JSON.parse(e.dataset.claims), cap: T(e.querySelector('figcaption')) }));
      d.chart = A('[data-fam]', e => ({ fam: e.dataset.fam, kinds: A('svg[data-inst]', s => s.dataset.inst, e), page: pageNo(e) }));
      d.match = A('[data-match]', e => ({ k: e.dataset.match, n: +e.dataset.n, page: pageNo(e), kinds: A('svg[data-inst]', s => s.dataset.inst, e), boxes: e.querySelectorAll('.ans i').length }));
      d.cards = A('[data-card]', e => ({ k: e.dataset.card, fam: e.dataset.family, pic: +e.dataset.pic, text: T(e), kinds: A('svg[data-inst]', s => s.dataset.inst, e), page: pageNo(e) }));
      d.mats = A('[data-mat]', e => ({ fam: e.dataset.mat, txt: T(e) }));
      d.quiz = A('[data-q]', e => ({ n: +e.dataset.q, text: T(e.querySelector('.qt')), letters: A('.ch span', s => T(s), e), page: pageNo(e) }));
      d.keymatch = A('[data-keymatch]', e => ({ k: e.dataset.keymatch, letter: e.dataset.letter, cells: A('td', c => T(c), e) }));
      d.keysort = A('[data-keysort]', e => ({ fam: e.dataset.keysort, n: +e.dataset.n, cells: A('td', c => T(c), e) }));
      d.keyq = A('[data-keyq]', e => ({ n: +e.dataset.keyq, letter: e.dataset.letter, cells: A('td', c => T(c), e) }));
      d.keycount = A('[data-keycount]', e => ({ l: e.dataset.keycount, n: +e.dataset.n, txt: T(e) }));
      d.keysec = A('[data-keysec]', e => ({ fam: e.dataset.keysec, n: +e.dataset.n, cells: A('td', c => T(c), e) }));
      d.bank = A('[data-bank]', e => ({ n: +e.dataset.bank, words: A('span', s => T(s), e) }));
      d.colkey = A('[data-colkey]', e => ({ fam: e.dataset.colkey, txt: T(e) }));
      d.lineups = A('svg.lineup', s => ({ mode: s.dataset.mode, page: pageNo(s),
        secs: A('path.sec', p => ({ key: p.dataset.section, fam: p.dataset.family }), s),
        labels: A('text[data-lbl]', t => ({ k: t.dataset.lbl, text: ([...t.querySelectorAll('tspan')].map(x => x.textContent).join(' ') || t.textContent).replace(/\s+/g, ' ').trim() }), s), blanks: s.querySelectorAll('[data-blank]').length, scale: s.getBoundingClientRect().width / 720,
        blankd: A('[data-blank]', b => ({ key: b.dataset.blank, d: b.getAttribute('d'), sw: +b.getAttribute('stroke-width') }), s),
        secd: A('path.sec', p => ({ key: p.dataset.section, d: p.getAttribute('d') }), s) }));
      d.refs = A('[data-ref]', e => ({ page: pageNo(e), kind: e.dataset.ref, n: +e.dataset.n, kind2: e.dataset.ref2 || '', n2: +(e.dataset.n2 || 0), txt: T(e) }));
      d.foots = A('.page', pg => T(pg.querySelector('.foot')));
      // dots of the coloring-page leaders must sit on the part they name
      d.dots = A('circle[data-dot]', c => {
        const sv = c.closest('svg.scene'); const [kind, part] = c.dataset.target.split(':'); const cr = c.getBoundingClientRect();
        const cx = cr.left + cr.width / 2, cy = cr.top + cr.height / 2;
        const ins = [...sv.querySelectorAll('svg[data-inst]')].find(s => s.dataset.inst === kind);
        let hit = false, exists = false;
        if (ins) ins.querySelectorAll('[data-part="' + part + '"]').forEach(e => { exists = true; const r = e.getBoundingClientRect(); if (cx >= r.left - 5 && cx <= r.right + 5 && cy >= r.top - 5 && cy <= r.bottom + 5) hit = true; });
        return { label: c.dataset.dot, target: c.dataset.target, page: pageNo(c), exists, hit };
      });
      // leaders: segments, dots, and any other labelled part a leader passes through
      d.scenes = A('svg.scene', sv => {
        const dots = A('circle[data-dot]', c => ({ label: c.dataset.dot, target: c.dataset.target, x: +c.getAttribute('cx'), y: +c.getAttribute('cy') }), sv);
        const allParts = new Set(); sv.querySelectorAll('svg[data-inst]').forEach(z => z.querySelectorAll('[data-part]').forEach(g => { if (g.dataset.part !== 'body') allParts.add(z.dataset.inst + ':' + g.dataset.part); }));
        const leaders = A('path[data-leader]', (p, i) => {
          const m = p.getAttribute('d').match(/-?[0-9.]+/g).map(Number);
          const own = dots[i].target;
          const ctm = p.getScreenCTM(), L = p.getTotalLength(), through = new Set();
          // a part that holds the leader's own dot (the neck under the strings, the shell under the lugs) is the part being named: not unrelated
          const dsp = new DOMPoint(dots[i].x, dots[i].y).matrixTransform(ctm), holds = new Set();
          sv.querySelectorAll('svg[data-inst] [data-part]').forEach(g => {
            [g, ...g.querySelectorAll('path,rect,circle,ellipse,line,polygon')].filter(e => e.isPointInStroke).forEach(e => {
              const lp = dsp.matrixTransform(e.getScreenCTM().inverse());
              if (e.isPointInStroke(lp) || (e.getAttribute('fill') !== 'none' && e.isPointInFill(lp))) holds.add(g.closest('svg[data-inst]').dataset.inst + ':' + g.dataset.part);
            });
          });
          for (let t = 0; t <= L - 4; t += 2) {
            const q = p.getPointAtLength(t), sp = new DOMPoint(q.x, q.y).matrixTransform(ctm);
            for (const tt of allParts) {
              if (tt === own || holds.has(tt)) continue;
              const [kind, part] = tt.split(':');
              const ins = [...sv.querySelectorAll('svg[data-inst]')].find(z => z.dataset.inst === kind); if (!ins) continue;
              ins.querySelectorAll('[data-part="' + part + '"]').forEach(g => {
                [g, ...g.querySelectorAll('path,rect,circle,ellipse,line,polygon')].filter(e => e.isPointInStroke).forEach(e => {
                  const lp = sp.matrixTransform(e.getScreenCTM().inverse());
                  if (e.isPointInStroke(lp) || (e.getAttribute('fill') !== 'none' && e.isPointInFill(lp))) through.add(tt);
                });
              });
            }
          }
          return { label: p.dataset.leader, x1: m[0], y1: m[1], x2: m[2], y2: m[3], through: [...through] };
        }, sv);
        return { page: pageNo(sv), dots, leaders };
      });
      // ---- layout
      const res = [];
      d.gaps = [];
      const GEOM = 'path,line,rect,circle,ellipse,polygon,polyline';
      document.querySelectorAll('.page').forEach((pg, i) => {
        const n = i + 1, pr = pg.getBoundingClientRect();
        const ft = pg.querySelector('.foot');
        const ftop = ft ? ft.getBoundingClientRect().top : pr.bottom;
        if (pg.scrollHeight > pg.clientHeight + 1) res.push(`page ${n}: content overflows the page`);
        let low = 0; const boxes = [];
        pg.querySelectorAll('.blk, .rl, .top, .name, .how, .doc p, .doc li, .doc table, .doc h2, .ck, .tk, .rc, .ctitle, .cband, .store').forEach(el => {
          if (ft && ft.contains(el)) return;
          const r = el.getBoundingClientRect();
          if (r.height === 0) return;
          low = Math.max(low, r.bottom);
          if (r.bottom > ftop - 9) res.push(`page ${n}: ${el.tagName}.${el.className} bottom ${(r.bottom - ftop).toFixed(1)}px vs footer rule (needs <= -9)`);
          if (r.right > pr.right - 0.35 * 96 + 0.5 || r.left < pr.left + 0.35 * 96 - 0.5) res.push(`page ${n}: ${el.tagName}.${el.className} too close to the page edge`);
          if (el.matches('.blk')) boxes.push([el, r]);
        });
        for (let a = 0; a < boxes.length; a++) for (let c = a + 1; c < boxes.length; c++) {
          const A_ = boxes[a][1], C = boxes[c][1];
          if (boxes[a][0].contains(boxes[c][0]) || boxes[c][0].contains(boxes[a][0])) continue;
          const gx = Math.max(A_.left, C.left) - Math.min(A_.right, C.right);
          const gy = Math.max(A_.top, C.top) - Math.min(A_.bottom, C.bottom);
          if (gx < 3 && gy < 3) res.push(`page ${n}: ${boxes[a][0].className} and ${boxes[c][0].className} touch or overlap`);
        }
        d.gaps.push(Math.round(ftop - low));
        // text clipped inside its box
        pg.querySelectorAll('.ck, .tk, .box, td, .rc, .say, .do, .how, .pt, .psub, .prem, .pk, .tx, .qt, .cn, .cw, .ln2, .mh, .md, .ins, .plist, .pln').forEach(el => {
          if (getComputedStyle(el).display === 'inline') return;
          const cs = getComputedStyle(el); const tol = /Oswald/.test(cs.fontFamily) ? 0.32 * parseFloat(cs.fontSize) : 2;
          if (el.scrollHeight > el.clientHeight + tol || el.scrollWidth > el.clientWidth + 2) res.push(`page ${n}: text clipped in ${el.tagName}.${el.className} ${el.innerText.slice(0, 30)}`);
        });
        // text must keep >= 5px from the border of the frame that holds it
        pg.querySelectorAll('.mc, .cd, .qq, .mt, .fr, .lc, .ck2, .prem, .leg .lc, .md').forEach(el => {
          const er = el.getBoundingClientRect(); const bw = parseFloat(getComputedStyle(el).borderLeftWidth) || 0;
          const w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT); let nd;
          while ((nd = w.nextNode())) {
            if (!nd.textContent.trim()) continue;
            const rg = document.createRange(); rg.selectNodeContents(nd);
            for (const rc of rg.getClientRects()) {
              if (rc.width === 0) continue;
              const m = Math.min(rc.left - er.left, er.right - rc.right, rc.top - er.top, er.bottom - rc.bottom);
              if (m < 4 + bw) res.push(`page ${n}: text touches the frame of ${el.className} ("${nd.textContent.trim().slice(0, 24)}" margin ${m.toFixed(1)}px)`);
            }
          }
        });
        // one-word last lines
        pg.querySelectorAll('p, li, .ins, .psub, .prem, .qt').forEach(el => {
          const walker = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
          const lines = {}; let node;
          while ((node = walker.nextNode())) {
            const re = /\S+/g; let m;
            while ((m = re.exec(node.textContent))) {
              const rg = document.createRange(); rg.setStart(node, m.index); rg.setEnd(node, m.index + m[0].length);
              const rc = rg.getClientRects()[0]; if (!rc) continue;
              const k = Math.round((rc.top + rc.bottom) / 8); (lines[k] = lines[k] || []).push(m[0]);
            }
          }
          const ks = Object.keys(lines).map(Number).sort((a, b) => a - b);
          if (ks.length > 2 && lines[ks[ks.length - 1]].length === 1)
            res.push(`page ${n}: one-word last line "${lines[ks[ks.length - 1]][0]}" in ${el.tagName}.${el.className}`);
        });
        pg.querySelectorAll('.pt, .psub, .prem, .pk, .plist, .pln').forEach(el => {
          const range = document.createRange(); range.selectNodeContents(el);
          for (const rc of range.getClientRects()) if (rc.left < pr.left + 0.35 * 96 || rc.right > pr.right - 0.35 * 96) res.push(`page ${n}: poster text reaches the page edge in ${el.className}`);
        });
        // text inside SVG drawings must not sit on a line
        pg.querySelectorAll('svg').forEach(sv => {
          const els = [...sv.querySelectorAll(GEOM)].filter(e => { const cs = getComputedStyle(e); return cs.stroke !== 'none' && parseFloat(cs.strokeWidth) > 0 && !e.closest('text'); });
          sv.querySelectorAll('text').forEach(t => {
            const r = t.getBoundingClientRect(); if (r.width === 0) return;
            const pts = [];
            for (let x = r.left - 2; x <= r.right + 2; x += 3) for (let y = r.top - 2; y <= r.bottom + 2; y += 3) pts.push([x, y]);
            let bad = null;
            for (const e of els) {
              const ctm = e.getScreenCTM(); if (!ctm) continue;
              const inv = ctm.inverse();
              for (const [x, y] of pts) {
                const q = new DOMPoint(x, y).matrixTransform(inv);
                if (e.isPointInStroke(q)) { bad = e; break; }
              }
              if (bad) break;
            }
            if (bad) res.push(`page ${n}: text "${t.textContent.trim().slice(0, 24)}" sits on a line (${bad.tagName} ${bad.getAttribute('data-leader') || bad.getAttribute('data-section') || bad.getAttribute('data-part') || ''})`);
          });
        });
      });
      d.layout = res;
      return d;
    });
    await p.close();
  }
  await b.close();
  console.log(JSON.stringify(out));
})().catch(e => { console.error(e); process.exit(1); });
