# Meta-CKR v0.1 Creation Prompt

This file records the initial repository creation prompt used to generate Meta-CKR v0.1. It is preserved as historical context, not as the sole source of truth for future repository behavior. The maintained specification lives in the README, schema, examples, tests, and concept documentation.

```text
You are creating the initial version of a repository called Meta-CKR.

Meta-CKR is a domain-independent meta-model for managed knowledge. Its purpose is to define the canonical knowledge structures that other knowledge bases can use.

Examples of downstream knowledge bases include:

* a Codex Playbook knowledge base whose domain is system/software development;
* a TGEE system knowledge base describing the TGEE system;
* other future domain or system knowledge bases.

Meta-CKR should NOT contain TGEE-specific knowledge, software-development rules, or application-specific domain concepts.

The objective of this milestone is to produce a deliberately small, extensible Meta-CKR v0.1 that can be exercised against real downstream knowledge bases and evolved based on what those experiments reveal.

Do not attempt to design a complete universal ontology.

Favor a minimal, understandable representation that supports the knowledge-management and reasoning capabilities described below.

# 1. Architectural Principle

Treat Meta-CKR as a Canonical Knowledge Representation / Knowledge Intermediate Representation.

Conceptually:

Natural-language sources
        |
        v
Knowledge extraction
        |
        v
      CKR
        |
        +--> symbolic reasoner such as Ergo
        +--> RDF / OWL
        +--> property graph
        +--> validation tooling
        +--> LLM context

Meta-CKR is the canonical representation.

Ergo, OWL, RDF, Neo4j, or other reasoning/storage representations are projections or compiled forms of CKR.

Do NOT make Meta-CKR dependent on any particular reasoning engine.

# 2. Initial Repository Structure

Create a repository structure similar to:

meta-ckr/
├── AGENTS.md
├── README.md
├── docs/
│   ├── concepts.md
│   ├── knowledge-lifecycle.md
│   └── design-principles.md
├── schema/
│   ├── ckr.schema.json
│   └── definitions/
├── examples/
│   ├── simple-claim.yaml
│   ├── simple-rule.yaml
│   ├── simple-decision.yaml
│   ├── simple-conflict.yaml
│   └── simple-gap.yaml
├── tools/
│   └── validate_ckr.py
└── tests/
    └── ...

Adapt the structure if there is already an established repository organization.

# 3. Core Design Principles

Meta-CKR v0.1 must follow these principles.

## Preserve provenance

Every important knowledge item must be capable of identifying where it came from.

Knowledge should not become detached from its source evidence.

## Distinguish claims from facts

A statement extracted from a document is initially a claim.

A claim must not automatically become a fact merely because a source states it.

The model must allow validation status to be represented explicitly.

## Preserve uncertainty

Do not force ambiguous or incomplete information into false certainty.

The representation must support:

* confidence;
* ambiguity;
* unresolved interpretation;
* unknown information;
* validation state.

## Preserve conflict

The representation must permit incompatible claims or conclusions to coexist.

Do not require contradictions to be resolved during ingestion.

## Separate knowledge from reasoning technology

Represent the semantics of the knowledge independently of Ergo, Prolog, OWL, RDF, or a graph database.

## Favor explicit semantics

A knowledge consumer should be able to determine:

* what kind of knowledge item something is;
* what it is about;
* where it came from;
* where it applies;
* whether it is active or superseded;
* how confident/validated it is;
* how it relates to other knowledge.

# 4. Define the Core Meta-Model

Create an initial KnowledgeItem abstraction.

Every knowledge item should support, where appropriate:

id
type
name/title
description
domain
scope
status
confidence
provenance
temporal applicability
relationships
tags

Do not require every field for every type.

Define the minimum required fields by knowledge-item subtype.

# 5. Define Initial Knowledge Types

Meta-CKR v0.1 should support at least the following.

## Claim

A proposition asserted by some source.

Examples:

"System X uses Kafka."
"Policy A requires encryption."

A claim is not necessarily accepted as true.

## Fact

A proposition accepted by the knowledge base as established according to some validation policy.

A fact should retain provenance or derivation.

## Rule

Knowledge expressing that one set of conditions leads to a conclusion.

Support at least:

strict
defeasible

A rule should contain:

premises
conclusion
rule semantics
scope
provenance

## Constraint

A condition restricting allowed states or behavior.

Examples:

MUST
MUST NOT
SHALL
SHALL NOT

Do not make the initial representation dependent on requirements-language syntax.

## Requirement

A normative statement describing required, prohibited, recommended, or permitted behavior.

Allow modality such as:

shall
must
should
may
shall_not
must_not

## Decision

A deliberate choice among alternatives.

A decision may reference:

alternatives
rationale
assumptions
consequences
rules produced by the decision

Do not make ArchitectureDecision part of the Meta-CKR core. That should be a specialization introduced by a system-development ontology or Playbook KB.

## Rationale

Knowledge explaining why another knowledge item exists or was selected.

## Assumption

A proposition currently treated as true for purposes of reasoning or decision-making but which may require validation.

## Evidence

A source artifact or observation supporting or opposing another knowledge item.

## Exception

Knowledge specifying conditions under which a general rule or constraint does not apply.

## Conflict

A first-class object representing incompatible knowledge items.

A conflict should reference the conflicting items rather than duplicating their content.

## InformationGap

A first-class representation of information that is required but currently unknown.

It should be able to express:

unknown proposition
why it is needed
affected goal/conclusion
priority
possible acquisition source

## Conclusion

A proposition derived through reasoning.

Keep a distinction between an original fact/claim and a derived conclusion.

# 6. Define Core Knowledge Relationships

Support relationships such as:

supports
opposes
contradicts
derived_from
evidenced_by
justified_by
depends_on
applies_to
exception_to
overrides
defeats
supersedes
produces
requires
affects

Do not over-model these initially.

Create a concise definition for each relationship and explain its intended semantics.

Allow relationships to reference knowledge-item IDs.

# 7. Represent Knowledge Classification Separately From Domain Content

A knowledge item should be able to answer two different questions.

## What kind of knowledge is this?

Example:

Rule
Decision
Claim
Assumption

## What is the knowledge about?

Example:

architecture
security
mission planning
system X
personnel

Do not conflate these.

For example:

id: RULE-001
type: rule

classification:
  subtype: strict

domain:
  name: system-development
  area: architecture

Meta-CKR should permit future downstream specializations such as:

ArchitectureRule IS-A Rule
SecurityRule IS-A Rule
BusinessRule IS-A Rule
ArchitectureDecision IS-A Decision

without requiring those concepts in Meta-CKR itself.

# 8. Represent Provenance

Create a reusable provenance structure.

At minimum support:

source identifier
source type
source location
supporting passage/reference
author/organization if known
version
date

Also allow provenance from reasoning:

derived from RULE-17 and FACT-23

A knowledge item may have multiple provenance records.

# 9. Represent Scope and Context

Knowledge must be capable of expressing where it applies.

Support a generic scope structure that can later represent things like:

organization
system
project
mission
environment
configuration
jurisdiction
classification
lifecycle phase
time period

Do not hard-code application-specific scope values into the core schema.

# 10. Represent Temporal State

Support at least:

effective_from
effective_until
observed_at
superseded_at

Do not attempt sophisticated temporal logic in v0.1.

The objective is simply to avoid assuming all knowledge is timeless.

# 11. Represent Knowledge Lifecycle State

Support a basic lifecycle such as:

candidate
extracted
validated
active
rejected
superseded
deprecated

Document the intended meaning of each.

Do not assume that lifecycle state implies logical truth.

For example, a validated claim may still conflict with another validated claim.

# 12. Represent Confidence Separately From Truth

Support confidence as metadata.

Do not use confidence as a substitute for logical semantics.

For example:

confidence:
  extraction: 0.91
  interpretation: 0.75

The schema may evolve later, so keep this simple.

# 13. Create First-Class Conflict Representation

Create an example such as:

id: CONFLICT-001
type: conflict

items:
  - CLAIM-001
  - CLAIM-002

status: unresolved

reason:
  type: contradictory_propositions

A conflict should be capable of carrying:

status
possible resolution mechanism
resolution rationale
resolution result

Support statuses such as:

unresolved
potentially_resolvable
resolved

# 14. Create First-Class Information Gap Representation

Create an example such as:

id: GAP-001
type: information_gap

unknown:
  predicate: has_clearance
  arguments:
    - Bob
    - Secret

needed_for:
  - CONCLUSION-017

priority: high

This construct is important because future reasoning should be able to say:

I cannot determine X because Y and Z are unknown.

# 15. Allow Critical Information / Reassessment Metadata

Do not build a full monitoring framework yet, but make sure the model can represent that a knowledge item is critical to a conclusion.

A minimal structure could express:

if this proposition changes,
reassess these conclusions or decisions

If this requires a small WatchCondition or ReassessmentTrigger type, include it only if doing so keeps the model simple.

Otherwise document it as a planned v0.2 extension.

# 16. Define a Knowledge-Process Model

In documentation, define an initial knowledge lifecycle/process such as:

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

Do not implement an orchestration engine.

The purpose is to establish shared terminology for how managed knowledge evolves.

# 17. Use YAML/JSON as the Initial Serialization

Use YAML for human-readable examples.

Use JSON Schema for formal validation.

Do not use OWL as the canonical representation.

Do not use Ergo syntax as the canonical representation.

Do not introduce a graph database dependency.

Meta-CKR should be easy to:

* read;
* edit;
* version in Git;
* diff;
* validate;
* generate from;
* translate into other representations.

# 18. Build Validation

Create a simple validation tool that can validate CKR YAML or JSON against the Meta-CKR schema.

At minimum, validation should detect:

missing required ID
unknown knowledge type
duplicate ID where practical
malformed relationship
relationship to missing item where validation context allows
rule without a conclusion
conflict with fewer than two referenced items
information gap without an unknown proposition

Keep validation tooling simple.

Use standard libraries where possible.

# 19. Create Representative Examples

Create small examples that exercise the model.

At minimum:

## Claim example

Two source claims about the same proposition.

## Rule example

A rule such as:

IF employee(X)
AND cleared(X)
THEN authorized(X)

## Defeasible rule example

Something like:

Employees normally have network access.

## Exception example

Suspended employees do not have network access.

## Decision example

A generic decision with:

selected alternative
rejected alternative
rationale
assumption
consequence

Do not make it architecture-specific.

## Conflict example

Two incompatible claims preserved simultaneously.

## Information-gap example

A conclusion that cannot currently be determined because a premise is unknown.

## Provenance example

Show a claim linked to a source document and supporting passage.

# 20. Define Stable Identifier Conventions

Document an initial ID convention, for example:

CLAIM-0001
FACT-0001
RULE-0001
CONSTRAINT-0001
REQ-0001
DECISION-0001
RATIONALE-0001
ASSUMPTION-0001
EVIDENCE-0001
EXCEPTION-0001
CONFLICT-0001
GAP-0001
CONCLUSION-0001

Do not make IDs globally unique across all repositories yet.

Document how namespace/repository identity could later be added.

# 21. AGENTS.md

Create a root AGENTS.md that establishes how Codex should maintain Meta-CKR.

It should include principles such as:

* Meta-CKR is domain-independent.
* Do not introduce application-specific concepts into the core without strong justification.
* Favor minimal additions driven by real downstream use cases.
* Preserve backward compatibility where practical.
* Update schemas, examples, documentation, and tests together.
* Every new core knowledge type must have clear semantics and at least one example.
* Do not introduce a reasoning-engine dependency into the canonical model.
* Record unresolved design questions rather than prematurely solving them.

# 22. README

The README should explain:

* what Meta-CKR is;
* what it is not;
* why it exists;
* the distinction between Meta-CKR and a domain ontology;
* the distinction between Meta-CKR and a knowledge base;
* the distinction between CKR and Ergo/OWL/RDF/Neo4j;
* how downstream KBs are expected to use Meta-CKR;
* how to validate examples.

Include a conceptual diagram similar to:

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

# 23. Document Open Questions

Create a section or file containing unresolved questions discovered during implementation.

Examples may include:

* Should Fact be a subtype of Claim or a distinct type?
* Should Requirement be a specialization of Constraint?
* Should explicit negation be represented structurally or in the proposition language?
* How should rule priority eventually be represented?
* How should namespaces work across multiple KB repositories?
* Should conflicts be generated artifacts or persistent knowledge items?
* How should information requirements map to acquisition actions?
* How should derived conclusions expire when supporting facts change?

Do not force answers merely to complete v0.1.

# 24. Explicit Non-Goals for v0.1

Do NOT implement:

* Ergo integration;
* Prolog integration;
* OWL generation;
* RDF generation;
* Neo4j integration;
* vector search;
* LLM extraction;
* automated ontology generation;
* sophisticated defeasible reasoning;
* theorem proving;
* information acquisition agents;
* continuous monitoring;
* TGEE-specific knowledge;
* Codex Playbook rules.

Those belong to later milestones.

# 25. Final Acceptance Criteria

Meta-CKR v0.1 is complete when:

1. The core concepts are clearly defined.
2. A JSON Schema validates CKR documents.
3. YAML examples exist for all important knowledge types.
4. Provenance, scope, lifecycle, confidence, and relationships can be represented.
5. Conflicts can be represented without resolving them.
6. Missing information can be represented explicitly.
7. Strict and defeasible rules can be distinguished.
8. Decisions can reference rationale, assumptions, alternatives, and consequences.
9. The model contains no dependency on a particular reasoning engine.
10. A developer can understand the representation from the README and examples.
11. Validation tests pass.
12. Open design questions are documented rather than hidden.

When complete, provide an implementation report containing:

* repository structure created;
* core knowledge types implemented;
* major schema decisions;
* examples created;
* validation results;
* unresolved design questions;
* any areas where the proposed Meta-CKR model proved awkward;
* recommendations for Meta-CKR v0.2;
* recommendations for the next experiment: constructing a Codex Playbook KB using Meta-CKR v0.1.

The most important objective is not completeness.

The objective is to create the smallest useful knowledge meta-model that can be tested against real knowledge bases and evolved empirically.
```
