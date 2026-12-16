# MMR-001 validation test plan

Copyright (c) 2026 Kritva Robotics Private Limited.
SPDX-License-Identifier: Apache-2.0

| Field | Value |
|---|---|
| Document ID | Supporting material for KSTD-GOV-006 |
| Version | 0.1.0 |
| Status | DRAFT — proposal |
| Scope | Schema and semantic conformance tests |

This plan defines the minimum tests for the programme-level MMR conformance checker. It does not define an authoritative script in `kritva-standard`; programme-level checks belong in `kritva-program` under the existing governance boundary.

## Required positive cases

1. A structurally valid Community review record.
2. A structurally valid Enterprise review record.
3. A source reference with repository, path, full commit SHA, record type, evidence state and source maturity.
4. An external action reference pinned to a source revision.
5. A programme configuration with unresolved settings explicitly marked OPEN.
6. An INCOMPLETE review with unavailable evidence and no approval reference.

## Required rejection cases

1. Unknown programme identity or mismatched programme/repository pair.
2. Invalid review ID or duplicate review ID within one programme.
3. Branch name, tag or abbreviated SHA used as the only evidence pin.
4. Malformed or non-lowercase 40-character Git commit SHA.
5. Missing repository path, source record type or source maturity.
6. Invalid date/date-time or timestamp without timezone; validator format assertion disabled. A run whose validator has no `date-time` format checker (for Python `jsonschema`, `rfc3339-validator` not installed; see the standard, section 14) counts as format assertion disabled.
7. Review period start later than period end.
8. A material finding with no source reference and no explicit evidence limitation.
9. A source reference used by a finding that is absent from the review's source list.
10. Open MMR-owned action without accountable owner.
11. External action without a canonical source reference.
12. MMR-owned action when programme configuration has not authorised an MMR-owned action location.
13. An approval reference pointing to the other programme's approval stream.
14. Unqualified cross-programme decision or milestone identifiers.
15. Source maturity overwritten with an MMR evidence-quality value.
16. STALE, UNAVAILABLE, INCOMPLETE or CONTRADICTORY evidence represented as a positive pass.
17. Attempt to use MMR to modify baseline, approvals, gate closures, milestone acceptance or credit.
18. Attempt to overwrite an approved review without an amendment/supersession link.

## Semantic checks beyond JSON Schema

The checker MUST perform:
- uniqueness checks for review IDs within the configured programme;
- chronological comparison of review-period timestamps;
- referential integrity between findings/actions/escalations and the review's source list;
- resolution of approval references against the correct programme authority stream;
- verification that each source SHA exists in the named repository and the path/record exists at that commit;
- policy checks for source freshness and programme-authorised action ownership;
- append-only/supersession checks for approved review records;
- a negative assertion that validation has no write path to baseline, approval, gate or credit records.

## Test evidence

A conformance run records checker version, schema version, programme configuration revision, tested input commit and result. A passing structural validation is not evidence that a finding is true, that a review is independent or that a programme has approved it.
