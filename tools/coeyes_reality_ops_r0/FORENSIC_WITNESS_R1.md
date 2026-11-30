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


## Participant-relative gesture feedback and opt-in rear-area safety

People have their own gestures. Leaning back may mean satisfaction for one participant, discomfort for another, or nothing particular. A **first-person self-report** is evidence of the participant's intended meaning at that moment. A separate, explicitly consented camera posture event can be associated by **declared same device/surface, same episode, and near time**. It remains a candidate relation: neither observer identity nor camera footage is independently authenticated by this policy. CoPsyche+ MUST NOT generalize from posture to emotion, sincerity, thoughts, psychiatric state, or what was read/understood on screen. The user can revise or reject the meaning without a biometric profile. No personal video or gesture training data is collected here.

An optional **rear-zone safety alert** is a distinct consented mode, not a by-product of being a CoSteward. Before a trial, select the real camera, calibrate one local field of view/zone with a privacy mask, obtain required household/bystander consent, display recording state, offer a visible pause/Stop, restrict quiet notifications, and verify no camera or microphone activation from the metadata fixture. Motion != person, person != threat, threat != certain danger. A real installation must measure false-positive nuisance alarms, false negatives, latency, bystander rights and foreground resource cost. No emergency calls, door control, recording beyond scope, remote sharing, or automatic person identification. A privacy shutter is a hard priority, though a closed shutter on one camera says nothing about other devices.

**Visual background and optics:** If a separately consented ten-minute video adapter is later approved, preserve relevant background context for continuity and controlled optical tests. A shimmer near an object could arise from warm-air refractive gradients, lighting, focus, compression or something unclassified; a webcam alone cannot confirm heat, thought, CoAura+ or CoEther+. Use background-only, fixed-light, focus/exposure-locked and repeat-view controls before interpreting a subtle visual pattern. No automatic physics or psychological claims.

**Prioritization:** first eliminate user-forced browser refresh/session relay through actual WorkID/CoBar recovery and independently verified receiver receipts. Second qualify low-cost privacy-safe incident metadata. Third consider explicit, private, performance-bounded screen-video replay. Fourth add optional camera/gesture/safety studies only when consent, provenance, Stop and measurable benefit justify them. More sensing is not more truth or more safety.


## Local-private video versus global commons derivatives (R1 preflight)

**Default:** Raw webcam/screen video stays private and local, with encryption, a bounded ten-minute circular retention policy, no remote sync, no automatic upload, no raw keystrokes, and no automatic model training. Incident-specific temporary *pinning* would be a separate time-limited lease requiring the participant's explicit approval and a visible expiry/delete path. A private on-premise CoStead/NAS receiver is a separately authorized recipient, not implicit permission to replicate all raw video.

**Independent export rail:** Original local footage -> locally computed derivative -> separate privacy and source-lineage review -> the participant's exact public preview -> third-party/bystander rights assessment -> explicit per-export destination and publication authorization -> independent recipient readback. The original stays private even if a derivative is approved. Public release, long-term archival, commercial reuse, and AI-training rights require distinct permissions. A later withdrawal request cannot guarantee deletion of already copied public media, which is why preview and pre-publication approval matter.

**Aggregate research:** An approved commons contribution could report generic error counts, opt-in use patterns, optical measurements or UX timing distributions, while removing identifiers and suppressing sparse categories. The synthetic R1 gate uses a *screening floor* of 20 observations per released cell; this is **not anonymity or differential privacy**, and it is no substitute for independent disclosure-risk review. Repeated publications can be combined to identify people even when individual tables appear safe. Real deployment would need study-level contribution bounds, cross-release risk accounting and, where appropriate, measured differential-privacy budgets.

**Modified clips:** Blurring a face alone does not anonymize voice, gait, clothing, household backgrounds, screen text, timing or location. A redacted demonstration is still a separate public-media proposal needing informed approvals from affected people and review of remaining reidentification pathways. Export cannot include the private raw video simply because someone selected a generic "share to commons" option.

**CoAura+/CoEther+ and CoPsyche+:** Scientific and symbolic hypothesis labels stay separate from measured pixel/time/lighting observations. No private psychological state or thought inference is included in generic data. Camera data may be useful for participant-confirmed gestures but does not by itself establish identity, happiness, comprehension or an unseen physical field.

**Implemented in this draft:** `media_custody_r1.py` is a pure Python **metadata policy adjudicator**, with `test_media_custody_r1.py` for synthetic export/retention/consent/identifiability challenges. A passing packet is only `INDEPENDENT_RECEIVER_REVIEW_CANDIDATE_NO_PUBLICATION`, never a send or upload. It does **not** encrypt, store, delete, deidentify, anonymize, record, export, train, contact people or query a real camera. No local receiver ACK or X2 video-ring deployment is claimed.

Next eligible real acceptance remains limited: consented, short, X2-safe local buffer with proven Stop and automatic expiry, measured performance against no recording, and independent local readback. Actual commons export requires a later separate, explicit and reviewable user action.

Rails: `RAW_PRIVATE_NE_COMMONS`, `AGGREGATION_NE_ANONYMITY`, `BLUR_NE_DEIDENTIFICATION`, `CONSENT_ONCE_NE_ANY_FUTURE_USE`, `PUBLICATION_NE_TRAINING_LICENSE`, `HASH_NE_AUTHENTICITY`, `CANDIDATE_NE_RELEASE`, `SOURCE_POLICY_NE_INSTALLED_RECORDER`.
