#!/usr/bin/env node
// W10 visitor-readiness check (independent of the incumbent axe scan).
// Loads ONE pinned local HTML file with all network blocked, then checks what
// automated WCAG rule engines do not: keyboard path + visible focus (pixel diff),
// focus obscured by sticky content, keyboard traps, skip link, screen-reader view
// (AX tree landmarks/headings/link names), WCAG 1.4.12 text spacing, 1.4.10 reflow,
// forced-colors and reduced-motion, and links that break once statically hosted.
// Usage: node visitor_check.cjs <site-name> <abs-path-to-index.html> <site-root> <out-dir>
"use strict";
const fs = require("fs");
const path = require("path");
const crypto = require("crypto");
const puppeteer = require("puppeteer-core");

const [, , SITE, FILE, ROOT, OUT] = process.argv;
const VIEWPORTS = [
  { name: "320", width: 320, height: 640 },
  { name: "390", width: 390, height: 844 },
  { name: "1365", width: 1365, height: 900 },
];
const sha = (b) => crypto.createHash("sha256").update(b).digest("hex");

async function newPage(browser, vp, blocked) {
  const page = await browser.newPage();
  await page.setViewport({ width: vp.width, height: vp.height, deviceScaleFactor: 1 });
  await page.setRequestInterception(true);
  page.on("request", (r) => {
    if (r.url().startsWith("file://")) return r.continue();
    blocked.push(r.url().replace(/[?#].*$/, ""));
    r.abort();
  });
  await page.goto("file://" + FILE, { waitUntil: "load" });
  return page;
}

async function screenReaderView(page) {
  // Full AX tree via CDP (puppeteer's interestingOnly snapshot drops unnamed landmarks)
  const cdp = await page.createCDPSession();
  const { nodes: ax } = await cdp.send("Accessibility.getFullAXTree");
  await cdp.detach();
  const nodes = ax.filter((n) => !n.ignored).map((n) => ({
    role: n.role && n.role.value, name: ((n.name && n.name.value) || "").trim(),
    level: ((n.properties || []).find((p) => p.name === "level") || {}).value?.value }));
  const landmarkRoles = ["banner", "navigation", "main", "contentinfo", "complementary",
    "region", "search", "form"];
  const landmarks = nodes.filter((n) => landmarkRoles.includes(n.role))
    .map((n) => ({ role: n.role, name: n.name }));
  const headings = nodes.filter((n) => n.role === "heading").map((n) => ({ level: n.level, name: n.name }));
  const skips = [];
  for (let i = 1; i < headings.length; i++)
    if (headings[i].level > headings[i - 1].level + 1)
      skips.push(`h${headings[i - 1].level}->h${headings[i].level} at "${headings[i].name.slice(0, 50)}"`);
  const links = nodes.filter((n) => n.role === "link").map((n) => n.name);
  const doc = await page.evaluate(() => ({
    title: document.title, lang: document.documentElement.lang,
    imgs_without_alt: [...document.images].filter((i) => !i.hasAttribute("alt")).length,
    svgs_without_name: [...document.querySelectorAll("svg")].filter((s) =>
      s.getAttribute("aria-hidden") !== "true" && !s.getAttribute("aria-label") &&
      !s.querySelector("title") && s.getAttribute("role") !== "presentation").length,
  }));
  // same visible link text, different destinations = ambiguous for SR link lists
  const hrefByName = await page.evaluate(() => {
    const m = {};
    for (const a of document.querySelectorAll("a[href]")) {
      const t = (a.getAttribute("aria-label") || a.innerText || "").trim().toLowerCase();
      (m[t] = m[t] || new Set()).add(a.getAttribute("href"));
    }
    return Object.fromEntries(Object.entries(m).map(([k, v]) => [k, [...v]]));
  });
  const ambiguous = Object.entries(hrefByName).filter(([k, v]) => k && v.length > 1)
    .map(([k, v]) => ({ text: k, destinations: v.length }));
  const emptyLinks = links.filter((n) => !n).length;
  return { ...doc, landmarks, headings, heading_level_skips: skips, link_count: links.length,
    empty_link_names: emptyLinks, ambiguous_link_text: ambiguous };
}

async function settle(page) {
  // smooth scrolling: wait until scroll position is stable for 3 animation frames
  await page.evaluate(() => new Promise((res) => {
    let last = -1, same = 0, n = 0;
    const tick = () => {
      const p = scrollX + "," + scrollY;
      same = p === last ? same + 1 : 0; last = p; n++;
      if (same >= 3 || n > 120) res(); else requestAnimationFrame(tick);
    };
    requestAnimationFrame(tick);
  }));
}

async function keyboard(page, vp) {
  const steps = [];
  const seen = new Set();
  let trap = false;
  for (let i = 0; i < 120; i++) {
    await page.keyboard.press("Tab");
    await settle(page);
    const info = await page.evaluate(() => {
      const el = document.activeElement;
      if (!el || el === document.body) return null;
      const r = el.getBoundingClientRect();
      const cx = r.left + r.width / 2, cy = r.top + r.height / 2;
      const top = document.elementFromPoint(Math.max(0, Math.min(cx, innerWidth - 1)),
                                            Math.max(0, Math.min(cy, innerHeight - 1)));
      const cs = getComputedStyle(el);
      const key = el.tagName + "|" + (el.getAttribute("href") || "") + "|" + (el.id || "") +
        "|" + Math.round(r.top + scrollY) + "|" + Math.round(r.left + scrollX);
      return {
        key, tag: el.tagName.toLowerCase(), href: el.getAttribute("href"),
        text: (el.getAttribute("aria-label") || el.innerText || "").trim().slice(0, 60),
        in_viewport: r.bottom > 0 && r.top < innerHeight && r.right > 0 && r.left < innerWidth,
        obscured: !(top && (top === el || el.contains(top) || top.contains(el))),
        focus_visible_match: el.matches(":focus-visible"),
        outline: cs.outlineStyle + " " + cs.outlineWidth,
        // pad by outline width + offset (+ a margin for box-shadow rings) so offset outlines are captured
        box: (() => { const pad = Math.min(40, 8 + (parseFloat(cs.outlineWidth) || 0) +
                                           Math.max(0, parseFloat(cs.outlineOffset) || 0));
          const x = Math.max(0, r.left - pad + scrollX), y = Math.max(0, r.top - pad + scrollY);
          return { x, y, width: Math.min(r.width + 2 * pad, innerWidth),
                   height: Math.min(r.height + 2 * pad, innerHeight) }; })(),
      };
    });
    if (!info) { if (steps.length) break; else continue; }
    if (seen.has(info.key)) break;          // cycled back: no trap
    seen.add(info.key);
    // pixel test: focused vs blurred rendering of the same box
    let visible = null;
    if (info.box.width > 0 && info.box.height > 0) {
      const a = await page.screenshot({ clip: info.box, captureBeyondViewport: false });
      await page.evaluate(() => document.activeElement.blur());
      const b = await page.screenshot({ clip: info.box, captureBeyondViewport: false });
      visible = sha(a) !== sha(b);
      // restore focus without moving the tab sequence
      await page.evaluate((k) => {
        for (const el of document.querySelectorAll("a,button,input,select,textarea,[tabindex],summary")) {
          const r = el.getBoundingClientRect();
          const kk = el.tagName + "|" + (el.getAttribute("href") || "") + "|" + (el.id || "") +
            "|" + Math.round(r.top + scrollY) + "|" + Math.round(r.left + scrollX);
          if (kk === k) { el.focus({ preventScroll: true }); return; }
        }
      }, info.key);
    }
    delete info.box;
    steps.push({ ...info, focus_indicator_pixels_change: visible });
    if (i === 119) trap = true;
  }
  const first = steps[0] || null;
  let skip = { present: false };
  if (first && /skip/i.test(first.text) && (first.href || "").startsWith("#")) {
    const target = first.href.slice(1);
    skip = await page.evaluate((t) => {
      const el = document.getElementById(t);
      return { present: true, target: t, target_exists: !!el,
               target_is_main: !!el && (el.tagName === "MAIN" || el.getAttribute("role") === "main" ||
                                        !!el.closest("main")) };
    }, target);
  }
  return {
    viewport: vp.name, focusable_count: steps.length, possible_trap: trap,
    no_visible_focus: steps.filter((s) => s.focus_indicator_pixels_change === false).map((s) => s.text || s.href),
    obscured_when_focused: steps.filter((s) => s.obscured).map((s) => s.text || s.href),
    offscreen_when_focused: steps.filter((s) => !s.in_viewport).map((s) => s.text || s.href),
    skip_link: skip, order: steps.map((s) => `${s.tag}:${s.text || s.href}`),
  };
}

async function textSpacing(page) {
  // WCAG 1.4.12: flag only text-bearing elements whose clipped overflow GROWS when the
  // spacing override is applied (pre-existing decorative overflow is not a failure).
  const measure = () => page.evaluate(() => {
    const m = {};
    document.querySelectorAll("body *").forEach((el, i) => {
      const cs = getComputedStyle(el);
      if (!el.innerText || !el.innerText.trim()) return;
      if (!/(hidden|clip)/.test(cs.overflow + cs.overflowX + cs.overflowY)) return;
      m[i] = { tag: el.tagName.toLowerCase() + (el.className ? "." + String(el.className).split(" ")[0] : ""),
               ox: Math.max(0, el.scrollWidth - el.clientWidth), oy: Math.max(0, el.scrollHeight - el.clientHeight) };
    });
    return m;
  });
  const before = await measure();
  await page.addStyleTag({ content:
    "*{line-height:1.5!important;letter-spacing:.12em!important;word-spacing:.16em!important}" +
    "p{margin-bottom:2em!important}" });
  const after = await measure();
  const clipped = [];
  for (const [i, a] of Object.entries(after)) {
    const b = before[i] || { ox: 0, oy: 0 };
    if (a.ox > b.ox + 1 || a.oy > b.oy + 1) clipped.push(a.tag);
  }
  const hov = await page.evaluate(() => Math.max(0, document.documentElement.scrollWidth - innerWidth));
  return { clipped_elements: [...new Set(clipped)].slice(0, 20), horizontal_overflow_px: hov };
}

function linkAudit(hrefs) {
  const out = { fragment_missing: [], relative_missing: [], relative_markdown: [],
                relative_ok: 0, external_domains: {}, mailto_tel: 0 };
  for (const { href, idOk } of hrefs) {
    if (href.startsWith("#")) { if (href.length > 1 && !idOk) out.fragment_missing.push(href); continue; }
    if (/^(mailto|tel):/i.test(href)) { out.mailto_tel++; continue; }
    if (/^https?:\/\//i.test(href)) {
      const d = new URL(href).hostname; out.external_domains[d] = (out.external_domains[d] || 0) + 1; continue;
    }
    const clean = decodeURIComponent(href.replace(/[?#].*$/, ""));
    const abs = path.resolve(path.dirname(FILE), clean);
    const exists = fs.existsSync(abs) &&
      (fs.statSync(abs).isFile() || fs.existsSync(path.join(abs, "index.html")));
    if (!abs.startsWith(path.resolve(ROOT)) || !exists) out.relative_missing.push(href);
    else if (/\.md$/i.test(clean)) out.relative_markdown.push(href);
    else out.relative_ok++;
  }
  return out;
}

(async () => {
  const browser = await puppeteer.launch({ executablePath: "/usr/bin/google-chrome",
    headless: true, args: ["--no-sandbox", "--disable-gpu", "--font-render-hinting=none"] });
  const blocked = [];
  const result = { site: SITE, file_sha256: sha(fs.readFileSync(FILE)), viewports: {} };
  for (const vp of VIEWPORTS) {
    const page = await newPage(browser, vp, blocked);
    const r = {};
    r.reflow_overflow_px = await page.evaluate(() =>
      Math.max(0, document.documentElement.scrollWidth - innerWidth));
    if (vp.name !== "320") {
      const shot = await page.screenshot({ fullPage: true });
      fs.writeFileSync(path.join(OUT, `${SITE}-${vp.name}.png`), shot);
      r.screenshot_sha256 = sha(shot);
    }
    r.keyboard = await keyboard(page, vp);
    if (vp.name === "390") {
      result.screen_reader = await screenReaderView(page);
      const hrefs = await page.evaluate(() => [...document.querySelectorAll("a[href]")].map((a) => {
        const h = a.getAttribute("href");
        return { href: h, idOk: h.startsWith("#") ? !!document.getElementById(decodeURIComponent(h.slice(1))) : null };
      }));
      result.links = linkAudit(hrefs);
      result.motion = await page.evaluate(() => ({ animations_default: document.getAnimations().length }));
      await page.emulateMediaFeatures([{ name: "prefers-reduced-motion", value: "reduce" }]);
      result.motion.animations_reduced = await page.evaluate(() => document.getAnimations().length);
      const cdp = await page.createCDPSession();
      await cdp.send("Emulation.setEmulatedMedia", { features: [{ name: "forced-colors", value: "active" }] });
      const fc = await page.screenshot({ fullPage: true });
      fs.writeFileSync(path.join(OUT, `${SITE}-390-forced-colors.png`), fc);
      result.forced_colors_screenshot_sha256 = sha(fc);
      await cdp.send("Emulation.setEmulatedMedia", { features: [] });
      await page.emulateMediaFeatures([]);
      result.text_spacing_390 = await textSpacing(page);
      result.text = await page.evaluate(() => {
        const t = (document.querySelector("main") || document.body).innerText;
        const words = t.split(/\s+/).filter((w) => /[A-Za-z]/.test(w));
        const sentences = Math.max(1, (t.match(/[.!?](\s|$)/g) || []).length);
        const syl = (w) => Math.max(1, (w.toLowerCase().replace(/[^a-z]/g, "")
          .replace(/(?:[^laeiouy]es|ed|[^laeiouy]e)$/, "").replace(/^y/, "")
          .match(/[aeiouy]{1,2}/g) || []).length);
        const s = words.reduce((a, w) => a + syl(w), 0);
        return { main_words: words.length,
                 flesch_reading_ease: Math.round(206.835 - 1.015 * (words.length / sentences) -
                                                 84.6 * (s / Math.max(1, words.length))) };
      });
    }
    if (vp.name === "1365") {
      const p2 = await newPage(browser, vp, blocked);
      result.text_spacing_1365 = await textSpacing(p2);
      await p2.close();
    }
    result.viewports[vp.name] = r;
    await page.close();
  }
  result.blocked_network_requests = [...new Set(blocked)].sort();
  await browser.close();
  fs.writeFileSync(path.join(OUT, `${SITE}.json`), JSON.stringify(result, null, 2) + "\n");
  console.log(JSON.stringify({ site: SITE, ok: true }));
})().catch((e) => { console.error(e); process.exit(1); });
