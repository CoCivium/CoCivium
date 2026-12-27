# Forkable exemplar nodes R0: sites as working proof of pay-it-forward economics

Status: R0 design, steward direction 2026-12-27. Plain first, deep second.

## Plain version

Our sites (CoCivium.org, InSeed.com, CoPolitic.org and the CoSites family) should not just *describe* a fairer economy. Each one should *be* a small working example of it:

1. **Anyone can fork it from the page itself.** One button: "Make your own copy".
2. **Anyone can try changes for a week, in a sandbox,** without installing anything. After a week the sandbox resets. Before it resets, they can keep their version as their own site.
3. **Every copy can earn money if its maker wants.** We don't. We publish the payback options we *could* use, and leave them switched off on purpose. That shows the option exists without us taking it.
4. **Copies learn from each other** by publishing a small file saying what they changed, what they offer and what they accept. There's no central registry. Each node describes itself.
5. **Contributors other than us can swap paybacks or pay-forwards with each other**: money, time, credits, tokens, tax-recognised gifts, or nothing. We set the grammar, not the currency.

If these sites can't show a believable pay-it-forward loop at small scale, that's a finding, not a failure. It tells us the Civ2+ economics needs rethinking before the fronts deserve to look mature.

## Look global first (fork, then evolve)

| Need | Existing open pattern to fork | Note |
|---|---|---|
| Fork from the page | GitHub template repos plus "Use this template"; "Deploy to Netlify"/"Deploy to Cloudflare" buttons | Zero-install copy into the forker's own account |
| WYSIWYG editing of a static site | Decap CMS, Sveltia CMS, TinaCMS (Git-backed, open source) | Edits become commits on a branch, so nothing is lost |
| One-week sandbox per user | Branch preview deploys (Cloudflare Pages / Netlify previews) plus a scheduled Action that prunes branches older than 7 days | "Playground" = branch; "reset" = prune; "keep" = transfer to own fork |
| Funding and pay-forward | FUNDING.yml, Open Collective (transparent ledgers), Liberapay, GitHub Sponsors, Drips (dependency splits), Gitcoin-style quadratic funding | Payback recipes, displayed but disabled on our nodes |
| Non-money exchange | Timebanking (hOurworld), LETS / mutual credit (Sardex, Grassroots Economics) | Civars and other credits fit here |
| Recognising contribution | All Contributors spec, Hypercerts (impact claims), CONTRIBUTORS_R0 generic attribution | Credit without ranking |
| Self-describing nodes | `/.well-known/` files, WebFinger, ActivityPub actor documents | Matches our "no global registry" decision |

## The node card (federation grammar, R0)

Each site publishes `/.well-known/cocivium-node.json`:

```json
{
  "node": "cocivium.org",
  "forked_from": null,
  "license": {"code": "MIT", "content": "CC-BY-4.0"},
  "fork_here": "https://github.com/CoCivium/<repo>/generate",
  "sandbox": "https://play.cocivium.org",
  "offers_forward": ["free ebooks", "patterns", "mentoring by request"],
  "payback_options": [{"kind": "money", "via": "opencollective", "enabled": false},
                      {"kind": "civars", "enabled": false},
                      {"kind": "time", "enabled": false}],
  "accepts_from_others": "any or none",
  "upstream_learnings": "CHANGES_FOR_UPSTREAM.md",
  "contact": "see site"
}
```

`enabled: false` is the exemplar. It shows the lever is there and that this node chooses not to pull it. Forks may set `true` with no penalty. A fork that earns money is not a lesser node.

## Fairness to people who make new versions

- **Permissive licences** (MIT for code, CC BY 4.0 for content) so forks may sell services or versions. Attribution is the only ask.
- **No upstream tax.** Learnings flow back by invitation (`CHANGES_FOR_UPSTREAM.md`, pull requests), never by obligation.
- **No ranking by revenue or size.** "No scale is innocent" (queue 26d).
- **White-labelling is expected.** A fork may remove all CoCivium branding, except the licence's attribution line.

## The one-week playground (play.<domain>)

1. A visitor presses "Try changing this site". They sign in with GitHub, or with a guest code later.
2. A branch `play/<user>/<date>` is created, edited in a Git-backed CMS and previewed at its own URL.
3. On day 6 a notice says the playground resets tomorrow and asks whether to keep the version as their own site (one click transfers it to a fork in their account).
4. On day 7 a scheduled job prunes the branch. The default site is untouched throughout.

### Guard rails (must ship with it)

- Every playground page carries a fixed banner ("Sandbox copy, not an official site"), `noindex`, and its own subdomain per branch.
- No forms, scripts that collect input, or external embeds in playgrounds. This blocks phishing and spam abuse.
- Edits are rate-limited, and every change is a visible Git commit.
- A takedown path is one click for stewards.

## Economics questions the exemplars should test

1. Does anyone pay forward when payback is visibly optional? Measure contributions in, not page views.
2. Do forks that earn money still send learnings upstream?
3. Can non-money credits (time, civars) clear between nodes without a central ledger?
4. What breaks offline (local-first copies, paper receipts) or at scale?
5. Is economics needed at all for a node whose costs are near zero? If not, say so plainly. That's a result.

Each test reports honest numbers through the CoOomph+ / CoHUT+ receipts. No vanity metrics.

## Legal and regulatory flags (not advice; check before switching anything on)

- **Tokens or credits redeemable for money** may fall under money-services or securities rules (in Canada: FINTRAC for virtual-currency dealing, provincial securities regulators). Keep any token non-redeemable and non-transferable for cash unless counsel clears it.
- **"Tax obligation recognitions":** only registered charities can issue donation receipts in Canada. A corporation can record gifts and in-kind support, but can't promise tax relief to others. Say "recognition", never "receipt".
- **Personal data:** node cards and playgrounds collect none beyond sign-in. No contributor ledgers containing personal details are published.

## Build order (R0 → R1)

1. Add a licence to CoSites and the site repos. **CoSites currently has none**, so it can't legally be forked yet. This is Rick's licence choice; the recommendation is MIT plus CC BY 4.0.
2. Make each site repo a GitHub template, and add "Make your own copy" to every site footer.
3. Publish `/.well-known/cocivium-node.json` on each site, with payback options listed and disabled.
4. Pilot the playground on one site only (CoSites demo) with Decap or Sveltia CMS, branch previews and the 7-day prune.
5. Add a "pay it forward" page explaining why our payback options stay off. Invite the first forks between non-rick contributors.
6. After 30 days, review what actually happened and evolve.

## Steward decisions (Rick's)

- Licence for the site repos (recommended MIT plus CC BY 4.0).
- Which domain hosts the playground (suggested `play.cocivium.org`).
- Whether InSeed's account ever accepts paybacks. Default: no; it stays an exemplar of not exercising them.
