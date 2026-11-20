#!/usr/bin/env node
// W08 C4-J13: independent (non-axe) source-browser falsification of pinned flagship candidates.
// Usage: node independent_browser_check.cjs CHROME_PATH OUT_DIR name=ROOT:ENTRY [name=ROOT:ENTRY ...]
// Serves ROOT on 127.0.0.1 only, blocks and logs every off-host request, and runs its own checks at
// 320/390/1365 CSS px. Read-only on sources. Not hosted-domain, human, or assistive-tech acceptance.
'use strict';
const http = require('http');
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');
const puppeteer = require('puppeteer-core');

const VIEWPORTS = [320, 390, 1365];
const TYPES = { '.html': 'text/html; charset=utf-8', '.css': 'text/css', '.js': 'text/javascript',
  '.json': 'application/json', '.svg': 'image/svg+xml', '.png': 'image/png', '.jpg': 'image/jpeg',
  '.jpeg': 'image/jpeg', '.webp': 'image/webp', '.ico': 'image/x-icon', '.txt': 'text/plain',
  '.woff2': 'font/woff2', '.xml': 'application/xml', '.md': 'text/plain' };

function serve(root) {
  const misses = [];
  const srv = http.createServer((req, res) => {
    const u = decodeURIComponent(new URL(req.url, 'http://x').pathname);
    let p = path.normalize(path.join(root, u));
    if (!p.startsWith(path.normalize(root))) { res.writeHead(403); return res.end(); }
    if (fs.existsSync(p) && fs.statSync(p).isDirectory()) p = path.join(p, 'index.html');
    if (!fs.existsSync(p)) { misses.push(u); res.writeHead(404); return res.end(); }
    res.writeHead(200, { 'content-type': TYPES[path.extname(p).toLowerCase()] || 'application/octet-stream' });
    fs.createReadStream(p).pipe(res);
  });
  return new Promise(r => srv.listen(0, '127.0.0.1', () => r({ srv, port: srv.address().port, misses })));
}

// Runs inside the page.
function audit() {
  const vis = el => { const s = getComputedStyle(el); const r = el.getBoundingClientRect();
    return s.display !== 'none' && s.visibility !== 'hidden' && +s.opacity > 0 && r.width > 0 && r.height > 0; };
  const parse = c => { const m = c && c.match(/rgba?\(([^)]+)\)/); if (!m) return null;
    const p = m[1].split(/[ ,/]+/).filter(Boolean).map(Number); return [p[0], p[1], p[2], p.length > 3 ? p[3] : 1]; };
  const lum = ([r, g, b]) => { const f = v => { v /= 255; return v <= 0.03928 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4; };
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b); };
  const blend = (top, bot) => { const a = top[3]; return [0, 1, 2].map(i => top[i] * a + bot[i] * (1 - a)).concat(1); };
  const sel = el => { let s = el.tagName.toLowerCase(); if (el.id) s += '#' + el.id;
    else if (el.className && typeof el.className === 'string') s += '.' + el.className.trim().split(/\s+/).slice(0, 2).join('.');
    return s; };
  function effectiveBg(el) {
    const stack = [];
    for (let n = el; n && n.nodeType === 1; n = n.parentElement) {
      const s = getComputedStyle(n);
      if (s.backgroundImage && s.backgroundImage !== 'none') return null;
      const c = parse(s.backgroundColor); if (c && c[3] > 0) stack.push(c);
      if (c && c[3] >= 1) break;
    }
    let bg = [255, 255, 255, 1];
    for (let i = stack.length - 1; i >= 0; i--) bg = blend(stack[i], bg);
    return bg;
  }
  const out = { innerWidth, scrollWidth: document.documentElement.scrollWidth };
  out.lang = document.documentElement.getAttribute('lang');
  out.title = document.title;
  out.viewportMeta = !!document.querySelector('meta[name=viewport]');
  out.noindex = !!document.querySelector('meta[name=robots][content*=noindex]');
  const hs = [...document.querySelectorAll('h1,h2,h3,h4,h5,h6')].filter(vis).map(h => +h.tagName[1]);
  out.h1 = hs.filter(l => l === 1).length;
  out.headingSkips = hs.reduce((a, l, i) => (i && l > hs[i - 1] + 1 ? a.concat(`h${hs[i - 1]}->h${l}`) : a), []);
  out.landmarks = { main: document.querySelectorAll('main,[role=main]').length,
    nav: document.querySelectorAll('nav,[role=navigation]').length,
    header: document.querySelectorAll('header').length, footer: document.querySelectorAll('footer').length };
  const firstFocusable = document.querySelector('a[href],button,input,select,textarea,[tabindex]:not([tabindex="-1"])');
  out.skipLink = !!(firstFocusable && firstFocusable.tagName === 'A' && /^#/.test(firstFocusable.getAttribute('href') || '')
    && document.querySelector('main,[role=main]'));
  out.overflowing = [...document.querySelectorAll('body *')].filter(e => vis(e) && e.getBoundingClientRect().right > innerWidth + 1)
    .slice(0, 6).map(e => ({ el: sel(e), right: Math.round(e.getBoundingClientRect().right) }));
  out.imgNoAlt = [...document.querySelectorAll('img')].filter(i => !i.hasAttribute('alt')).map(sel);
  // contrast
  const fails = [], inconclusive = []; let checked = 0;
  for (const el of document.querySelectorAll('body *')) {
    if (!vis(el)) continue;
    const own = [...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim());
    if (!own) continue;
    const s = getComputedStyle(el); const fg = parse(s.color); const bg = effectiveBg(el);
    if (!fg) continue;
    if (!bg) { inconclusive.push(sel(el)); continue; }
    const f = blend(fg, bg); const L1 = lum(f), L2 = lum(bg);
    const ratio = (Math.max(L1, L2) + 0.05) / (Math.min(L1, L2) + 0.05);
    const px = parseFloat(s.fontSize), bold = +s.fontWeight >= 700;
    const need = (px >= 24 || (bold && px >= 18.66)) ? 3 : 4.5; checked++;
    if (ratio + 1e-9 < need) fails.push({ el: sel(el), ratio: +ratio.toFixed(2), need,
      text: [...el.childNodes].filter(n => n.nodeType === 3).map(n => n.textContent.trim()).join(' ').slice(0, 50) });
  }
  out.contrast = { checked, fails, inconclusive: inconclusive.slice(0, 8), inconclusiveCount: inconclusive.length };
  // target size (WCAG 2.2 2.5.8, 24x24; inline-in-sentence links exempt)
  const targets = [...document.querySelectorAll('a[href],button,input:not([type=hidden]),select,textarea,[role=button]')]
    .filter(vis).map(el => ({ el, r: el.getBoundingClientRect() }));
  const small = [];
  for (const t of targets) {
    const { el, r } = t;
    if (r.width >= 24 && r.height >= 24) continue;
    const s = getComputedStyle(el);
    const inline = s.display === 'inline' && el.parentElement &&
      (el.parentElement.textContent.trim().length > el.textContent.trim().length + 3);
    if (!inline) small.push(t);
  }
  // Spacing exception: a 24px-diameter circle centred on the undersized target must not
  // intersect another target's box or another undersized target's circle.
  const cen = r => [r.left + r.width / 2, r.top + r.height / 2];
  const circleHitsRect = ([cx, cy], r) => { const dx = cx - Math.max(r.left, Math.min(cx, r.right));
    const dy = cy - Math.max(r.top, Math.min(cy, r.bottom)); return dx * dx + dy * dy < 144; };
  const cls = small.map(t => {
    const c = cen(t.r);
    const hit = targets.some(o => o !== t && !o.el.contains(t.el) && !t.el.contains(o.el) && circleHitsRect(c, o.r)) ||
      small.some(o => o !== t && Math.hypot(...cen(o.r).map((v, i) => v - c[i])) < 24);
    return { el: sel(t.el), w: Math.round(t.r.width), h: Math.round(t.r.height),
      text: t.el.textContent.trim().slice(0, 30), sc258: hit ? 'FAIL' : 'PASS_SPACING_EXCEPTION' };
  });
  out.smallTargets = cls.slice(0, 10); out.smallTargetCount = cls.length;
  out.targetSize258Fails = cls.filter(c => c.sc258 === 'FAIL');
  // links
  const links = [...document.querySelectorAll('a[href]')].map(a => a.getAttribute('href'));
  out.brokenAnchors = links.filter(h => /^#./.test(h) && !document.getElementById(decodeURIComponent(h.slice(1))));
  out.relativeLinks = [...new Set(links.filter(h => !/^(#|[a-z]+:|\/\/)/i.test(h)))];
  out.externalHosts = [...new Set(links.filter(h => /^https?:\/\//i.test(h)).map(h => new URL(h).host))].sort();
  out.insecureLinks = links.filter(h => /^http:\/\//i.test(h));
  out.animations = document.getAnimations ? document.getAnimations().length : null;
  const vh = innerHeight; const fold = [];
  const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  for (let n; (n = w.nextNode());) { const t = n.textContent.trim(); if (!t || !n.parentElement || !vis(n.parentElement)) continue;
    const r = n.parentElement.getBoundingClientRect(); if (r.top < vh && r.bottom > 0) fold.push(t); }
  out.aboveFoldText = fold.join(' ').replace(/\s+/g, ' ').slice(0, 420);
  return out;
}

async function tabFocus(page, n) {
  const res = [];
  const base = await page.evaluate(() => {
    window.__w08 = new Map();
    for (const e of document.querySelectorAll('a[href],button,input:not([type=hidden]),select,textarea,[tabindex]'))
      { const s = getComputedStyle(e); window.__w08.set(e, [s.outlineStyle, s.outlineWidth, s.boxShadow, s.backgroundColor, s.color, s.borderColor, s.textDecorationLine].join('|')); }
    return window.__w08.size;
  });
  for (let i = 0; i < n; i++) {
    await page.keyboard.press('Tab');
    const r = await page.evaluate(() => {
      const e = document.activeElement; if (!e || e === document.body) return null;
      const s = getComputedStyle(e);
      const now = [s.outlineStyle, s.outlineWidth, s.boxShadow, s.backgroundColor, s.color, s.borderColor, s.textDecorationLine].join('|');
      const outline = s.outlineStyle !== 'none' && parseFloat(s.outlineWidth) > 0;
      const r = e.getBoundingClientRect();
      return { tag: e.tagName.toLowerCase(), text: (e.textContent || e.value || '').trim().slice(0, 30),
        visible: outline || (window.__w08.has(e) && window.__w08.get(e) !== now),
        onscreen: r.bottom > 0 && r.top < innerHeight && r.right > 0 && r.left < innerWidth };
    });
    if (!r) break;
    res.push(r);
  }
  return { base, tabbed: res.length, invisibleFocus: res.filter(r => !r.visible), offscreenAfterFocus: res.filter(r => !r.onscreen).length };
}

(async () => {
  const [chrome, outDir, ...targets] = process.argv.slice(2);
  fs.mkdirSync(path.join(outDir, 'shots'), { recursive: true });
  const browser = await puppeteer.launch({ executablePath: chrome, headless: true,
    args: ['--no-sandbox', '--disable-gpu', '--no-first-run', '--disable-background-networking'] });
  const report = { schema: 'CoW08.IndependentBrowserCheck.R0', chrome: await browser.version(), viewports: VIEWPORTS, sites: {} };
  for (const t of targets) {
    const [name, spec] = t.split('='); const [root, entry] = spec.split(':');
    const html = fs.readFileSync(path.join(root, entry));
    const { srv, port, misses } = await serve(root);
    const site = { entry, entry_sha256: crypto.createHash('sha256').update(html).digest('hex'),
      sourceLeaks: [...new Set((html.toString().match(/[A-Za-z]:\\\\?[A-Za-z0-9_]|\\\\\\\\[A-Za-z]|\/Users\/[A-Za-z]|\/home\/[a-z]+\//g) || []))],
      runs: {} };
    for (const vw of VIEWPORTS) {
      const page = await browser.newPage();
      const blocked = [], consoleErrors = [];
      await page.setRequestInterception(true);
      page.on('request', r => { const u = new URL(r.url());
        if (u.hostname === '127.0.0.1' || u.protocol === 'data:') r.continue(); else { blocked.push(u.host || u.protocol); r.abort(); } });
      page.on('console', m => { if (m.type() === 'error') consoleErrors.push(m.text().slice(0, 160)); });
      page.on('pageerror', e => consoleErrors.push(('pageerror: ' + e.message).slice(0, 160)));
      await page.emulateMediaFeatures([{ name: 'prefers-reduced-motion', value: 'reduce' }]);
      await page.setViewport({ width: vw, height: vw < 800 ? 844 : 900, deviceScaleFactor: 1 });
      const resp = await page.goto(`http://127.0.0.1:${port}/${entry}`, { waitUntil: 'networkidle0', timeout: 30000 });
      const a = await page.evaluate(audit);
      a.httpStatus = resp.status();
      a.relativeLinkStatus = {};
      for (const rel of a.relativeLinks.slice(0, 40)) {
        a.relativeLinkStatus[rel] = await page.evaluate(async (u) => { try { const r = await fetch(new URL(u, location.href), { method: 'GET' }); return r.status; } catch (e) { return 'ERR'; } }, rel);
      }
      a.focus = await tabFocus(page, 40);
      a.blockedOffHostRequests = [...new Set(blocked)];
      a.consoleErrors = consoleErrors;
      if (vw !== 320) {
        const f = path.join(outDir, 'shots', `${name}-${vw}.png`);
        await page.screenshot({ path: f, fullPage: true });
        a.screenshot = { file: `shots/${name}-${vw}.png`, sha256: crypto.createHash('sha256').update(fs.readFileSync(f)).digest('hex') };
      }
      site.runs[vw] = a; await page.close();
    }
    site.missingLocalResources = [...new Set(misses)];
    report.sites[name] = site; srv.close();
    process.stderr.write(`done ${name}\n`);
  }
  await browser.close();
  fs.writeFileSync(path.join(outDir, 'INDEPENDENT_BROWSER_CHECK_R0.json'), JSON.stringify(report, null, 2) + '\n');
})().catch(e => { console.error(e); process.exit(2); });
