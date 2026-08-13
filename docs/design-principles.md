# Design Principles

## CKR Is Canonical

Meta-CKR is the canonical representation. Reasoners, graph databases, RDF stores, OWL ontologies, and LLM context formats consume projections of CKR.

## Preserve Provenance

Important knowledge must retain source evidence. A knowledge item should not become detached from the document, observation, source, or reasoning trace that produced it.

## Distinguish Claims From Facts

A statement extracted from a source starts as a claim. It becomes a fact only according to a validation policy outside the schema. Lifecycle status records process state, not truth.

## Preserve Uncertainty

Ambiguous, incomplete, or low-confidence knowledge should remain representable. CKR supports confidence metadata, unresolved interpretation, validation state, and explicit information gaps.

## Preserve Conflict

Contradictory items may coexist. Ingestion should not force conflicts to be resolved. A conflict can be represented as its own knowledge item.

## Separate Knowledge From Reasoning Technology

The model should express semantics without depending on Ergo, Prolog, OWL, RDF, Neo4j, or any other engine.

## Favor Explicit Semantics

A consumer should be able to determine:

- what kind of knowledge item something is;
- what it is about;
- where it came from;
- where it applies;
- whether it is active or superseded;
- how confident or validated it is;
- how it relates to other knowledge.

## Keep v0.1 Small

Do not try to design a complete universal ontology. Add only what is necessary to exercise real downstream knowledge bases.

## Critical Information and Reassessment

v0.1 supports lightweight reassessment metadata through `reassessment` on a knowledge item:

```yaml
reassessment:
  change_condition: "If this proposition changes"
  reassess:
    - CONCLUSION-0001
    - DECISION-0001
```

This is not a monitoring framework. It records that changes to one item should trigger review of other conclusions or decisions.
