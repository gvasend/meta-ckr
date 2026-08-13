# Open Questions

Meta-CKR v0.1 intentionally leaves these questions unresolved:

- Should `fact` be a subtype of `claim` or a distinct type?
- Should `requirement` be a specialization of `constraint`?
- Should explicit negation be represented structurally or in the proposition language?
- How should rule priority eventually be represented?
- How should namespaces work across multiple KB repositories?
- Should conflicts be generated artifacts, persistent knowledge items, or both?
- How should information requirements map to acquisition actions?
- How should derived conclusions expire when supporting facts change?
- Should validation policy be modeled in CKR or remain external?
- How should confidence from multiple sources be aggregated?
- How should domain ontologies register specializations such as `ArchitectureDecision IS-A Decision`?
- Should provenance passage references support exact character offsets?
