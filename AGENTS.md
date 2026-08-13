# Meta-CKR Maintenance Guidance

Meta-CKR is a domain-independent canonical knowledge representation for managed knowledge. Maintain it as a small, extensible meta-model that downstream knowledge bases can exercise and refine.

## Core Rules

- Keep Meta-CKR domain-independent.
- Do not add TGEE-specific, Codex Playbook-specific, software-development-specific, or other application-specific concepts to the core.
- Treat Ergo, OWL, RDF, Neo4j, property graphs, and other systems as projections or compiled forms, not as the canonical model.
- Favor minimal additions driven by real downstream use cases.
- Preserve backward compatibility where practical.
- Update schema, examples, documentation, and tests together.
- Every new core knowledge type must have clear semantics and at least one example.
- Preserve provenance, uncertainty, conflict, scope, lifecycle state, and confidence as first-class concerns.
- Record unresolved design questions instead of prematurely solving them.

## Change Expectations

When changing the core model:

1. Explain the semantic need.
2. Keep the representation readable as YAML or JSON.
3. Avoid hidden engine dependencies.
4. Add or update JSON Schema validation.
5. Add or update representative examples.
6. Add or update tests for validation behavior.
7. Document any migration concern.

## Non-Goals for v0.1

Do not add integrations for reasoning engines, graph databases, vector search, automated extraction, theorem proving, acquisition agents, or continuous monitoring in the core repository unless a later milestone explicitly changes scope.
