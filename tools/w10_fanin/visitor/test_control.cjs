#!/usr/bin/env node
// Proves visitor_check.cjs can tell good from bad on a page with planted defects.
// Each assertion was a real false positive or a needed true positive during the W10 review.
"use strict";
const { execFileSync } = require("child_process");
const fs = require("fs"), os = require("os"), path = require("path");
const dir = path.join(__dirname, "control");
const out = fs.mkdtempSync(path.join(os.tmpdir(), "w10ctl-"));
execFileSync("node", [path.join(__dirname, "visitor_check.cjs"), "control",
  path.join(dir, "index.html"), dir, out], { stdio: "inherit" });
const d = JSON.parse(fs.readFileSync(path.join(out, "control.json"), "utf8"));
const sr = d.screen_reader, k = d.viewports["390"].keyboard;
const checks = {
  "landmarks found despite empty names": ["banner", "navigation", "main"].every((r) => sr.landmarks.some((l) => l.role === r)),
  "heading skip h1->h3 detected": sr.heading_level_skips.some((x) => x.includes("h1->h3")),
  "empty link name detected": sr.empty_link_names === 1,
  "ambiguous 'read more' detected": sr.ambiguous_link_text.some((a) => a.text === "read more"),
  "img without alt detected": sr.imgs_without_alt === 1,
  "default focus ring not flagged": !k.no_visible_focus.includes("Visible focus"),
  "outline:none flagged": k.no_visible_focus.includes("No focus ring"),
  "offset outline (6px) not flagged": !k.no_visible_focus.includes("Offset ring"),
  "link under fixed banner flagged obscured": k.obscured_when_focused.includes("Lands under fixed banner"),
  "smooth scroll does not cause offscreen false positives": k.offscreen_when_focused.length === 0,
  "missing fragment": JSON.stringify(d.links.fragment_missing) === '["#nowhere"]',
  "missing relative file": JSON.stringify(d.links.relative_missing) === '["missing.html"]',
  "markdown link flagged": JSON.stringify(d.links.relative_markdown) === '["notes.md"]',
  "text-spacing clip detected": d.text_spacing_390.clipped_elements.some((c) => c.includes("div.clip")),
  "decorative overflow not flagged": !d.text_spacing_390.clipped_elements.some((c) => c.includes("deco")),
  "no keyboard trap": k.possible_trap === false,
};
// WCAG 2.4.11 bottom-edge probe: fixed banner caught, wrapped link and normal links not flagged
const ob = JSON.parse(execFileSync("node", [path.join(__dirname, "obscure_edge.cjs"),
  path.join(dir, "index.html"), "390", "844"]).toString());
checks["obscure_edge: fixed banner fully covers its link"] = ob.some((r) => r.text.startsWith("Lands under fixed banner") && r.fully);
checks["obscure_edge: wrapped link not flagged"] = !ob.some((r) => r.text.startsWith("A deliberately long link"));
checks["obscure_edge: nothing else flagged"] = ob.length === 1;
let fail = 0;
for (const [name, ok] of Object.entries(checks)) { console.log((ok ? "PASS " : "FAIL ") + name); if (!ok) fail++; }
fs.rmSync(out, { recursive: true, force: true });
console.log(`${Object.keys(checks).length - fail}/${Object.keys(checks).length} control checks`);
process.exit(fail ? 1 : 0);
