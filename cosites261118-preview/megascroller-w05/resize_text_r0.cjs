"use strict";
// Resize-text / reflow probe R0 (W05 candidate, proposal for the existing three-flagship CI; not adopted).
// Fills a gap in the existing a11y matrix: no check at enlarged text size (WCAG 2.2 SC 1.4.4 Resize Text,
// with SC 1.4.10 Reflow at 320 CSS px). Network is blocked; only the given file loads.
//
// Usage: node resize_text_r0.cjs LABEL path/to/index.html [more LABEL path pairs] > report.json
// Env:   CHROME_PATH (optional executable), RESIZE_PROBE_FAIL_ON=overflow|none (default overflow),
//        RESIZE_PROBE_INJECT_CSS (optional: candidate remedy CSS injected in every mode, to verify a fix
//        without editing the source; the report records it and marks the run as a remedy test)
// Exit:  0 no overflow/clipping found; 1 a finding (unless FAIL_ON=none); 2 usage or load error.
const fs = require("node:fs");
const crypto = require("node:crypto");
const { pathToFileURL } = require("node:url");
const { chromium } = require("playwright-core");

const VIEWPORTS = Object.freeze([
  { id: "reflow320", width: 320, height: 720 },
  { id: "desktop1280", width: 1280, height: 800 },
]);
// "browser": Chrome's own default-font-size setting at 2x (what a user changes in settings).
// "root200": author-independent stress, html{font-size:200%} (catches px-locked roots too).
const MODES = Object.freeze(["base", "browser", "root200"]);

const PROBE = () => {
  const vw = window.innerWidth;
  const overflowX = Math.max(document.documentElement.scrollWidth, document.body ? document.body.scrollWidth : 0) - vw;
  const describe = (e) => e.tagName.toLowerCase() + (e.id ? "#" + e.id : "") +
    (e.classList.length ? "." + [...e.classList].slice(0, 2).join(".") : "");
  const wide = [], clipped = [];
  for (const e of document.querySelectorAll("body *")) {
    const r = e.getBoundingClientRect();
    if (!r.width && !r.height) continue;
    const cs = getComputedStyle(e);
    const leaf = ![...e.children].some((c) => c.getBoundingClientRect().right > vw + 1);
    if ((r.right > vw + 1 || e.scrollWidth > e.clientWidth + 1) && leaf && cs.overflowX === "visible" &&
        !/^(pre|code|table|svg|img|video|canvas|iframe)$/i.test(e.tagName) && e.textContent.trim())
      wide.push(describe(e));
    const hides = /hidden|clip/.test(cs.overflow + cs.overflowX + cs.overflowY);
    if (hides && e.textContent.trim() && (e.scrollHeight > e.clientHeight + 2 || e.scrollWidth > e.clientWidth + 2))
      clipped.push(describe(e));
  }
  const fs0 = parseFloat(getComputedStyle(document.querySelector("p, li, main, body") || document.body).fontSize);
  return { viewport_width: vw, overflow_x_px: Math.max(0, overflowX), body_text_px: fs0,
           wide_elements: [...new Set(wide)].slice(0, 8), clipped_text_elements: [...new Set(clipped)].slice(0, 8) };
};

async function measure(browser, file, vp, mode) {
  const ctx = await browser.newContext({ viewport: { width: vp.width, height: vp.height }, deviceScaleFactor: 1,
                                         javaScriptEnabled: true, reducedMotion: "reduce" });
  let blocked = 0;
  await ctx.route("**/*", (r) => (r.request().url().startsWith("file:") ? r.continue() : (blocked++, r.abort())));
  const page = await ctx.newPage();
  if (mode === "browser") {
    const cdp = await ctx.newCDPSession(page);
    await cdp.send("Page.enable");
    await cdp.send("Page.setFontSizes", { fontSizes: { standard: 32, fixed: 26 } });
  }
  await page.goto(pathToFileURL(file).href, { waitUntil: "load", timeout: 20000 });
  if (process.env.RESIZE_PROBE_INJECT_CSS) await page.addStyleTag({ content: process.env.RESIZE_PROBE_INJECT_CSS });
  if (mode === "root200") await page.addStyleTag({ content: "html{font-size:200% !important}" });
  await page.evaluate(() => document.querySelectorAll("details").forEach((d) => (d.open = true)));
  const m = await page.evaluate(PROBE);
  await ctx.close();
  return { viewport: vp.id, mode, blocked_requests: blocked, ...m };
}

async function main(argv) {
  if (argv.length < 2 || argv.length % 2) {
    process.stderr.write("usage: node resize_text_r0.cjs LABEL FILE [LABEL FILE ...]\n");
    return 2;
  }
  const failOn = process.env.RESIZE_PROBE_FAIL_ON || "overflow";
  const browser = await chromium.launch({ executablePath: process.env.CHROME_PATH || undefined, headless: true });
  const report = { schema: "CoSites.ResizeTextProbe.R0", tool: "resize_text_r0.cjs",
                   wcag: ["1.4.4 Resize Text", "1.4.10 Reflow"], playwright_core: require("playwright-core/package.json").version,
                   browser_version: browser.version(),
                   injected_remedy_css: process.env.RESIZE_PROBE_INJECT_CSS || null, sites: [] };
  let findings = 0;
  try {
    for (let i = 0; i < argv.length; i += 2) {
      const [label, file] = [argv[i], argv[i + 1]];
      const bytes = fs.readFileSync(file);
      const site = { label, file_sha256: crypto.createHash("sha256").update(bytes).digest("hex"),
                     git_blob_sha1: crypto.createHash("sha1").update(`blob ${bytes.length}\0`).update(bytes).digest("hex"),
                     results: [] };
      for (const vp of VIEWPORTS) for (const mode of MODES) site.results.push(await measure(browser, file, vp, mode));
      site.findings = site.results.filter((r) => r.mode !== "base" && (r.overflow_x_px > 0 || r.clipped_text_elements.length))
        .map((r) => `${r.viewport}/${r.mode}: overflow ${r.overflow_x_px}px; wide ${r.wide_elements.join(",") || "-"}; clipped ${r.clipped_text_elements.join(",") || "-"}`);
      site.text_scaled = site.results.filter((r) => r.mode === "browser").every((r) => {
        const b = site.results.find((x) => x.viewport === r.viewport && x.mode === "base");
        return r.body_text_px >= 1.9 * b.body_text_px;
      });
      if (!site.text_scaled) site.findings.push("browser text-size setting did not double body text (px-locked font sizes?)");
      findings += site.findings.length;
      report.sites.push(site);
    }
  } finally {
    await browser.close();
  }
  report.state = findings ? "FINDINGS" : "NO_RESIZE_TEXT_FINDINGS_AUTOMATED_ONLY";
  report.nonclaims = ["not a WCAG conformance claim", "headless Chromium only", "no screen reader or real device", "not hosted-site evidence"];
  process.stdout.write(JSON.stringify(report, null, 1) + "\n");
  return findings && failOn !== "none" ? 1 : 0;
}

main(process.argv.slice(2)).then((c) => process.exit(c), (e) => { process.stderr.write(String(e && e.stack || e) + "\n"); process.exit(2); });
