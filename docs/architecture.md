# Architecture

```mermaid
flowchart LR
    A[External report] --> N[Normalize]
    B[ERP report] --> N
    C[Invoice XML] --> X[Parse XML evidence]
    N --> R[Reconcile by invoice key]
    X --> R
    R --> D[Apply explicit decision rules]
    D --> V[Validate]
    V --> O1[Reconciliation result]
    V --> O2[Audit report]
```

## Design choices

- **Explicit rules over opaque scoring:** every classification has a `rule_id`.
- **Human review is a valid outcome:** incomplete evidence is not forced into a conclusion.
- **Blocking validation for malformed input:** required columns and duplicated keys are structural errors.
- **Auditability:** output preserves source-presence flags and the rule that produced each result.
