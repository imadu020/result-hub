/* Wave D jsdom tests — combined My Boards progress, Result watch countdown,
   and notification seen-marking, plus Wave 4 regressions (finder, checklist).
   Run AFTER `python3 build.py`:
       node tests/test_myhub_wave_d.mjs
   jsdom is resolved from this repo if present, else from the fleet's
   scholarship-platform checkout (same pattern as the Wave 4 suite). */
import { readFileSync } from "node:fs";
import { createRequire } from "node:module";
import path from "node:path";
import { fileURLToPath } from "node:url";

const ROOT = path.dirname(path.dirname(fileURLToPath(import.meta.url)));
const require = createRequire(import.meta.url);
let JSDOM = null;
for (const p of ["jsdom", "/home/hatch/workspace/scholarship-platform/node_modules/jsdom"]) {
  try { ({ JSDOM } = require(p)); break; } catch { /* try next */ }
}
if (!JSDOM) { console.error("jsdom not resolvable"); process.exit(2); }

const myhub = readFileSync(path.join(ROOT, "assets/js/myhub.js"), "utf8");
let failures = 0;
function check(name, cond, extra = "") {
  console.log((cond ? "PASS " : "FAIL ") + name + (cond ? "" : " — " + extra));
  if (!cond) failures++;
}
const tick = () => new Promise((r) => setTimeout(r, 60));

function makeDom(htmlFile, url, seed) {
  const html = readFileSync(path.join(ROOT, htmlFile), "utf8");
  const dom = new JSDOM(html, { url, runScripts: "outside-only", pretendToBeVisual: true });
  const w = dom.window;
  for (const [k, v] of Object.entries(seed || {})) w.localStorage.setItem(k, JSON.stringify(v));
  w.eval(myhub);
  return dom;
}

/* ---------------------------------------------------------- homepage seeds */
const homeDom = makeDom("index.html", "https://result-hub.pages.dev/", {});
const hw = homeDom.window;
const data = JSON.parse(hw.document.getElementById("rh-data").textContent);
await tick(); hw.close?.();

// FBISE: first 3 of its papers added to the checklist, first 2 ticked;
// first 2 of its notifications opened. Lahore: all notifications opened, no papers.
const fbisePapers = data.paperBoards.map((b, i) => [b, i]).filter(([b]) => b === "fbise").slice(0, 3).map(([, i]) => "paper-" + i);
const fbiseNotifs = data.notifs.filter((n) => n.board === "fbise").map((n) => n.slug);
const lahoreNotifs = data.notifs.filter((n) => n.board === "bise-lahore").map((n) => n.slug);
const seed = {
  rh_myboards_v1: { boards: ["fbise", "bise-lahore"], exam: "", session: "" },
  rh_checklist_v1: {
    items: fbisePapers.map((id) => ({ id, label: id, href: "#", kind: "Open on official site" })),
    done: fbisePapers.slice(0, 2),
  },
  rh_seen_v1: { slugs: [...fbiseNotifs.slice(0, 2), ...lahoreNotifs] },
};
const dom = makeDom("index.html", "https://result-hub.pages.dev/", seed);
const w = dom.window;
await tick();

const fbiseLine = w.document.querySelector('[data-mb-progress="fbise"]');
check("progress line rendered for a seeded board", !!fbiseLine);
const expectedFbise = `2 of 3 papers ticked · 2 of ${fbiseNotifs.length} notifications opened`;
check("combined counters equal the seeded checklist + seen states",
  !!fbiseLine && fbiseLine.textContent.includes(expectedFbise),
  fbiseLine ? fbiseLine.textContent : "no line");
const lahoreLine = w.document.querySelector('[data-mb-progress="bise-lahore"]');
check("fully-seen board reads 'notifications up to date', no invented papers counter",
  !!lahoreLine && lahoreLine.textContent.includes("no papers in your list yet · notifications up to date"),
  lahoreLine ? lahoreLine.textContent : "no line");
check("saved-board chips still render (Wave 4 regression)",
  w.document.querySelectorAll(".mb-chip").length === 2,
  String(w.document.querySelectorAll(".mb-chip").length));

/* countdown: exactly the strip boards, days computed from the stated date */
const cd = w.document.querySelector("[data-countdown-to]");
check("countdown element exists for the strip board", !!cd);
if (cd) {
  const target = new Date(cd.getAttribute("data-countdown-to") + "T00:00:00");
  const now = new Date(); now.setHours(0, 0, 0, 0);
  const days = Math.round((target - now) / 86400000);
  const label = cd.getAttribute("data-date-label");
  const want = days > 1 ? `In ${days} days — ${label}` : days === 1 ? `Tomorrow — ${label}` : days === 0 ? `Today — ${label}` : cd.textContent;
  check("countdown text is computed from the stated date only",
    cd.textContent === want, `"${cd.textContent}" vs "${want}"`);
}
check("exactly one countdown on the homepage",
  w.document.querySelectorAll("[data-countdown-to]").length === 1,
  String(w.document.querySelectorAll("[data-countdown-to]").length));

/* finder regression (Wave 4) */
const boardSel = w.document.querySelector("[data-finder-board]");
boardSel.value = "fbise";
boardSel.dispatchEvent(new w.Event("change", { bubbles: true }));
check("finder still routes instantly (Wave 4 regression)",
  w.document.getElementById("rh-finder-result").textContent.includes("Federal Board"),
  w.document.getElementById("rh-finder-result").textContent.slice(0, 80));
w.close();

/* ------------------------------------------- seen-marking on a notice page */
const slug = fbiseNotifs[0];
const ndom = makeDom(path.join("notifications", slug, "index.html"),
  `https://result-hub.pages.dev/notifications/${slug}/`, {});
await tick();
const seenStored = JSON.parse(ndom.window.localStorage.getItem("rh_seen_v1") || '{"slugs":[]}');
check("opening a notification page marks exactly that slug as seen",
  seenStored.slugs.length === 1 && seenStored.slugs[0] === slug,
  JSON.stringify(seenStored));
ndom.window.close();

/* a non-notification page marks nothing */
const adom = makeDom("about/index.html", "https://result-hub.pages.dev/about/", {});
await tick();
check("non-notification pages mark nothing seen",
  adom.window.localStorage.getItem("rh_seen_v1") === null);
adom.window.close();

/* --------------------------------------- checklist regression (past papers) */
const pdom = makeDom("past-papers/index.html", "https://result-hub.pages.dev/past-papers/", seed);
await tick();
const prog = pdom.window.document.querySelector("[data-cl-progress]");
check("download checklist progress still renders (Wave 4 regression)",
  !!prog && prog.textContent.startsWith("2 of 3 downloaded"),
  prog ? prog.textContent : "no progress element");
pdom.window.close();

console.log();
if (failures) { console.log(`${failures} FAILURE(S)`); process.exit(1); }
console.log("ALL WAVE D JSDOM TESTS PASSED");
