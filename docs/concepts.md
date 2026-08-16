# Concepts

## Knowledge Item

A `KnowledgeItem` is the common abstraction for managed knowledge. Each item has an `id`, `type`, and enough metadata to describe what it is, where it came from, where it applies, how confident it is, and how it relates to other knowledge.

Common optional fields include:

- `title` or `name`
- `description`
- `classification`
- `domain`
- `scope`
- `status`
- `confidence`
- `provenance`
- `temporal`
- `relationships`
- `tags`

Subtypes define their own required fields. For example, a `rule` requires `premises` and `conclusion`; a `conflict` requires at least two referenced items.

## Knowledge Type vs Subject Matter

Meta-CKR separates two questions:

- What kind of knowledge is this?
- What is the knowledge about?

Use `type` for the first question:

```yaml
type: rule
```

Use `domain`, `classification`, `scope`, and tags for the second:

```yaml
classification:
  subtype: strict
domain:
  name: system-development
  area: architecture
```

The domain values above are examples for downstream repositories, not Meta-CKR core concepts.

## Initial Knowledge Types

### Claim

A proposition asserted by a source. A claim is not automatically accepted as true.

Required fields: `id`, `type`, `statement`.

### Fact

A proposition accepted by the knowledge base as established according to some validation policy. A fact should retain provenance or derivation.

Required fields: `id`, `type`, `statement`.

### Rule

Knowledge expressing that premises lead to a conclusion. Meta-CKR v0.1 supports `strict` and `defeasible` rule semantics.

Required fields: `id`, `type`, `premises`, `conclusion`, `semantics`.

### Constraint

A condition restricting allowed states or behavior. The initial representation supports normative force without depending on a requirements-language syntax.

Required fields: `id`, `type`, `statement`.

### Requirement

A normative statement describing required, prohibited, recommended, or permitted behavior.

Required fields: `id`, `type`, `statement`, `modality`.

### Decision

A deliberate choice among alternatives. Decisions may reference alternatives, rationale, assumptions, consequences, and produced rules.

Required fields: `id`, `type`, `selected_alternative`.

### Rationale

Knowledge explaining why another knowledge item exists or was selected.

Required fields: `id`, `type`, `statement`.

### Assumption

A proposition treated as true for reasoning or decision-making while still subject to validation.

Required fields: `id`, `type`, `statement`.

### Evidence

A source artifact or observation supporting or opposing another knowledge item.

Required fields: `id`, `type`, `statement`.

### Exception

Knowledge specifying conditions under which a general rule, constraint, or requirement does not apply.

Required fields: `id`, `type`, `exception_to`, `conditions`.

### Conflict

A first-class object representing incompatible knowledge items. Conflicts reference item IDs rather than duplicating their content.

Required fields: `id`, `type`, `items`, `reason`.

### InformationGap

A first-class representation of information required but currently unknown.

Required fields: `id`, `type`, `unknown`, `needed_for`.

An information gap may include structured `information_requirements` describing the specific information needed to close or reduce the gap.

### Conclusion

A proposition derived through reasoning. Conclusions remain distinct from source claims and accepted facts.

Required fields: `id`, `type`, `statement`, `derived_from`.

### ReasoningResult

A durable record of the epistemic result of evaluating a question or goal against a knowledge baseline. A reasoning result records knowledge about a reasoning outcome; it does not represent a runtime invocation, trigger, or reasoner-specific execution trace.

Required fields: `id`, `type`, `result_status`, `evaluated_against`, `derived_from`, and either `question` or `goal`.

Supported `result_status` values:

- `SUPPORTED`
- `REFUTED`
- `CONFLICTED`
- `UNDETERMINED`

These are epistemic result states, not lifecycle states. For example, `CONFLICTED` means available knowledge contains unresolved conflict; `UNDETERMINED` means available knowledge is insufficient because required premises are missing or unresolved.

## Relationships

Relationships connect knowledge items by ID. v0.1 keeps relationship modeling intentionally small.

- `supports`: source item increases support for the target.
- `opposes`: source item decreases support for the target.
- `contradicts`: source item is incompatible with the target.
- `derived_from`: source item was derived from the target or target set.
- `evidenced_by`: source item is backed by evidence target.
- `justified_by`: source item is explained by rationale target.
- `depends_on`: source item requires the target.
- `applies_to`: source item applies to target entity, scope, or item.
- `exception_to`: source item limits application of target.
- `overrides`: source item takes precedence over target in applicable scope.
- `defeats`: source item defeats a defeasible target.
- `supersedes`: source item replaces target.
- `produces`: source item creates or leads to target.
- `requires`: source item requires target.
- `affects`: source item may alter target relevance or validity.

Relationship objects may include reassessment metadata:

- `criticality`: `low`, `medium`, `high`, or `critical`;
- `reassess_if_changed`: a declarative statement explaining when changes to the target should trigger reassessment of the source item.

This metadata records dependency significance. It does not define file watchers, CI triggers, schedules, or runtime invocation policy.

## Provenance

Provenance identifies where knowledge came from. A knowledge item may have multiple provenance records.

Supported source provenance fields include:

- `source_id`
- `source_type`
- `source_location`
- `reference`
- `passage`
- `author`
- `organization`
- `version`
- `date`

Reasoning provenance is represented with `source_type: reasoning` and `derived_from`.

## Identifiers

Initial ID conventions:

- `CLAIM-0001`
- `FACT-0001`
- `RULE-0001`
- `CONSTRAINT-0001`
- `REQ-0001`
- `DECISION-0001`
- `RATIONALE-0001`
- `ASSUMPTION-0001`
- `EVIDENCE-0001`
- `EXCEPTION-0001`
- `CONFLICT-0001`
- `GAP-0001`
- `CONCLUSION-0001`

IDs are repository-local in v0.1. Cross-repository namespaces are an open question for v0.2.
