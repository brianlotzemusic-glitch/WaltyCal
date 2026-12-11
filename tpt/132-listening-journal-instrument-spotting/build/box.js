
const { chromium } = require('playwright'); const url = require('url');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto(url.pathToFileURL(process.argv[2]).href, { waitUntil: 'load' });
  await p.evaluate(() => document.fonts.ready);
  const res = await p.evaluate(() => {
    const errs = [];
    document.querySelectorAll('section.rp').forEach((s, i) => {
      const n = i + 1;
      const foot = s.querySelector('.foot').getBoundingClientRect();
      const body = s.querySelector('.body');
      if (body.scrollHeight > body.clientHeight + 0.5) errs.push('response page ' + n + ': body content taller than its area');
      const kids = [...body.children]; const last = kids[kids.length - 1].getBoundingClientRect();
      if (last.bottom > foot.top - 6) errs.push('response page ' + n + ': body ends ' + Math.round(foot.top - last.bottom) + 'px above the footer (< 6)');
      for (let k = 1; k < kids.length; k++) {
        const a = kids[k - 1].getBoundingClientRect(), c = kids[k].getBoundingClientRect();
        if (c.top < a.bottom - 0.5) errs.push('response page ' + n + ': blocks ' + k + ' and ' + (k + 1) + ' overlap');
      }
      for (const box of s.querySelectorAll('.fam, .part, .moods, .bo, .pk, .oc, .mw, td')) {
        const br = box.getBoundingClientRect();
        for (const c of box.querySelectorAll('*')) {
          const r = c.getBoundingClientRect(); if (!r.width && !r.height) continue;
          if (r.right > br.right + 0.5 || r.left < br.left - 0.5 || r.bottom > br.bottom + 0.5 || r.top < br.top - 0.5) { errs.push('response page ' + n + ': ' + (c.getAttribute('class') || c.tagName) + ' pokes out of ' + box.className); break; }
        }
        if (box.scrollWidth > box.clientWidth + 1 && box.tagName !== 'TD') errs.push('response page ' + n + ': ' + box.className + ' text wider than its box');
      }
    });
    return errs;
  });
  console.log(JSON.stringify(res)); await b.close();
})();
