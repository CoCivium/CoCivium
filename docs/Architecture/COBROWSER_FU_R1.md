# CoBrowser for FU, R1 (27 December 2026)

*Steward direction: FU needs its own open-source browser, sometimes headless, building on the CoBrowser priors, which also tried to fix DOM problems an FU future runs into. CoBrowser could become FU's default for some uses, and an onramp: something found about us in a mainstream browser can be passed into CoBrowser. Builds on COBROWSER_COORB_CONTINUITY_R0 and COBROWSER_RENDERER_SUBSTITUTION_R0 (Oct 2026).*

## Kept from the priors

**CoBrowser is a continuity shell, not a new rendering engine** (prior rule COBROWSER_NE_NEW_BROWSER_ENGINE). Building a browser engine is the Ollama-fork mistake at ten times the size. CoBrowser reuses mature engines, observes only surfaces the person has authorised, and never takes provider identity or credentials.

## Three lanes

| Lane | What | Engine (look global first) | Status |
|---|---|---|---|
| **1. Headless reading** | FU reads, checks and extracts from pages with no window: site audits, citation checks, release-page checks | **Lightpanda**: open source (AGPL-3.0), built for AI agents, not a Chromium fork, speaks the Chrome DevTools Protocol so Playwright/Puppeteer scripts work; 1.0 shipped 2 Oct 2026. **Fallback:** Chromium through Playwright for pages Lightpanda can't handle yet | To pilot: run today's 41-domain site probe through both and compare |
| **2. Visible CoBrowser** | A window the person sees when FU needs them: sign-ins, approvals, reading together | An existing engine through a WebView/Chromium host, with the CoBrowser continuity shell on top (session receipts, what FU saw, what it did) | Prior design; build after lane 1 |
| **3. Handoff onramp** | From Chrome, Edge or Firefox: "Open in CoBrowser", or "Ask FU about this page" | A small open-source browser extension plus a registered `cobrowser://` link. With FU installed, it hands the address to FU's front door on this computer. Without FU, it opens an honest page explaining what FU is, with the download | Design only |

## Guard rails for the handoff (lane 3)

- **Only a person's click starts a handoff.** No page script can trigger one.
- **Only the address and the person's note travel.** Never cookies, passwords or form data.
- **FU's local front door accepts a handoff only with a per-install secret,** so other websites can't send commands to it.
- **FU shows what arrived and asks before doing anything with side effects.**
- **The extension is the onramp:** it's visible, removable and does nothing in the background.

## Why it matters

- **FU stops borrowing people's browsers** for its own work. The headless lane runs without disturbing the person.
- **"Ask your AI, then ask an IA" gets a button.** A reader on any site can hand a page to FU and compare.
- **DOM problems become FU's to fix, in the open.** Lane 1 is where FU logs pages it can't read, which feeds CoGap 2 (grounding).

## Licence note

Running Lightpanda unmodified as a separate program alongside FU is ordinary use. If CoCivium ever distributes a modified Lightpanda, AGPL-3.0 requires publishing the source of those changes, which fits our open approach anyway.

## Next steps

1. **Pilot lane 1 on X2:** install Lightpanda (no admin rights needed), and run the 41-domain site probe through Lightpanda and through Playwright-Chromium. Compare success, speed and errors, and keep the receipts.
2. If the pilot passes, make headless reading an FU capability used by the overnight lane (site audits, release-page checks).
3. Design the lane 3 extension with the guard rails above. Have it reviewed before anything is published to an extension store.
