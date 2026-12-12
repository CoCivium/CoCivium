# FU cold reader: bind the predecessor used by a comparison

Source-only review for the existing FU #544 owner. Based on current candidate
commit `3b2288501d98bb5951f738feabbfc347d1a01db3`; reader blob
`4917be280a2fbff15a7c6058770174d0b0ed4bcd` is unchanged from the inspected
`fcb69a2c32f44724516f8c74cda7eb6ce7924dc5` source.

## Problem and resulting behavior

For one proposed draft, two different valid earlier drafts could yield identical
observations, because the baseline hashes only the proposed input. The temporal
comparison labels are reasonable, but a later reviewer cannot reproduce which
predecessor informed them.

The additive `prior_input` field identifies the exact prior raw bytes, semantic
digest and WorkID from the same CLI load. No prior is explicit. Existing object-only
API callers remain callable with an explicitly unknown raw digest; the code does
not reconstruct fictional raw bytes from an object. Disagreeing bytes/object are
refused. Comparison labels and no-authority/no-ACK/no-adoption fields are preserved.
Matching digests bind content; they do not authenticate ancestry or permission.
Strict JSON consumers must review the new field.

## Reproduce from the example directory

```sh
python3 -B -m unittest -v test_prior_binding
python3 -O -B -m unittest -v test_prior_binding
python3 -B cold_reader.py --self-test
python3 -O -B cold_reader.py --self-test
```

Eight new test methods and 24 incumbent predicates pass in each mode. Counts
are separate units; repeated modes are not independent replications. Tests cover
different priors, reformatting, no-prior/object-only callers, mismatched bytes,
actual CLI tuple hashes, unchanged classification/authority and read-only behavior.
All inputs are fictional. Standard library only; no network or model calls.

## Integration gate and concurrent work preserved

The existing `exit_closure_r0.cjs` deliberately pins the old reader hash. It will
HOLD (`PIN_DRIFT`) on this proposal until its owner requalifies the changed reader
with fresh browser evidence and updates the pin. Do not relabel the existing
36-check browser receipt as a result for this reader. No browser executable was
available in this authoring workspace, so no new browser PASS is claimed.

The shared HTML branch advanced while a parallel async-import investigation was
in progress. Its newer exit-closure/import-order implementation and receipts are
preserved unchanged. The overlapping local HTML proposal was dropped rather than
overwriting the incumbent. This PR contains only the reader, its new regressions,
and this source-bound review evidence. Earlier findings are retained privately.

Existing #541/#544 maintainers decide acceptance. No main-branch mutation, merge,
new scheduler, native installation, independent receiver, runtime, human benefit
or product release is established. Revert this bounded reader change to restore
the prior observation shape. Existing public GPLv3 source plus AI-assisted new
regression work; no private correspondence, transcripts, device paths or credentials.
