# AS-IS / TO-BE

## AS-IS — manual workflow

```mermaid
flowchart TD
    A[Export reports] --> B[Open files separately]
    B --> C[Search invoice by invoice]
    C --> D[Check supporting XML / status]
    D --> E{Clear conclusion?}
    E -- Yes --> F[Manually classify]
    E -- No --> G[Investigate exception]
    F --> H[Update working spreadsheet]
    G --> H
```

Typical problems:

- repeated searching and copying;
- inconsistent treatment of edge cases;
- dependence on individual knowledge;
- difficult review of how a conclusion was reached.

## TO-BE — structured reconciliation

```mermaid
flowchart TD
    A[Load sources] --> B[Validate structure]
    B --> C[Normalize identifiers]
    C --> D[Reconcile records]
    D --> E[Apply documented rules]
    E --> F[Separate resolved cases from review]
    F --> G[Generate result]
    F --> H[Generate audit trail]
```

The automation does not remove human judgment. It moves human attention from repetitive
comparison to exceptions that actually require analysis.
