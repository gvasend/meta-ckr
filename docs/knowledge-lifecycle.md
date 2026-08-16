# Knowledge Lifecycle

Meta-CKR describes managed knowledge, not an orchestration engine. The process terms below provide shared language for downstream tools.

```text
Acquire
  ->
Extract
  ->
Classify
  ->
Validate
  ->
Reason
  ->
Detect conflicts/gaps
  ->
Acquire additional information
  ->
Reassess
```

## Process Terms

- `Acquire`: obtain source material, observations, or other evidence.
- `Extract`: convert source material into candidate knowledge items.
- `Classify`: identify the kind of knowledge item and what it is about.
- `Validate`: evaluate accuracy, acceptability, or usability according to a KB policy.
- `Reason`: derive conclusions from accepted, candidate, or scoped knowledge.
- `Detect conflicts/gaps`: identify incompatible items or required unknown information.
- `Acquire additional information`: collect evidence needed to resolve uncertainty.
- `Reassess`: revisit conclusions, decisions, assumptions, and derived items when supporting knowledge changes.

## Lifecycle Status

Lifecycle status does not imply logical truth.

- `candidate`: proposed item not yet extracted or reviewed.
- `extracted`: item produced from a source but not validated.
- `validated`: item has passed a validation policy.
- `active`: item is currently usable in its applicable scope.
- `rejected`: item has been rejected by a validation process.
- `superseded`: item has been replaced by another item.
- `deprecated`: item remains available but should not be used for new reasoning unless explicitly required.

A validated claim may still conflict with another validated claim. A rejected item may remain in the KB for auditability.

## Reasoning Result States

Meta-CKR v0.2 distinguishes lifecycle status from epistemic reasoning result status.

Reasoning results use:

- `SUPPORTED`: available knowledge supports the proposition under the stated baseline.
- `REFUTED`: available knowledge opposes or defeats the proposition under the stated baseline.
- `CONFLICTED`: available knowledge contains unresolved conflicting support/opposition.
- `UNDETERMINED`: available knowledge is insufficient because required premises are missing or unresolved.

These values are used on `reasoning_result.result_status`, not as replacements for item lifecycle status.
