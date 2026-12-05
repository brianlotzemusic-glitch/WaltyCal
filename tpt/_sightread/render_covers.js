// node render_covers.js jobs.json : each job {html, pdf, png?}; renders US Letter PDFs (and PNGs) with Chromium
const { chromium } = require("playwright"); const fs = require("fs");
(async () => {
  const jobs = JSON.parse(fs.readFileSync(process.argv[2])); const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 816, height: 1056 } });
  for (const j of jobs) {
    await p.goto("file://" + j.html); await p.waitForTimeout(250);
    await p.pdf({ path: j.pdf, width: "8.5in", height: "11in", printBackground: true });
    if (j.png) await p.screenshot({ path: j.png });
  }
  await b.close();
})();
