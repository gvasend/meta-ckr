# Meta-CKR

Meta-CKR is a domain-independent meta-model for managed knowledge. It defines a small Canonical Knowledge Representation, or CKR, that downstream knowledge bases can use as an intermediate representation before translating knowledge into reasoning, storage, validation, or context formats.

Meta-CKR v0.1 is deliberately small. It is intended to be exercised against real downstream knowledge bases and evolved from what those experiments reveal.

```text
Natural-language sources
        |
        v
Knowledge extraction
        |
        v
      CKR
        |
        +--> symbolic reasoner
        +--> RDF / OWL
        +--> property graph
        +--> validation tooling
        +--> LLM context
```

## What It Is

Meta-CKR defines canonical structures for claims, facts, rules, constraints, requirements, decisions, rationale, assumptions, evidence, exceptions, conflicts, information gaps, and conclusions.

It provides:

- a JSON Schema for CKR documents;
- human-readable YAML examples;
- a lightweight validator;
- documentation for lifecycle, provenance, relationships, scope, and design principles.

## What It Is Not

Meta-CKR is not a domain ontology. It does not define domain concepts such as architecture, security, Kafka, personnel, missions, or specific systems.

Meta-CKR is not a knowledge base. A knowledge base contains actual knowledge items. Meta-CKR defines the common representation those items use.

Meta-CKR is not Ergo, OWL, RDF, Neo4j, Prolog, or a graph database model. Those are projections or compiled forms of CKR, not the canonical representation.

## Meta-CKR v0.2 Additions

Meta-CKR v0.2 is an additive evolution of v0.1. Existing v0.1 CKR documents remain valid.

v0.2 adds:

- `reasoning_result` for durable epistemic outcomes;
- result states `SUPPORTED`, `REFUTED`, `CONFLICTED`, and `UNDETERMINED`;
- relationship-level reassessment metadata;
- structured information requirements for gaps and reasoning results.

It still does not define CI triggers, file watchers, runtime invocation state, or reasoner-specific bindings.

## Meta-CKR and Downstream KBs

```text
                 META-CKR
                    |
            knowledge semantics
                    |
          +---------+---------+
          |                   |
          v                   v
   Playbook KB            System KB
     domain:               domain:
 system-development       specific-system
          |                   |
          +---------+---------+
                    |
                    v
                 Reasoning
```

A downstream KB should use `type` to identify the kind of knowledge item and `domain` or `classification` to describe what the item is about. For example, `type: rule` says the item is a rule. A downstream ontology may later specialize that as an architecture rule, security rule, or business rule without adding those concepts to Meta-CKR core.

## Validate Examples

Validate one file:

```powershell
python tools\validate_ckr.py examples\simple-rule.yaml
```

Validate all examples:

```powershell
python tools\validate_ckr.py examples
```

Run tests:

```powershell
python -m pytest
```

## Repository Layout

- `docs/` explains concepts, lifecycle, design principles, and open questions.
- `schema/ckr.schema.json` defines the initial JSON Schema.
- `examples/` contains representative CKR YAML documents.
- `tools/validate_ckr.py` validates YAML or JSON CKR documents.
- `tests/` covers the validator and examples.
