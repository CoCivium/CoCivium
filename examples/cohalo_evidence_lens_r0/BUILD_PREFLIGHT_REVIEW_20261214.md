# CoHalo builder preflight | December 14, 2026

Status: executed X2 synthetic security/regression candidate for **draft PR #569**. This is not a security certification, deployment or third-party audit.

## Defect class

The original builder parsed the claim ledger and embedded it in HTML without independently checking user-supplied source URL schemes or false metadata such as signed=true and an asserted reputation score. The existing static contract checked the present ledger's links but did not refuse a compromised or accidental ledger on every new build. A typo is harmless; an unsafe javascript: link displayed as evidence is not.

## Change, bounded to the offline builder

- New validate_ledger.py checks unique JSON keys and claim IDs, a bounded schema, project source hash shape, literal HTTPS URLs without credentials/backslashes/controls, held historical-priority state, and no unearned signed credential / live service / reputation score.
- Updated build.py calls that validator before rendering. It does NOT make external requests. It continues to write index.html by exclusive creation and does not overwrite an existing file.
- The legitimate current ledger compiled into **exactly the same HTML bytes**, SHA-256 8682e0345d857fae0a7bbd538a87b95929b2ffb23e4a08554787cbb022d3264a. Earlier 25/25 UI, 24/24 accessibility audit and source-related historical evidence therefore remain bound to the same browser artifact.
- test_ledger_preflight.py: 17/17 deterministic cases passed, including intentionally malicious URLs, false signatures, false scores, duplicate JSON keys and unearned priority promotion.
- test_build_security.py: 7/7 actual builder subprocess controls passed, including legitimate byte-identical output, unsafe javascript: refusal, false signing refusal, held-priority refusal, duplicate JSON key refusal, script-breakout content properly escaped, and URL credentials refusal.

## Reproduce

Using Python 3 standard library, from this example directory:

    python3 test_ledger_preflight.py
    python3 test_build_security.py

The second script uses temp directories and does not mutate this repository's original HTML or claim ledger. For the regular build, use build.py in a clean output directory: its exclusive-create output guard deliberately rejects an existing index.html.

## Limits

These checks validate authoring-time inputs. They are not browser content-security policy, threat modeling of every URL encoding or arbitrary future data source, an identity verifier, authenticity signatures, or a proof that the project's claims are true. The source ledger itself remains self-asserted and unsigned. No real user, external network, credential or production service was involved. A malicious actor with direct permission to replace the final HTML can bypass an authoring-time validator; filesystem/repository access controls remain separate.

Corrective action is an additive safety preflight for a draft prototype. Never silently elevate CoHalo into a corporate certificate, reputation rank or public default. The brand/design and privacy gates remain held.
