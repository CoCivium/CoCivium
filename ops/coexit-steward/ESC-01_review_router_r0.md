# ESC-01 frontier review of router.r0-draft.yaml (claude-sonnet-5-5 via gateway r1)

1. **Enforce `never_send` technically, not just declaratively.** Add a pre-egress filter (secret-pattern scanning, path and tag matching, redaction) that runs after prompt assembly and blocks or sanitizes the payload. Also fail closed if the filter errors, and let it override `job_tagged_frontier`.

2. **Define escalation semantics and failure behavior.** Specify precedence among triggers, who may set `job_tagged_frontier`, and how `INDETERMINATE` is detected. Add provider order, fallback, timeouts, retries, and what happens when the budget is exhausted or a provider is down (default: stay local and report).

3. **Strengthen receipts and caps.** Log the trigger, provider, model, token and cost counts, and a payload hash, with no raw content. Make the log append-only or tamper-evident. Replace the zero budgets with an explicit approval gate: `escalate` mode is refused unless nonzero caps, keys, and an approver are present. Add monthly caps and per-provider limits.
