# FU / CoGuardian | Truthful cadence status R0

**State:** public experimental fixture candidate. Not a live monitor, product release, proof of sustained health, CoEx, governance decision, or independent receiver pickup. Related to [FU owner issue #541](https://github.com/CoCivium/CoCivium/issues/541), [portable walk-away benchmark PR #540](https://github.com/CoCivium/CoCivium/pull/540) and [human–AI challenge bench PR #539](https://github.com/CoCivium/CoCivium/pull/539). No competing runtime, scheduler, status service or FU owner is created.

A status UI can become misleading when its strict evidence-freshness threshold is shorter than the existing task's schedule. For example, a **five-minute** nominal Guardian interval and a **two-minute** strict verification window are not logically equivalent. From 121 to 300 seconds after a successful sample, the strict status should still be **unverified**, but the UI can truthfully say *the last scoped check passed within the nominal cadence* with a prominent caveat that **ongoing health has not been proven**.

## Try the offline fixture

```sh
python3 -B guard.py
python3 -O -B guard.py
```

Only Python 3 stdlib is needed; no provider/model credentials, network, external service, accounts, real user data, files written, or domain registration. Self-tests cover strict and cadence boundary ages; stale, future, failed, mismatched task, extraneous authority fields and no-ACK cases. Each run emits compact JSON with a pass/fail count.

`classify` operates only on a **synthetic, caller-asserted** `source_verified` field. It does not authenticate a source, scheduled task, timestamp, cryptographic signature, callback, or receiver. A production integration needs those separately verified and pinned. This is a deterministic **presentation rule**, not a real Guardian health monitor.

| Observation | Strict source evidence | Bounded last scoped sample | Continuous health | External-effect authority |
| --- | --- | --- | --- | --- |
| 120 s since scoped PASS | Current | Passed in cadence | Not proven | None |
| 121–300 s since scoped PASS | Unverified | Passed in cadence | Not proven | None |
| More than 300 s | Unverified | Unverified / outside cadence | Not proven | None |
| Forged, future, failed or wrong-source sample | Unverified | Unverified | Not proven | None |

## Why FU should care

- **CoUX+ / CoBF+:** Avoid equating a stale rendering claim with a failed worker, or a passing last sample with uninterrupted operation. Show one truthful state, let users inspect evidence, and make corrective actions reversible.
- **CoWalkAway+ / CoFicus+:** The same *status semantics* should travel with a portable work packet when the model, UI, machine or provider changes. Carry explicit source revisions and evidence boundaries, not asserted ACKs.
- **CoGuardian+ / CoEvo+:** A component can propose an improved projector and run local comparisons, but cannot adopt itself, seize permissions, remove exit controls or claim independent recovery merely because a fixture passes.
- **CoTheoryAll+ / CoAcademia:** Separate observed measurement, inference, confidence, falsifier, and a controlled hypothesis. A green badge does not demonstrate a scientific finding.
- **G_dSide+ / CoPayForward+:** Reliability and successful voluntary exit matter more than captive user minutes or repeated low-value activity. Resource costs and neglected work remain candidates for plural, revocable, evidence-bound prioritization, not objective moral mandates.

## Required next proof

1. Reproduce the timing mismatch on a separately operated implementation with an independently measured schedule and source-freshness threshold.
2. Perform a blind before/after comprehension and correction-burden test: do people better distinguish *last successful observation*, *fresh source evidence* and *continuous health*?
3. Separately prove receiver-origin exact readproof for any exported FU state; this test says nothing about pickup, integration or current permission.

**Nonclaims:** No live Windows/X2 changes, no sustained health, no model quality, no permission to take actions, no standalone FU product, no availability promise, no verified mirror, no canon promotion, no independent acceptance.
