# FU current-source reproducible QA | 2026-12-11

**Public review evidence, not release or human acceptance.** Existing application and cold-reader sources are unchanged. The four files are the exact previously executed scripts and original results, not new test runs.

## Pins and provenance

- index.html: Git blob b7c41c132db55f2d045a63286fd6633ea13c2cbd, SHA-256 ae43be4280f5417450289c73f5fef69e7102c79cafdde20faf8d6e6833780c3a.
- cold_reader.py: Git blob 4917be280a2fbff15a7c6058770174d0b0ed4bcd, SHA-256 e3b8ae770e9524b96ba1a9ee10437d82c91d82a8225b98cc197e41d08a502c82.
- Both source blobs verified at candidate parent 6942a1dfa65807a174b447361f255ec316c13bdd. The HTML is byte-identical to the previously qualified preservation patch.

| Evidence | SHA-256 | Observed scope |
|---|---|---|
| [Composition script](../../exit_closure_composition_r1.cjs) | a09d78abdf61cd99203750a15aa609012cec9a8e3406d972c136eab4f1aa7540 | 36 retained named checks plus eight |
| [Original composition result](EXIT_CLOSURE_COMPOSITION_R1.json) | 571e91b1736c91a3281bc3b3989eddbcaeda1a137fe1dc26a776fdf0205e7fe7 | 44/44; 11 downloads; 20 cold-reader processes |
| [Keyboard/AX script](../../keyboard_ax_r0.cjs) | 0e230e1a09689caaf5604d11f1fc97acdee58429aad007a7bb9058326c86637c | Actual keyboard and Chromium accessibility tree |
| [Original keyboard/AX result](KEYBOARD_AX_R0.json) | da25b8398a4b5eca3760492a7ddf584ec847f983425348678735578a02b5b8ee | 29/29; two downloads |

See [composition report](https://github.com/CoCivium/CoCivium/pull/544#issuecomment-7633409315), [byte-exact public recovery supplement](https://github.com/CoCivium/CoCivium/pull/544#issuecomment-7633440790), [keyboard/AX report](https://github.com/CoCivium/CoCivium/pull/544#issuecomment-7635136095). The earlier displayed composition code experienced Unicode transport drift; these repository files use the exact executed bytes. Historical exit_closure_r0.cjs and its pre-repair pin remain intact.

## Run

Use a disposable environment with installed Node, Puppeteer, Edge, Firefox and Python. Set FU_EDGE_EXE, FU_FIREFOX_EXE, FU_PYTHON and optional FU_PUPPETEER to the relevant executable/module paths. From examples/fu_portable_work_r0:

```text
node exit_closure_composition_r1.cjs
node keyboard_ax_r0.cjs index.html
```

Both scripts refuse source-pin drift and launch temporary profiles. Capture new stdout separately; retain original result files. The composition suite ran on Edge 157.0.4341.60 and Firefox 160.0.1, the keyboard suite on Edge 157.0.4341.60 at 390x844, on one Windows host. Random WorkIDs, clocks and export hashes may differ on replay. The keyboard test opens the file chooser with Enter, then automation supplies its fictional path. Counts overlap other suites; do not sum them as independent users or certification.

## Next human review (not yet performed)

Use fictional work and a downloaded copy of the exact pinned HTML. No login, model or private research data. A willing reviewer can create a short research draft, export it, make a correction, choose Keep rather than replace, then recover the exported copy on a separately authorized device. Compare with a plain notes/file workflow where appropriate. Record whether controls were discoverable without coaching, work was recoverable, Clear/Export/ACK understood, and exit voluntary. Record active time, assistance, errors and barriers, not raw personal content. With consent, record actual browser/device and assistive technology. Automated keyboard/AX checks do not establish screen-reader usability. Formal participant research requires appropriate ethics and consent before recruitment or collection.

## Boundaries

No new model, receiver, storage, scheduler, authority, deployment, CI configuration or release. Existing owner and review PR retain authority. Human/assistive-technology acceptance, independent-device recovery, independent receiver-origin proof and OS-wide network audit remain open. Merely seeing a file is not test execution or integration.

LOCAL_IS_NOT_LANDED; VALIDATION_IS_NOT_ACCEPTANCE; NO_RECEIVER_PICKUP_WITHOUT_EXACT_READPROOF; NO_INTEGRATION_COEX_CANON_RUNTIME_OR_PUBLIC_INFERENCE; HASHING_IS_NOT_SEMANTIC_INGESTION; DISCOVERED_SET_IS_NOT_COMPLETE_HISTORY.
