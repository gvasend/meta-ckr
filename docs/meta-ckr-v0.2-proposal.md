# Meta-CKR v0.2 Proposal From TGEE Reasoning Experiment v0.1

Status: proposal only  
Date: 2026-08-15  
Meta-CKR baseline: `683b9f1b6968e8c4f519c1713355bde330eb3356`

This proposal identifies the minimum domain-independent additions Meta-CKR should consider for v0.2 based on empirical use in the TGEE R5 reasoning experiment. It does not change v0.1 schema, examples, tooling, or authoritative semantics.

## 1. Experimental Evidence

Evidence inspected:

- Meta-CKR v0.1 docs, schema, examples, validator, tests, and open questions.
- TGEE reasoning experiment: `../simbolika/knowledge/reasoning-experiments/v0.1/`.
- TGEE R5 EKB: `../simbolika/knowledge/ekb/tgee-r5/v0.1/items/tgee-r5-ekb-v0.1.yaml`.

Relevant governed EKB items:

- `EKB-RULE-009`: Agent Server must not directly mutate graph state, publish operational events, invoke planner writeback, manipulate visualization runtime state, or execute target subsystem behavior.
- `EKB-GAP-001`: hosted service parity evidence is incomplete.
- `EKB-FACT-011`: R5 graph schema authority is partial.

Confirmed scenario outcomes:

| Scenario | Outcome | Notes |
| --- | --- | --- |
| `SCENARIO-EXP-001` | `SUPPORTED` | TGEE R5 EKB validates and has provenance/authority coverage. |
| `SCENARIO-EXP-002` | `SUPPORTED` | Hosted Agent Server evidence supports conformance to `EKB-RULE-009`. |
| `SCENARIO-EXP-003` | `SUPPORTED` | `EKB-DECISION-003` remains valid under current package/runtime authority facts. |
| `SCENARIO-EXP-004` | `UNDETERMINED` | Hosted service parity cannot be decided because `EKB-GAP-001` and `EKB-GAP-002` remain unresolved. |
| `SCENARIO-EXP-005` | `SUPPORTED` | Reverse traversal from `EKB-RULE-009` identifies downstream reassessment targets. |
| `SCENARIO-EXP-006` | `CONFLICTED` | Target mutation authority and transitional legacy writeback coexist without formal exception precedence. |

No discrepancies were found between expected and recorded outcomes.

## 2. Problems Exposed

Meta-CKR v0.1 represented TGEE facts, rules, decisions, assumptions, evidence, conflicts, gaps, and conclusions well enough to construct the R5 EKB. The reasoning experiment exposed four awkward areas:

1. A reasoning outcome is not the same as a `conclusion`.
2. Lifecycle `status` is not an epistemic result.
3. Critical support/reassessment metadata exists only as loose sidecar structure.
4. Information gaps are represented, but concrete information requirements were embedded inside experimental results.

The experiment did not justify putting file watchers, CI scheduling, runtime traces, or reasoner engine state into Meta-CKR.

## 3. Concept Placement Analysis

| Concept | Placement | Rationale |
| --- | --- | --- |
| `ReasoningGoal` | SYSTEM_DEVELOPMENT_DOMAIN | A goal proposition can be useful durable process knowledge, but the experiment did not prove it must be a domain-independent CKR item. Existing `claim`, `information_gap`, and `conclusion` can represent many goal-shaped propositions. |
| `ReasoningResult` | META_CKR | Durable retained outcomes require a first-class representation distinct from source claims and derived conclusions. |
| `ReasoningTrigger` | KNOWLEDGE_CI_CONFIGURATION | Invocation modes and file/path watches are execution policy. |
| `Invariant` | DEFER | Some invariants can be represented as `constraint`, `requirement`, or `rule`; a first-class type may be useful but is not yet proven necessary. |
| `StandingGoal` | SYSTEM_DEVELOPMENT_DOMAIN | Standing architecture or integrity goals are reusable engineering-governance process knowledge, not core knowledge semantics. |
| `WatchCondition` | KNOWLEDGE_CI_CONFIGURATION | Watches map changes to work and belong outside the canonical knowledge model. |
| `CriticalInformation` | META_CKR, as relationship metadata | The durable semantic is that item X is critical to item Y under a reassessment condition; this should not require a standalone knowledge item. |
| `AffectedConclusion` | META_CKR, as relationship/reassessment metadata | Affected conclusions are durable dependency metadata when retained. |
| `ChangeImpact` | DERIVED_ARTIFACT | Impact sets should normally be derived from durable relationships and optionally persisted as reasoning results. |
| `ReassessmentDependency` | META_CKR, as relationship/reassessment metadata | v0.1 has a lightweight `reassessment` field, but the experiment needs a more regular, relationship-oriented form. |

## 4. Accepted Proposed Changes

### ACCEPT 1: `reasoning_result`

Semantic definition:

A durable knowledge item recording the evaluated epistemic result of a reasoning goal or query against a stated knowledge baseline.

Why v0.1 is insufficient:

`Conclusion` represents a derived proposition. It does not naturally capture a query/goal, four-state outcome, supporting and opposing knowledge, missing premises, affected conclusions, and evaluation baseline as one retained artifact.

Evidence:

- `RESULT-EXP-002` records `SUPPORTED` conformance to `EKB-RULE-009`.
- `RESULT-EXP-004` records `UNDETERMINED` hosted parity due to unresolved gaps.
- `RESULT-EXP-006` records `CONFLICTED` effective mutation-rule status.

Minimum fields:

- `id`
- `type: reasoning_result`
- `goal` or `question`
- `result_status`
- `evaluated_against`
- `supporting_items`
- `opposing_items`
- `missing_premises`
- `conflicts`
- `derived_from`
- `provenance`

Relationships:

- `derived_from`
- `supports`
- `opposes`
- `affected_items`
- `missing_premise`
- `conflict`

Example:

```yaml
- id: RESULT-0001
  type: reasoning_result
  title: Agent Server conformance to advisory boundary
  question: "Does hosted Agent Server conform to EKB-RULE-009?"
  result_status: SUPPORTED
  evaluated_against:
    baseline_id: TGEE-R5-EKB
    baseline_version: "0.1"
  supporting_items:
    - EKB-RULE-009
    - EKB-FACT-008
    - EKB-EVIDENCE-002
  opposing_items:
    - EKB-FACT-009
  missing_premises:
    - "Dynamic route trace proving no alternate write route bypasses fail-closed behavior."
  affected_items:
    - EKB-CONCLUSION-002
  derived_from:
    - EKB-RULE-009
    - EKB-FACT-008
    - EKB-EVIDENCE-002
  provenance:
    - source_type: reasoning
      source_location: knowledge/reasoning-experiments/v0.1/results.yaml
      reference: RESULT-EXP-002
```

Backward compatibility:

Additive. Existing v0.1 documents remain valid if v0.2 permits both `ckr_version: "0.1"` and migrated `ckr_version: "0.2"` documents or provides a migration path.

### ACCEPT 2: Epistemic Result Status Vocabulary

Semantic definition:

A controlled vocabulary for the outcome of an evaluated reasoning question:

- `SUPPORTED`: available knowledge supports the proposition under the stated baseline.
- `REFUTED`: available knowledge opposes or defeats the proposition under the stated baseline.
- `CONFLICTED`: available knowledge contains unresolved conflicting support/opposition.
- `UNDETERMINED`: available knowledge is insufficient because required premises are missing or unresolved.

Why v0.1 is insufficient:

The existing `status` field is lifecycle state (`active`, `candidate`, `unresolved`, etc.), not an epistemic result.

Evidence:

- `SCENARIO-EXP-004` needs `UNDETERMINED`, not `unresolved`, because the reasoning result is a query outcome caused by missing premises.
- `SCENARIO-EXP-006` needs `CONFLICTED`, distinct from a persistent `conflict` item.

Minimum field:

```yaml
result_status: SUPPORTED | REFUTED | CONFLICTED | UNDETERMINED
```

Backward compatibility:

Additive if scoped to `reasoning_result`. Do not overload the existing lifecycle `status`.

### ACCEPT 3: Relationship-Level Reassessment Metadata

Semantic definition:

A domain-independent way to state that one knowledge item is important to another and that changes to the support item should cause reassessment of the dependent item.

Why v0.1 is insufficient:

v0.1 has a top-level `reassessment` field, but the experiment showed reassessment is usually relationship-specific: a fact may be critical to one conclusion and only background evidence for another.

Evidence:

- `EKB-RULE-009` is critical to `EKB-CONCLUSION-002`.
- `EKB-FACT-005` is critical to `EKB-DECISION-003`.
- `EKB-GAP-001` is critical to `EKB-CONCLUSION-003`.

Minimum fields on a relationship:

- `type: depends_on | supports | affects | requires`
- `target`
- `criticality: low | medium | high | critical`
- `reassess_if_changed: string`

Example:

```yaml
relationships:
  - type: depends_on
    target: EKB-RULE-009
    criticality: critical
    reassess_if_changed: "Reassess this conclusion if Agent Server direct writeback authority changes."
```

Backward compatibility:

Additive if relationship objects allow these fields in v0.2. v0.1 currently has `additionalProperties: false` for relationships, so this requires a schema change but does not invalidate existing relationships.

### ACCEPT 4: Information Requirement as Structured Detail on `information_gap` or `reasoning_result`

Semantic definition:

An actionable specification of information needed to close an information gap or resolve an undetermined reasoning result.

Why v0.1 is insufficient:

`information_gap.unknown` records what is missing, and `possible_acquisition_source` is a string. The experiment needed multiple concrete information requirements with likely source categories.

Evidence:

`RESULT-EXP-004` contains:

- end-to-end old/new hosted route parity evidence;
- provider readiness matrix by runtime mode;
- retained runtime-path tests and operator verification evidence.

Minimum structure:

- `id`
- `requirement`
- `needed_for`
- `likely_sources`

Example:

```yaml
- id: GAP-0001
  type: information_gap
  unknown: "Whether hosted service parity is proven."
  needed_for:
    - CONCLUSION-0003
  information_requirements:
    - id: IR-0001
      requirement: "Provide end-to-end old/new hosted route parity evidence."
      likely_sources:
        - release_evidence
        - tests
        - operator_verification
```

Backward compatibility:

Additive. Existing information gaps remain valid.

## 5. Concepts Explicitly Excluded From Meta-CKR v0.2

### `ReasoningTrigger`

Placement: Knowledge CI configuration.

Reason: `BASELINE_CHANGE`, `EVIDENCE_CHANGE`, path patterns, and invocation routing are execution policy. Meta-CKR should represent durable dependencies, not how a runner observes Git or filesystem changes.

### `WatchCondition`

Placement: Knowledge CI configuration.

Reason: watching `*.yaml` or a specific file path is not knowledge semantics. The durable part is the dependency or reassessment relationship.

### Runtime Invocation State

Placement: reasoning runtime.

Reason: query payloads, traversal caches, execution traces, and temporary graphs are transient.

### `ChangeImpact` as a Core Type

Placement: derived artifact or `reasoning_result` when retained.

Reason: impact should usually be derived from dependency relationships. Persisting it as a separate type risks stale duplicate knowledge.

### Projection Semantics for Code/Tests/Docs/Configuration

Placement: System Development domain model.

Reason: projection conformance is important for KGE, but software artifacts are domain-specific. Meta-CKR may provide generic relationships such as `represented_by` later, but the TGEE experiment does not prove that core v0.2 needs software projection semantics.

## 6. Deferred Questions

### `ReasoningGoal`

Placement for now: System Development domain / experimental.

Reason for deferral:

The experiment used explicit goals, but many can be represented by a `question`, `claim`, `information_gap`, or retained `reasoning_result`. A first-class goal may become warranted after a CKR-to-Ergo or Knowledge CI experiment shows goals need durable reuse independent of results.

Experiment needed:

Evaluate whether multiple reasoners and CI invocations can reuse a stable goal catalog without duplicating result semantics.

### `Invariant`

Placement for now: defer; represent as `constraint`, `requirement`, or `rule`.

Reason for deferral:

The experiment mixed Meta-KB integrity invariants, engineering invariants, and TGEE-specific invariants. Only the first might be core Meta-CKR. Existing `constraint` and `rule` can express the statement; the missing part is standing evaluation policy, which belongs outside core.

Experiment needed:

Model non-software knowledge invariants and determine whether they differ materially from constraints.

### Rule Priority / Defeasible Precedence

Placement for now: still open.

Reason for deferral:

`SCENARIO-EXP-006` exposed missing precedence/exception semantics, but one TGEE migration conflict is insufficient to design general defeasible reasoning priority.

Experiment needed:

Run a dedicated conflict/exception experiment across several domains and rule types.

## 7. Open Questions Re-Evaluated

| v0.1 Open Question | Classification | Evidence / Rationale |
| --- | --- | --- |
| Should `fact` be a subtype of `claim` or a distinct type? | STILL_OPEN | TGEE used both source claims and accepted facts but did not force a subtype decision. |
| Should `requirement` be a specialization of `constraint`? | STILL_OPEN | TGEE used requirements and rules distinctly; not enough evidence for schema unification. |
| Should explicit negation be represented structurally or in proposition language? | STILL_OPEN | TGEE rules used natural-language prohibitions; no formal negation experiment. |
| How should rule priority eventually be represented? | NEW_EXPERIMENT_REQUIRED | `SCENARIO-EXP-006` exposed precedence needs but not enough for a complete model. |
| How should namespaces work across multiple KB repositories? | STILL_OPEN | EKB IDs are repository-local; cross-repo input manifests help but do not solve namespace semantics. |
| Should conflicts be generated artifacts, persistent knowledge items, or both? | RESOLVED_BY_EVIDENCE | TGEE retained `EKB-CONFLICT-003` as durable knowledge while impact outputs remained derived. Both are needed. |
| How should information requirements map to acquisition actions? | NEW_EXPERIMENT_REQUIRED | The experiment supports structured information requirements but not autonomous acquisition action semantics. |
| How should derived conclusions expire when supporting facts change? | RESOLVED_BY_EVIDENCE | Use dependency/reassessment metadata; execution belongs to Knowledge CI. |
| Should validation policy be modeled in CKR or remain external? | RESOLVED_BY_EVIDENCE | Validation invocation belongs in Knowledge CI; durable validity rules can be constraints/rules. |
| How should confidence from multiple sources be aggregated? | STILL_OPEN | TGEE assigned confidence but did not aggregate numerically. |
| How should domain ontologies register specializations such as `ArchitectureDecision IS-A Decision`? | STILL_OPEN | TGEE used `classification.domain_specialization`; no registry semantics were tested. |
| Should provenance passage references support exact character offsets? | STILL_OPEN | TGEE used file/section references; no evidence requiring offsets. |

## 8. Compatibility Impact

### Codex Development Playbook KB v0.1

Impact: additive only.

The Playbook KB can remain v0.1. If migrated, it can optionally use `reasoning_result` for retained playbook applicability or validation outputs.

### TGEE R5 EKB v0.1

Impact: additive optional migration.

Existing EKB remains valid under v0.1. A v0.2 migration could:

- replace some sidecar reasoning results with `type: reasoning_result`;
- move criticality/reassessment notes into relationship metadata;
- add structured `information_requirements` to gaps.

### Existing Meta-CKR Examples

Impact: additive.

Existing examples remain valid. New examples should be added for:

- `reasoning_result`;
- information gap with structured information requirements;
- relationship-level reassessment metadata.

### Validation Tooling

Impact: required for implementation, not for this proposal.

Validator would need to:

- accept `reasoning_result`;
- validate `result_status`;
- allow relationship-level reassessment fields;
- validate optional `information_requirements`.

### Reasoning Experiment Artifacts

Impact: migration opportunity.

The TGEE experimental `RESULT-EXP-*` artifacts are currently sidecars. They can later be projected into v0.2 CKR examples or migrated into a retained reasoning-results file.

## 9. Recommended Implementation Plan

1. Add `reasoning_result` to `knowledgeType`.
2. Add `result_status` enum for `reasoning_result` only:
   - `SUPPORTED`
   - `REFUTED`
   - `CONFLICTED`
   - `UNDETERMINED`
3. Add optional structured fields for `reasoning_result`:
   - `question`
   - `goal`
   - `evaluated_against`
   - `supporting_items`
   - `opposing_items`
   - `missing_premises`
   - `conflicts`
   - `affected_items`
4. Extend `relationship` with optional reassessment metadata:
   - `criticality`
   - `reassess_if_changed`
5. Add optional `information_requirements` to `information_gap` and `reasoning_result`.
6. Add examples and tests covering:
   - supported result;
   - undetermined result with information requirements;
   - conflicted result referencing a conflict;
   - relationship reassessment metadata.
7. Do not add triggers, watchers, CI policy, runtime invocation state, or reasoner-specific concepts.

## 10. Final Recommendation

**IMPLEMENT META-CKR v0.2**

Minimal exact delta:

```text
1 new knowledge type:
  reasoning_result

1 epistemic result vocabulary:
  SUPPORTED | REFUTED | CONFLICTED | UNDETERMINED

2 relationship/detail extensions:
  relationship-level reassessment metadata
  structured information_requirements
```

Do not implement `ReasoningTrigger`, `WatchCondition`, `ChangeImpact`, software projection concepts, or engine-specific reasoning constructs in Meta-CKR core.
