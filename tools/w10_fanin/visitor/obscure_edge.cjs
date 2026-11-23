#!/usr/bin/env node
// Deterministic WCAG 2.2 SC 2.4.11/2.4.12 probe ("focus not obscured").
// For each focusable: scroll so it sits just below the fold, focus its predecessor without
// scrolling, press Tab (browser scrolls the target into view at the bottom edge), then test
// one point per rendered line box (left/centre/right). A point counts as covered only when
// the element on top belongs to a position:fixed/sticky container that does not contain the
// target. fully = every point covered (2.4.11 AA failure); partly = some (2.4.12 AAA concern).
// Usage: node obscure_edge.cjs <file> <width> <height>
"use strict";
const puppeteer = require("puppeteer-core");
(async () => {
  const [, , FILE, W, H] = process.argv;
  const b = await puppeteer.launch({ executablePath: "/usr/bin/google-chrome", headless: true, args: ["--no-sandbox"] });
  const p = await b.newPage();
  await p.setViewport({ width: +W, height: +H });
  await p.emulateMediaFeatures([{ name: "prefers-reduced-motion", value: "reduce" }]); // instant scroll
  await p.setRequestInterception(true);
  p.on("request", (r) => (r.url().startsWith("file://") ? r.continue() : r.abort()));
  await p.goto("file://" + FILE);
  const n = await p.evaluate(() => {
    window.__f = [...document.querySelectorAll("a[href],summary,button,input,select,textarea,[tabindex]:not([tabindex='-1'])")]
      .filter((e) => e.getClientRects().length > 0);
    return __f.length;
  });
  const res = [];
  for (let i = 1; i < n; i++) {
    const ok = await p.evaluate((i) => {
      const t = __f[i], prev = __f[i - 1];
      for (let x = t; x && x !== document.body; x = x.parentElement) {
        const ps = getComputedStyle(x).position; if (ps === "fixed" || ps === "sticky") return false; }
      const y = t.getBoundingClientRect().top + scrollY;
      window.scrollTo(0, Math.max(0, y - innerHeight + 2));
      prev.focus({ preventScroll: true });
      return true;
    }, i);
    if (!ok) continue;
    await p.keyboard.press("Tab");
    await new Promise((r) => setTimeout(r, 60));
    const m = await p.evaluate((i) => {
      const e = document.activeElement;
      if (e !== __f[i]) return { skip: true };
      const pts = [...e.getClientRects()].filter((q) => q.width > 2 && q.height > 2)
        .flatMap((q) => [[q.left + 3, q.top + q.height / 2], [q.left + q.width / 2, q.top + q.height / 2], [q.right - 3, q.top + q.height / 2]]);
      const overlay = (t) => { for (let x = t; x && x !== document.body; x = x.parentElement) {
        const ps = getComputedStyle(x).position; if (ps === "fixed" || ps === "sticky") return x; } return null; };
      const hits = pts.map(([x, y]) => {
        const t = document.elementFromPoint(Math.min(Math.max(x, 0), innerWidth - 1), Math.min(Math.max(y, 0), innerHeight - 1));
        if (!t || t === e || e.contains(t)) return null;
        const o = overlay(t);
        return o && !o.contains(e) ? (o.className || o.tagName.toLowerCase()) : null;
      });
      return { text: (e.innerText || e.getAttribute("href") || "").trim().replace(/\s+/g, " ").slice(0, 45),
               points: pts.length, covered_points: hits.filter(Boolean).length,
               fully: pts.length > 0 && hits.every(Boolean), partly: hits.some(Boolean), by: hits.find(Boolean) || null };
    }, i);
    if (!m.skip && m.partly) res.push(m);
  }
  console.log(JSON.stringify(res));
  await b.close();
})();
