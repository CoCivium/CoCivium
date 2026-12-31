# Eleven addresses that don't open (R0)

*Checked 31 December 2026. The work order for one visit to GoDaddy and Cloudflare. rick has said that an AI may do it through his own signed-in browser. He signs in; it never sees the password.*

**First, in each account: photograph the settings as they are.** Change one address, check it from outside, then do the rest. Touch nothing about email (MX, SPF, DKIM), renewals, contacts, locks or nameservers.

| Address | Send it to |
|---|---|
| rickpublic.com | https://rickpublic.substack.com |
| godspawn.com | https://godspawn.org, and nowhere else. No mention of rick or CoCivium |
| copolitic.com | https://copolitic.org |
| blabex.com | https://blabex.org |
| beaxa.com | https://beaxa.org |
| entment.com | https://entment.org |
| groupbuild.org, groupbuild.com | https://cocivium.github.io/CoAcademy/groupbuild/ |
| startupsboard.com | https://cocivium.github.io/CoAcademy/fronts/startupsboard.com/ |
| whyhead.com, wihead.com | https://cocivium.github.io/CoAcademy/fronts/whyhead.com/ and `/wihead.com/` |

All eleven names are looked after at GoDaddy. **Use temporary forwarding (302), not permanent (301)**, so that browsers don't remember it when the doorman takes over.

**cocivia.org: DONE, 31 December, 17:31.** One temporary redirect rule at Cloudflare, *Home page to CoCivia (temporary)*, sends the home page only to [CoCivia's page](https://cocivium.github.io/CoAcademy/cocivia/). Checked from X2. The old site is still behind it, untouched. To undo: switch the rule off.

**Done when** each opens over https, from a computer that isn't ours, without a warning.
