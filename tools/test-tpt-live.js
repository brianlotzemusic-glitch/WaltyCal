// Offline test (no browser, no TpT, no network) for the "paid item came out free" fixes (027, 22 Oct 2026):
// publish guards, public-page parser, reupload `fix` marker, tools/tpt-verify-live.py. Run: node tools/test-tpt-live.js
const fs = require("fs"), path = require("path"), os = require("os"), assert = require("assert"), cp = require("child_process");
const ROOT = path.dirname(__dirname);
const T = require("./tpt.js"), L = require("./tpt-live.js");
const F = JSON.parse(fs.readFileSync(path.join(ROOT, "tpt", "FORM.json"), "utf8"));
const I27 = path.join(ROOT, "tpt", "027-thanksgiving-color-by-note");
const I26 = path.join(ROOT, "tpt", "026-dmp2-session-players-studio");
const html = fs.readFileSync(path.join(I27, "live-page.fixture.html"), "utf8"); // trimmed REAL page, 23 Oct 2026
const html26 = fs.readFileSync(path.join(I26, "live-page.fixture.html"), "utf8");
const cfg27 = JSON.parse(fs.readFileSync(path.join(I27, "tpt.json"), "utf8"));

// 1. public-page parser: the broken 027 page is detected, the related product on the page is ignored
let live = L.parseLive(html);
assert.deepStrictEqual([live.price, live.isFree, live.previewUrl, live.pageCount], ["0.00", true, null, 58]);
const probs = L.compareLive(cfg27, live);
assert.strictEqual(probs.length, 3, probs.join("|"));
assert(probs.some((m) => /^price/.test(m)) && probs.some((m) => /^isFree/.test(m)) && probs.some((m) => /^previewUrl/.test(m)));
const fixed = html.replace('"price":"0.00"', '"price":"3.75"').replace('"isFree":true', '"isFree":false').replace('"previewUrl":null', '"previewUrl":"\\u002FPreview\\u002Fx"');
assert.deepStrictEqual(L.compareLive(cfg27, L.parseLive(fixed)), []);
// healthy real item (026): paid, preview present
const l26 = L.parseLive(html26);
assert.deepStrictEqual([l26.price, l26.isFree, !!l26.previewUrl, l26.pageCount], ["10.00", false, true, 44]);
assert.deepStrictEqual(L.compareLive(JSON.parse(fs.readFileSync(path.join(I26, "tpt.json"), "utf8")), l26), []);
// escaped-quote variant (JSON inside a string) parses the same
assert.deepStrictEqual(L.parseLive(html.replace(/"/g, '\\"')).price, "0.00");
assert(L.compareLive(cfg27, L.parseLive("<html>login wall</html>")).length > 0); // unparsable page = mismatch, never a pass
assert.strictEqual(L.compareLive({ ...cfg27, free: true, price: "0.00", license_price: "0.00" }, L.parseLive(html)).some((m) => /isFree/.test(m)), false);
console.log("ok parser: broken 027 page gives price/isFree/previewUrl mismatches, fixed page passes, junk page fails");

// 2. publish guards (checkItem)
const base = () => ({ ...T.loadItem(I27) });
assert.deepStrictEqual(T.checkItem(I27, base(), F), []);
for (const bad of [{ price: undefined }, { price: "0.00", license_price: "0.00" }, { price: "0" }, { license_price: "0.00" }])
  assert(T.checkItem(I27, { ...base(), ...bad }, F).length > 0, JSON.stringify(bad));
assert(T.checkItem(I27, { ...base(), price: "0.00", license_price: "0.00" }, F).some((m) => /not marked "free": true/.test(m)));
assert(T.checkItem(I27, { ...base(), free: "true" }, F).some((m) => /free must be true or false/.test(m)));
{ const it = base(); it.files = { ...it.files }; delete it.files.preview; assert(T.checkItem(I27, it, F).some((m) => /files\.preview is not set/.test(m))); }
{ const it = base(); it.files = { ...it.files, preview: "nope-PREVIEW.pdf" }; assert(T.checkItem(I27, it, F).some((m) => /missing file/.test(m))); }
console.log("ok publish guards: missing/0 price without free:true, string free, missing preview declaration, missing preview file");

// 3. every item (live or not) passes; 028-030 are complete (price, preview, free flag as intended)
for (const d of fs.readdirSync(path.join(ROOT, "tpt")).filter((n) => /^\d{3}-/.test(n))) {
  const dir = path.join(ROOT, "tpt", d), it = T.loadItem(dir);
  assert.deepStrictEqual(T.checkItem(dir, it, F), [], d);
}
const t = (n) => JSON.parse(fs.readFileSync(path.join(ROOT, "tpt", n, "tpt.json"), "utf8"));
assert.deepStrictEqual([t("028-free-color-by-note-sampler").free, t("028-free-color-by-note-sampler").price], [true, "0.00"]);
for (const [n, price] of [["029-winter-color-by-note", "3.75"], ["030-dmp1-units-1-6-bundle", "49.00"]]) {
  const c = t(n); assert.strictEqual(c.price, price); assert.strictEqual(c.license_price, price); assert.notStrictEqual(c.free, true);
  assert(fs.existsSync(path.join(ROOT, "tpt", n, c.files.preview)), n + " preview");
}
console.log("ok all items pass checkItem; 028 free, 029 3.75, 030 49.00 with preview files");

// 4. marker directives + reupload fix planning. Uses a COPY of 027 carrying its 23 Oct `fix: price, preview` marker:
// the real 027 marker is rewritten by other sessions (16 Nov: a plain file fix), so the test must not depend on it.
const FIX27 = "2026-10-23 fix 027 (owner approved)\nfix: price, preview\n";
const I27real = I27;
const I27c = fs.mkdtempSync(path.join(os.tmpdir(), "fix27-"));
fs.cpSync(I27real, I27c, { recursive: true, filter: (s) => !/build|__pycache__/.test(s) });
for (const f of ["reuploaded", "reupload-failed"]) fs.rmSync(path.join(I27c, f), { force: true });
fs.writeFileSync(path.join(I27c, "reupload"), FIX27);
const m = T.parseMarker(FIX27);
assert.deepStrictEqual([m.files, m.fix, m.problems], [true, ["price", "preview"], []]);
assert.deepStrictEqual(T.parseMarker("2026 old marker\n").fix, []);
assert(T.parseMarker("fix: price, colour\n").problems.length === 1);
assert.strictEqual(T.parseMarker("files: none\nfix: preview").files, false);
const st = T.reuploadState(I27c);
assert.strictEqual(st.state, "pending"); assert.deepStrictEqual(st.directives.fix, ["price", "preview"]);
const ids = ["ItemDigitalProduct", "ItemDigitalPreview", "ItemDigitalThumb1", "ItemDigitalThumb2", "ItemDigitalThumb3", "ItemDigitalThumb4", "item-price", "item-license-price", "item-free"];
const ef = { fields: ids.map((id) => ({ id })), edit_url_template: "https://x/{id}" };
let pl = T.prepareReupload(I27c, F, ef);
assert.deepStrictEqual(pl.problems, []); assert.strictEqual(pl.files.length, 6); assert.deepStrictEqual(pl.fix, ["price", "preview"]);
// same-night gate: an edit form without the Free Resource toggle is NOT ready (price boxes are conditional) for the fix
const noFree = T.prepareReupload(I27c, F, { ...ef, fields: ef.fields.filter((f) => f.id !== "item-free") });
assert(noFree.problems.some((p) => /fix price: edit form has no Free Resource control/.test(p)));
// price 0 in tpt.json can never be "fixed" into the product
const tmp = fs.mkdtempSync(path.join(os.tmpdir(), "fix-"));
fs.cpSync(I27c, tmp, { recursive: true, filter: (s) => !/build|__pycache__/.test(s) });
fs.writeFileSync(path.join(tmp, "tpt.json"), JSON.stringify({ ...cfg27, price: "0.00", license_price: "0.00" }));
assert(T.prepareReupload(tmp, F, ef).problems.some((p) => /fix price: tpt.json price must be a price above 0/.test(p)));
fs.writeFileSync(path.join(tmp, "tpt.json"), JSON.stringify(cfg27));
fs.writeFileSync(path.join(tmp, "reupload"), "files: none\nfix: preview\n");
pl = T.prepareReupload(tmp, F, ef); assert.deepStrictEqual(pl.files.map((f) => f.slot), ["preview"]);
fs.writeFileSync(path.join(tmp, "reupload"), "files: none\n");
assert(T.prepareReupload(tmp, F, ef).problems.some((p) => /asks for nothing/.test(p)));
fs.rmSync(tmp, { recursive: true });
console.log("ok marker directives, fix planning, same-night gate");

// 5. CLI dry-run of the real 027 marker is offline and writes nothing
const before = cp.execSync("git status --porcelain", { cwd: ROOT }).toString();
const r = cp.spawnSync("node", [path.join(ROOT, "tools", "tpt.js"), "reupload", I27c, "--dry-run"], { encoding: "utf8" });
assert.strictEqual(r.status, 0, r.stderr);
assert(/price 3\.75, license price 3\.75, tax code/.test(r.stdout) && /un-tick/.test(r.stdout) && /PREVIEW\.pdf/.test(r.stdout), r.stdout);
assert.strictEqual(cp.execSync("git status --porcelain", { cwd: ROOT }).toString(), before);
fs.rmSync(I27c, { recursive: true });
console.log("ok CLI dry-run lists the price/preview fix");

// 6. Manager script against the saved copy (offline) exits 1 on the broken page, 0 on a fixed one
const dir = fs.mkdtempSync(path.join(os.tmpdir(), "live-"));
const py = (...a) => cp.spawnSync("python3", ["-I", path.join(ROOT, "tools", "tpt-verify-live.py"), ...a], { encoding: "utf8" });
fs.writeFileSync(path.join(dir, "027-thanksgiving-color-by-note.html"), html);
let o = py("027", "--offline", dir); assert.strictEqual(o.status, 1, o.stdout + o.stderr); assert(/MISMATCH/.test(o.stdout) && /isFree/.test(o.stdout));
fs.writeFileSync(path.join(dir, "027-thanksgiving-color-by-note.html"), fixed);
fs.writeFileSync(path.join(dir, "026-dmp2-session-players-studio.html"), html26);
o = py("027", "--offline", dir); assert.strictEqual(o.status, 0, o.stdout + o.stderr);
fs.writeFileSync(path.join(dir, "027-thanksgiving-color-by-note.html"), "<html></html>");
assert.strictEqual(py("027", "--offline", dir).status, 1);
fs.rmSync(dir, { recursive: true });
console.log("ok tools/tpt-verify-live.py exit codes");

// 7. `fix: description` helpers (4 Dec 2026): the removed AI line is gone from the public page and the new text is shown
{
  const desc = ["May Music Sub Plans K-5: eight days of no-prep lessons.", "• Day 1, Koto Day: it's “pluck & freeze”.", "Follow the Hudson Beat store for new resources every week."].join("\n");
  const AI = "Created with the help of digital and AI tools. Notation and answer keys are verified before release.";
  // text and HTML both count; HTML entities, JSON \uXXXX escapes, curly quotes, tags and case are normalised
  const pageOld = `<div class="d"><p>${desc.split("\n").join("</p><p>")}</p><p>${AI}</p></div>`;
  const pageNew = `<div class="d"><p>May Music Sub Plans K-5: eight days of no-prep lessons.</p><p>&bull;</p></div><script>x={"blurb":"\\u2022 Day 1, Koto Day: it\\u0027s \\u201cpluck &amp; freeze\\u201d.\\nFollow the Hudson Beat store for new resources every week."}</script>`;
  assert(L.FORBIDDEN_DESCRIPTION.test(AI) && !L.FORBIDDEN_DESCRIPTION.test(desc));
  assert(L.descriptionProblems(desc, pageOld, "").some((m) => /still says "AI tools"/.test(m)), "the old page is flagged");
  assert.deepStrictEqual(L.descriptionProblems(desc, pageNew, ""), [], "escaped JSON + entities still count as the new text");
  assert.deepStrictEqual(L.descriptionProblems(desc, "<html></html>", desc.replace("•", "")), [], "visible text alone is enough");
  assert(L.descriptionProblems(desc, "<html><p>Other text entirely about a different product</p></html>", "").some((m) => /does not show the new text/.test(m)), "a page without the text fails");
  assert(L.descriptionProblems("", pageNew, "").length === 1);
  assert(L.descriptionProblems(desc, pageNew, "We use AI tools here").some((m) => /AI tools/.test(m)), "AI line in the visible text fails even if the HTML is clean");
  assert.strictEqual(L.descriptionAnchors(desc).length, 3); assert(L.descriptionAnchors(desc).every((a) => a.length <= 70));
  assert.deepStrictEqual(L.descriptionAnchors("Short"), ["short"], "a description with no long line still has an anchor");
  // what the edit form's editor holds after typing: list markers, quotes and spacing are ignored, words are not
  assert(L.editorMatches(desc, desc.split("\n").join("\n\n")) && L.editorMatches(desc, "May Music Sub Plans K-5: eight days of no-prep lessons.\n\nDay 1, Koto Day: its pluck freeze.\nFollow the Hudson Beat store for new resources every week."));
  assert(!L.editorMatches(desc, desc + "\n" + AI) && !L.editorMatches(desc, desc.replace("Koto", "Taiko")));
  console.log("ok description helpers: the AI line fails the public page, escaped/entity text counts, editor read-back is exact");
}
