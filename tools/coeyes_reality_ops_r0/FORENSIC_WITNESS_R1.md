# CoEyes+ R1 | human-plus-machine forensic witness ring

**Current state:** candidate source in existing [CoEyes+ PR #373](https://github.com/CoCivium/CoCivium/pull/373). Synthetic event adjudication and no-sensor policy fixture ONLY. **No** screenshot, camera, microphone, motion, face, keystroke, browser, X2 recorder, storage daemon, upload, identity matching or CoBar change was activated by this PR.

## Product promise

When a browser stops rendering or a background worker stalls, reveal an **honest time-bounded joint witness**: what the participant experienced, what a consented UI/window observer recorded, what the process/receiver reported, and what was not observed. Make an interruptible 10-minute timeline available in CoBar/CoOrb later, rather than forcing the participant to operate 50 tabs as the logging system.

**The human is a first-class source.** A report that a click did nothing is direct evidence of experienced UX failure, even if every process health probe says PASS. The report alone does not authenticate the speaker, identify the responsible OS process, or prove root cause. The machine's source-labelled state is likewise not authoritative until independently tied to an actual observer.

## Three layers, not one magical camera

1. **Default-ready metadata witness:** foreground keyboard/mouse continue normally. At most record opt-in active/idle *transitions*, app-visible freshness, incident-class labels, process/window-health identifiers, bounded receiver events. Never raw key presses, cursor trails, passwords, clipboard, text messages, URLs, contact names or private screenshots. This source-only R1 *does not implement a live watcher*.
2. **Optional 10-minute private video ring, future adapter:** for explicitly allowlisted screen surfaces only, using on-device buffered segments and sensitive-window masking. FIFO evicts oldest first; user playback can navigate newest-first (LIFO review) or chronologically. Freeze-triggered pinning is a separate short-lived local lease with review and deletion controls, not unlimited indefinite retention. Real video duration, frame rate, CPU/GPU pressure, encryption, third-party content redaction, storage quota and consent indicator still require implementation and validation. This source has **no movie or frame capture**.
3. **Optional face/presence witness, separate camera permission:** a consenting participant may elect a short private visual witness. A face image may help a human review who seems physically present, but is **not** passkey/account authentication or proof that someone was not an impersonator. Facial expressions can offer context when the participant supplies their own interpretation; they cannot reliably reveal private thoughts, intent or truthfulness. No covert emotion profiling, face matching, silent enrollment, or biometric training dataset. Third parties in view need consent or exclusion.

**ARMED is not recording:** `READY_NO_SENSOR_ACCESS` opens no camera and cannot detect motion. Actual motion detection requires an **active camera session** with visible indicator, explicit participant and bystander consent, bounded local processing and an accessible Stop. Microphone recording has a separate gate and should normally remain OFF. No optical or acoustic sensor is forced ON from a general project assent.

## Exact testable source boundaries

`forensic_ring_r1.py` takes one **synthetic metadata packet**. It validates a fixed ten-minute horizon, finite source/event budgets, duplicate collision handling, chronological ordering, FIFO eviction, caller-declared surface/episode identity and a 120-second cross-witness correlation window. It emits one redacted metadata projection, a SHA-256 digest of that projection, and explicit nonclaims. Neither observer identity nor hash is independently authenticated. The allowed event schema rejects unrecognized fields, notably raw personal content.

A report of render freeze on `X1_ChatA / incident_1` **must not** be corroborated with a UI alert on `X2_ChatA / incident_1`, another session or an unrelated time. This matters because the recent human browser-refresh report did not establish which exact browser host or process failed. It is recorded as human UX evidence, not as a claimed X2 failure.

The policy fixture rejects disabling keyboard/mouse, logging raw keys, extending the ten-minute retention, storing unbounded events, cloud upload, missing auto-expiry, motion detection with an idle camera, unsupported consent/sensitive-screen masking, face-only authentication, and attempted facial thought-reading. Successful validation permits a **candidate packet only**, not actual sensor access, real consent authentication or any effect.

## Why no automatic camera latch today

The system does not have source-proven independent consent for continuous recording, real bystander handling, encrypted on-device rolling-video custody, live Stop/retention enforcement, or an X2 current process budget. An additional recorder could itself worsen the responsiveness problems being investigated. Sensor permissions and visible state must be scoped to the user's chosen device and session, not inferred from an apostrophe, CoSteward role or broad conceptual approval.

## Existing owners and next acceptance

- [#373 CoEyes+/CoDesktop](https://github.com/CoCivium/CoCivium/pull/373): evidence differentiation, no-actuation source tests. Do not mint a second source of truth.
- [#357 CoEyes event-driven selector](https://github.com/CoCivium/CoCivium/pull/357): bounded observer budgets/quiet feedback. Reuse as an independent donor, not a new daemon.
- [#453 Native CoBar acceptance](https://github.com/CoCivium/CoCivium/issues/453): one quiet replayable incident preview, user Stop, independent readback; no hidden browser takeover.
- [#178 browser continuity](https://github.com/CoCivium/CoCivium/issues/178) and [#181 X2 foreground failures](https://github.com/CoCivium/CoCivium/issues/181): actual renderer and OS attribution.

**First real proof, only after explicit on-device permission:** compare one native observer with and without metadata capture, prove near-zero foreground impact, then deliberately freeze a *synthetic* window. Verify timestamp relation, event buffer eviction, no key/clipboard/password/raw-chat collection, a reversible incident checkpoint, Stop/expiry, and separate readback after a refresh. Optional visual-video and camera pilots each require their own privacy, security, bystander and retention acceptance. Never auto-upload evidence or reuse it for model training without informed opt-in.

`WITNESS_NE_AUTHENTICATED_PERSON | FACE_NE_ACCOUNT_PASSKEY | EXPRESSIONS_NE_THOUGHTS | ARMED_NE_RECORDING | MOTION_DETECTION_REQUIRES_ACTIVE_SENSOR | VIDEO_NE_RECEIVER_ACK | HUMAN_OBSERVATION_NE_OS_CAUSE | STATIC_SCREENSHOT_NE_LIVE_STATE | LOCAL_HASH_NE_INDEPENDENT_ANCHOR | OBSERVING_NE_ACTUATING`.
