
const { chromium } = require('playwright');
const url = require('url');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1000, height: 1056 } });
  await p.goto(url.pathToFileURL(process.argv[2]).href, { waitUntil: 'load' });
  await p.evaluate(() => document.fonts.ready);
  const res = await p.evaluate(() => {
    const out = [];
    const pages = [...document.querySelectorAll('.page')];
    const sizes = [128, 112, 98, 86, 76, 66];
    const th = -38 * Math.PI / 180;
    pages.forEach((pg, i) => {
      const pr = pg.getBoundingClientRect();
      const abs = [...pg.querySelectorAll('.ab')].map(e => e.getBoundingClientRect()).filter(r => r.width > 0 && r.height > 0);
      let best = null;
      for (const size of sizes) {
        const t = document.createElement('div');
        t.className = 'wm'; t.textContent = 'PREVIEW'; t.style.fontSize = size + 'pt'; t.style.visibility = 'hidden';
        pg.appendChild(t);
        const w = t.offsetWidth, h = t.offsetHeight * 0.74;
        pg.removeChild(t);
        for (let yy = 24; yy <= 68; yy += 3) for (let xx = 32; xx <= 68; xx += 3) {
          const cx = pr.left + pr.width * xx / 100, cy = pr.top + pr.height * yy / 100;
          let ov = 0;
          for (const r of abs) {
            let hit = false;
            for (let a = 0; a <= 4 && !hit; a++) for (let c = 0; c <= 2 && !hit; c++) {
              const px = r.left + r.width * a / 4, py = r.top + r.height * c / 2;
              const dx = px - cx, dy = py - cy;
              const lx = dx * Math.cos(-th) - dy * Math.sin(-th), ly = dx * Math.sin(-th) + dy * Math.cos(-th);
              if (Math.abs(lx) < w / 2 + 8 && Math.abs(ly) < h / 2 + 8) hit = true;
            }
            if (hit) ov++;
          }
          const dist = Math.hypot(xx - 50, yy - 50);
          if (!best || ov < best.ov || (ov === best.ov && size === best.size && dist < best.dist)) best = { xx, yy, size, ov, dist };
        }
        if (best && best.ov === 0) break;
        if (size === sizes[sizes.length - 1]) break;
      }
      out.push([best.xx, best.yy, best.size, best.ov]);
    });
    return out;
  });
  console.log(JSON.stringify(res));
  await b.close();
})().catch(e => { console.error(e); process.exit(1); });
