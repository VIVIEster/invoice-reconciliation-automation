[English](./README.md) · [Português](./README.pt-br.md)

# Invoice Reconciliation Automation

A case study on automating a rule-based reconciliation workflow across multiple operational data sources.

This public repository is a **clean-room reconstruction of a type of problem I solved professionally**. The implementation, sample files and business rules were recreated with synthetic data. No employer source code, client data or proprietary documents are included.

## Context

The original workflow involved checking whether invoice records available in external fiscal sources were correctly represented in internal operational systems.

The process required comparing multiple reports, structured files and supporting documents while accounting for exceptions such as missing records, canceled invoices, unavailable XML files and cases that could not be safely classified automatically.

Because the workflow depended heavily on manual checking, it was time-consuming and difficult to scale consistently across multiple companies and business units.

## My role

I worked across the process from problem analysis to operational validation, including:

- understanding the existing workflow;
- identifying data sources and dependencies;
- mapping business rules and exceptions;
- defining expected behavior for incomplete or conflicting data;
- supporting the implementation of the automation with AI-assisted development;
- designing validation criteria;
- testing outputs against operational references;
- documenting behavior and edge cases;
- supporting deployment and continuous improvement.

## From manual checking to a structured workflow

```text
External fiscal report ─┐
                        │
ERP report ─────────────┼──> Normalize
                        │       ↓
Invoice XML files ──────┤    Reconcile
                        │       ↓
Event / status data ────┘    Apply rules
                                ↓
                             Validate
                                ↓
                     ┌──────────┴──────────┐
                     ↓                     ↓
              Reconciliation          Audit report
                 result
```

The goal was not simply to find differences.

The workflow also needed to determine **what could be concluded safely from the available evidence**, what required human review and when missing information should block or only warn the user.

## Example decision model

The public demonstration uses synthetic cases such as:

| Scenario | Expected result |
|---|---|
| Record exists in both sources | Reconciled |
| Record exists externally but not in ERP | Missing / requires analysis |
| Record exists only in ERP | Exception |
| Invoice is canceled | Excluded or classified accordingly |
| Required XML is unavailable | Insufficient evidence / review |
| Sources disagree | Flagged for audit |
| Required source structure is missing | Processing blocked |

The exact rules used in the professional environment are not reproduced here.

## Operational impact

The professional project that inspired this case was deployed in production across multiple companies and business units.

Operational estimates indicated:

- approximately **50% reduction** in manual checking time for one group of workflows;
- **more than 83% reduction** for another;
- more consistent outputs and reduced dependence on repetitive manual comparison;
- greater focus by the operational team on exceptions instead of data preparation.

These figures are operational estimates rather than instrumented performance measurements.

## Public demo

This repository will contain a simplified implementation built specifically for demonstration.

The demo will:

1. read synthetic operational reports;
2. normalize identifiers and fields;
3. parse synthetic invoice XML files;
4. reconcile records across sources;
5. apply a small set of explicit business rules;
6. separate automatically resolved cases from exceptions;
7. generate a reconciliation report;
8. generate an audit report;
9. validate expected behavior through automated tests.

## Planned structure

```text
invoice-reconciliation-automation/
│
├── README.md
├── README.pt-BR.md
│
├── docs/
│   ├── case-study.md
│   ├── architecture.md
│   └── images/
│
├── sample-data/
│   ├── external_report.xlsx
│   ├── erp_report.xlsx
│   └── xml/
│
├── src/
│   └── reconciliation_demo.py
│
├── output/
│   ├── reconciliation_result.xlsx
│   └── audit_report.xlsx
│
├── tests/
│   └── test_reconciliation.py
│
├── requirements.txt
└── .gitignore
```

## What this case demonstrates

`Process Analysis` · `Business Rules` · `Data Reconciliation` · `Automation` · `Data Quality` · `Functional Testing` · `Python` · `XML` · `Excel` · `AI-assisted Development`

## Confidentiality

This repository does not contain:

- client names or identifiers;
- real invoice keys or tax documents;
- employer source code;
- proprietary business rules;
- internal infrastructure information;
- production files.

All public examples are synthetic and were created specifically for this portfolio.
