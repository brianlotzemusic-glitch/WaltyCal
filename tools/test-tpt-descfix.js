// Offline test (local chromium, a FAKE TpT: every request to teacherspayteachers.com is answered here, nothing leaves the machine) for the
// `fix: description` reupload directive (owner, 4 Dec 2026: "totally remove the AI line"). It runs the real reupload() from tools/tpt.js with
// `files: none` against a fake edit form (a contenteditable editor like Lexical) and a fake public page. Run: node tools/test-tpt-descfix.js
const assert = require("assert"), fs = require("fs"), os = require("os"), path = require("path"), cp = require("child_process");
process.env.TPT_LIVE_VERIFY_TRIES = "2"; process.env.TPT_LIVE_VERIFY_WAIT_MS = "100"; // the real values are 6 looks, 20 s apart
const ROOT = path.dirname(__dirname);
const { chromium } = require("playwright");
const T = require("./tpt.js");

const URL_ = "https://www.teacherspayteachers.com/Product/May-Music-Sub-Plans-K-5-10000001", ID = "10000001"; // a made-up id, never a real product
const AI_LINE = "Created with the help of digital and AI tools. Notation and answer keys are verified before release.";
const OLD_DESC = ["May Music Sub Plans K-5: eight days of no-prep lessons.", "• Day 1, Koto Day: pluck and freeze.", "Follow the Hudson Beat store for new resources every week.", AI_LINE];
const NEW_DESC = OLD_DESC.slice(0, 3);
const upload = (lines) => `# May\n\n## 1. Title\n\n\`\`\`\nMay Music Sub Plans K-5\n\`\`\`\n\n## 2. Description\n\n\`\`\`\n${lines.join("\n")}\n\`\`\`\n\n## 3. Grades\n`;
const esc = (x) => x.replace(/&/g, "&amp;").replace(/</g, "&lt;");

// A fake TpT. state.stored = the description TpT holds; state.publicShows = what the public page shows (a stale public page keeps the old text).
function fakeTpt(state) {
  return async (route) => {
    const q = route.request(), u = new URL(q.url());
    if (!/teacherspayteachers\.com$/.test(u.hostname)) { state.outside.push(`${u.href} (asked by ${q.frame().url()}, ${q.resourceType()})`); return route.abort(); }
    if (u.pathname === "/My-Products") return route.fulfill({ contentType: "text/html", body: "<html><body>My Products</body></html>" });
    if (u.pathname.startsWith("/Product/")) {
      const shown = state.publicStale ? OLD_DESC : state.stored;
      const blob = JSON.stringify({ description: shown.join("\n") }).slice(1, -1).replace(/'/g, "\\u0027");
      return route.fulfill({ contentType: "text/html; charset=utf-8", body: `<html><head><meta charset="utf-8"><meta property="og:title" content="May Music Sub Plans K-5"></head><body>
<script type="application/ld+json">{"@type":"Offer","priceCurrency":"USD","price":"3.75"}</script>
<script>window.__DATA__={"isFree":false,"previewUrl":"\\u002FPreview\\u002Fmay.pdf","pageCount":"48","blurb":"${blob}"}</script>
<div class="description">${shown.map((l) => `<p>${esc(l)}</p>`).join("")}</div><div class="related"><a href="/Product/Other-1">Other</a></div></body></html>` });
    }
    if (u.pathname === `/itemsDigital/editNext/${ID}`) {
      if (q.method() === "POST") {
        state.posts++;
        const body = new URLSearchParams(q.postData() || "");
        state.stored = (body.get("description") || "").split(/[\r\n]+/).filter(Boolean);
        return route.fulfill({ status: 303, headers: { location: "https://tpt-test.invalid/saved" }, body: "" }); // 3xx = "saved"; never a followable TpT URL
      }
      const paras = state.stored.map((l) => `<p>${esc(l)}</p>`).join("");
      return route.fulfill({ contentType: "text/html; charset=utf-8", body: `<html><head><meta charset="utf-8"></head><body>
<form id="ItemAddForm" method="post" action="/itemsDigital/editNext/${ID}">
<input id="ItemName" name="title" value="May Music Sub Plans K-5"><input id="item-price" value="3.75"><input id="item-license-price" value="3.75">
<div data-testid="description-editor-frame"><div contenteditable="true" id="ed">${paras}</div></div>
<input type="hidden" name="description" id="hid"></form>
<button type="submit" form="ItemAddForm">Submit</button>
<script>
document.getElementById("ItemAddForm").addEventListener("submit", () => { document.getElementById("hid").value = document.getElementById("ed").innerText; });
${state.stubborn ? `document.getElementById("ed").addEventListener("keydown", (e) => { if (e.key === "Backspace" || e.key === "Delete") e.preventDefault(); });` : ""}
</script></body></html>` });
    }
    return route.fulfill({ status: 204, body: "" });
  };
}

(async () => {
  const browser = await chromium.launch();
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), "descfix-")), shots = path.join(ROOT, "tpt", "_publish");
  let launches = 0, ctxState = null;
  chromium.launchPersistentContext = async () => { // reupload()'s openBrowser() gets a fresh in-memory context wired to the fake TpT
    launches++;
    const context = await browser.newContext({ viewport: { width: 1400, height: 1000 } });
    await context.route("**/*", (route) => { ctxState.routed.push(route.request().url()); return fakeTpt(ctxState)(route); });
    context.on("request", (rq) => ctxState.seen.push(rq.url())); // fires for redirect targets too, which Playwright does NOT route
    return context;
  };
  const mk = (name, { marker = "2026-12-04 remove the AI line\nfiles: none\nfix: description\n", desc = NEW_DESC, extra = {} } = {}) => {
    const d = path.join(tmp, name); fs.mkdirSync(d);
    fs.writeFileSync(path.join(d, "QA.md"), "**Verdict: APPROVED**\n"); fs.writeFileSync(path.join(d, "a.pdf"), "pdfdata");
    fs.writeFileSync(path.join(d, "UPLOAD.md"), upload(desc));
    fs.writeFileSync(path.join(d, "tpt.json"), JSON.stringify({ price: "3.75", license_price: "3.75", files: { product: "a.pdf" } }));
    fs.writeFileSync(path.join(d, "uploaded"), `2026-11-26T14:18:25Z published live\n${URL_}\n`);
    fs.writeFileSync(path.join(d, "reupload"), marker);
    for (const [k, v] of Object.entries(extra)) fs.writeFileSync(path.join(d, k), v);
    return d;
  };
  const clean = (slug) => { for (const f of fs.existsSync(shots) ? fs.readdirSync(shots) : []) if (f.startsWith(slug + "-")) fs.rmSync(path.join(shots, f), { force: true }); };
  // requests the browser sent that the fake never answered; only the .invalid redirect target of a save may be among them
  const leaks = (st) => { const left = [...st.routed]; return st.seen.filter((u) => { const i = left.indexOf(u); if (i >= 0) { left.splice(i, 1); return false; } return !/\.invalid$/.test(new URL(u).hostname); }); };
  const fresh = (over = {}) => ({ stored: [...OLD_DESC], posts: 0, outside: [], seen: [], routed: [], publicStale: false, stubborn: false, ...over });

  // ---- marker parsing and the offline gate (no browser)
  const m = T.parseMarker("why\nfiles: none\nfix: description\n");
  assert.deepStrictEqual([m.files, m.fix, m.problems], [false, ["description"], []]);
  assert.deepStrictEqual(T.parseMarker("fix: price, preview, description").fix, ["price", "preview", "description"]);
  assert(T.parseMarker("fix: titel").problems.length === 1, "unknown fix words are still refused");
  const F = JSON.parse(fs.readFileSync(path.join(ROOT, "tpt", "FORM.json"), "utf8"));
  const good = mk("001-good");
  assert.deepStrictEqual(T.prepareReupload(good, F, undefined).problems, []);
  const stale = mk("002-stale", { desc: OLD_DESC });
  assert(T.prepareReupload(stale, F, undefined).problems.some((p) => /still contains "AI tools"/.test(p)), "a stale UPLOAD.md is refused");
  const empty = mk("003-empty"); fs.writeFileSync(path.join(empty, "UPLOAD.md"), "# nothing\n");
  assert(T.prepareReupload(empty, F, undefined).problems.some((p) => /no description code block/.test(p)));
  assert(T.prepareReupload(mk("004-nothing", { marker: "just text\n" }), F, undefined).files.length === 1, "no directive: the plain file replacement is unchanged");
  const nothing = mk("005-none-none", { marker: "files: none\n" });
  assert(T.prepareReupload(nothing, F, undefined).problems.some((p) => /asks for nothing/.test(p)));
  console.log("ok marker `fix: description` (+ `files: none`) parses; a stale UPLOAD.md or a missing description is refused before any browser");

  // ---- stale UPLOAD.md: reupload() stops before opening a browser
  ctxState = fresh();
  await assert.rejects(T.reupload(stale, false), /still contains "AI tools"/);
  assert.strictEqual(launches, 0, "no browser for a refused marker"); assert.strictEqual(ctxState.posts, 0);

  // ---- the dry run (offline) names the description fix
  const dry = cp.spawnSync("node", [path.join(ROOT, "tools", "tpt.js"), "reupload", good, "--dry-run"], { encoding: "utf8" });
  assert.strictEqual(dry.status, 0, dry.stderr);
  assert(/description: would clear the editor and type the 3-line description/.test(dry.stdout) && /no "AI tools"|without "AI tools"/.test(dry.stdout), dry.stdout);
  assert(!/Would NOT change:[^\n]*description/.test(dry.stdout) && /Would NOT change: title, price, tags/.test(dry.stdout), dry.stdout);
  console.log("ok a stale UPLOAD.md stops reupload() before the browser; the dry run says what the description fix does");

  // ---- the real run: clear, type, save once, read the editor back, check the public page
  ctxState = fresh();
  const slug1 = "001-good";
  let r = await T.reupload(good, false);
  assert.deepStrictEqual([r.files, r.url], [0, URL_]);
  assert.strictEqual(ctxState.posts, 1, "exactly one save");
  assert.deepStrictEqual(ctxState.stored, NEW_DESC, "TpT now holds the UPLOAD.md text and no AI line: " + JSON.stringify(ctxState.stored));
  const rec = JSON.parse(fs.readFileSync(path.join(good, "reuploaded"), "utf8"));
  assert.deepStrictEqual(rec.fix, ["description"]);
  assert.strictEqual(rec.fix_verified.verified_on_public_page, true); assert.strictEqual(rec.fix_verified.description_chars, NEW_DESC.join("\n").length);
  assert(!("price" in rec.fix_verified) && !("preview" in rec.fix_verified), "only what was fixed is recorded");
  assert.deepStrictEqual(rec.files, []); assert(!fs.existsSync(path.join(good, "reupload-failed")));
  assert.deepStrictEqual(ctxState.outside, []); assert.deepStrictEqual(leaks(ctxState), [], "every request went through the fake");
  clean(slug1);
  console.log("ok files: none + fix: description: editor cleared and filled, ONE save, the stored text is the UPLOAD.md text without the AI line, `reuploaded` written");

  // ---- the public page still shows the AI line after the save: reupload-failed, no second save
  const stalePub = mk("006-publicstale");
  ctxState = fresh({ publicStale: true });
  await assert.rejects(T.reupload(stalePub, false), (e) => /AI tools/.test(e.message) && /description WAS saved/.test(e.message) && /Not retrying/.test(e.message));
  assert.strictEqual(ctxState.posts, 1, "never a second save"); assert.deepStrictEqual(leaks(ctxState), []);
  const failed = JSON.parse(fs.readFileSync(path.join(stalePub, "reupload-failed"), "utf8"));
  assert.strictEqual(failed.step, "verify the public page"); assert(fs.existsSync(path.join(shots, "006-publicstale-reupload-failed.png")), "failure screenshot");
  assert(!fs.existsSync(path.join(stalePub, "reuploaded")));
  clean("006-publicstale");
  console.log("ok a public page that still says \"AI tools\" -> reupload-failed + screenshot, still one save");

  // ---- the editor cannot be cleared: nothing is saved
  const stubborn = mk("007-stubborn");
  ctxState = fresh({ stubborn: true });
  await assert.rejects(T.reupload(stubborn, false), /could not be cleared and filled \(nothing was saved\)/);
  assert.strictEqual(ctxState.posts, 0, "no save at all"); assert.deepStrictEqual(ctxState.stored, OLD_DESC);
  assert(fs.existsSync(path.join(stubborn, "reupload-failed")));
  clean("007-stubborn");
  console.log("ok an editor that cannot be cleared: reupload-failed, nothing saved");

  await browser.close();
  fs.rmSync(tmp, { recursive: true, force: true });
  console.log("all description-fix tests passed");
})().catch((e) => { console.error(e); process.exit(1); });
