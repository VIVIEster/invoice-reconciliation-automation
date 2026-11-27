# Case study — Invoice reconciliation automation

## Problem

The original professional workflow required people to compare invoice information across
multiple operational sources and supporting files. The difficult part was not only finding
differences, but deciding what could safely be concluded from incomplete or conflicting
evidence.

## Public reconstruction

This repository uses a deliberately small synthetic dataset. It reproduces the reasoning
pattern without reproducing employer code, client data, proprietary rules or production
documents.

The demo includes examples of:

- records present in both sources;
- records missing from the ERP;
- ERP-only records;
- canceled documents;
- amount mismatches;
- missing XML evidence;
- XML/source mismatches;
- cases that require human review.

## Professional contribution represented by this case

- process analysis;
- mapping data sources and dependencies;
- business-rule and exception modeling;
- validation criteria;
- functional testing;
- operational rollout and continuous improvement.

## Evidence

The professional project that inspired this reconstruction was used in production across
multiple companies and business units. Operational estimates indicated reductions of about
50% in manual checking time in one workflow group and more than 83% in another.

These are operational estimates, not instrumented benchmark measurements.
