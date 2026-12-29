# Kritva Management Monitoring and Review Standard

Copyright (c) 2026 Kritva Robotics Private Limited.
SPDX-License-Identifier: Apache-2.0

| Field | Value |
|---|---|
| Document ID | KSTD-GOV-006 (Owner-confirmed identifier; standard approval remains pending) |
| Repository | `KritvaOS/kritva-standard` |
| Version | 0.1.0 |
| Status | DRAFT — proposed for Owner review |
| Classification | PUBLIC |
| Owner / Approver | Dinesh Annayya (interim; not independent) |
| Last Updated | 2026-12-16 |
| Approval | PENDING |

> This proposal defines a reusable management monitoring and review method. It is not approved, does not create programme authority, and does not authorise changes to any programme or engineering record.

## 1. Purpose

This standard defines a repeatable, evidence-based review of programme health, delivery, risks, issues, dependencies, gates, decisions and actions. It gives reviewers a common way to identify deviations, assess evidence freshness and escalate matters to the authority that owns them.

MMR is a review and reporting layer. It is not a planning system, risk register, issue tracker, approval ledger, acceptance mechanism, gate authority or source of programme credit.

## 2. Scope and applicability

This common standard is intended for independent configuration by:
- Community programme: canonical identity `kritva-program`.
- Enterprise programme: canonical identity `kritva-enterprise-program`.

Each programme MUST own its own configuration, review records, approval references and follow-up. The two programmes MUST NOT share a mutable MMR record store or approval stream.

Engineering repositories remain authoritative for their own engineering facts and records. A programme may consume their evidence only through the source-registration and review processes it already governs.

## 3. Authority boundaries

1. `kritva-standard` owns this reusable method, schemas and templates.
2. Each programme owns its configuration, review cadence, review records, approval authority, escalation route and programme-specific thresholds.
3. Engineering repositories own their engineering task facts, test evidence, risk/issue records and engineering reviews.
4. The programme's existing decision log, baseline, approvals, gate-closure records and acceptance process remain authoritative.
5. Enterprise consumption of Community information is read-only and commit-pinned. It MUST NOT edit, approve, overwrite or reinterpret Community records as Enterprise authority.
6. MMR findings and actions MUST NOT approve acceptance, award credit, change baselines, close/reopen gates, waive requirements or complete milestones.

## 4. Review principles

A review MUST:
- state its programme identity, period, reviewer and source cutoff;
- distinguish observed facts, source-owner attestations, reviewer assessments and unresolved assumptions;
- cite immutable source revisions for material findings;
- preserve the maturity and authority of each source record;
- expose stale, missing, inaccessible, contradictory and incomplete evidence;
- assign an escalation to the authority that can decide it;
- preserve a traceable history of approved review records and corrections.

A review SHOULD be proportionate to programme risk and activity. Cadence and thresholds are programme configuration, not universal defaults.

## 5. Review scope

A configured review may consider:
- milestone and workstream progress;
- delivery variance and schedule dependencies;
- risk and issue exposure;
- engineering and programme gate status;
- decision dependencies and unresolved approvals;
- evidence quality, completeness and freshness;
- open actions and overdue follow-up;
- cross-programme dependencies, where explicitly authorised.

A review MUST NOT infer completion from a commit, merge, CI success, generated dashboard, task status label or AI summary alone. It MUST consult the owning acceptance and approval records where acceptance is relevant.

## 6. Evidence and canonical references

Every material finding MUST reference one or more canonical source records or explicitly state why evidence is unavailable.

A Git-backed source reference MUST include:
- repository identity;
- repository-relative path;
- full 40-character commit SHA;
- record type and record identifier, where the source has them;
- source maturity as recorded at that pinned revision.

Branch names and mutable URLs MAY be included as navigation hints but MUST NOT be used as evidence pins.

A reference identifies the source; it does not copy the source's mutable status, owner, approval or description into MMR. Reviewers MAY record a concise assessment of what the pinned evidence means for the review, clearly labelled as an MMR assessment.

Where a source has no stable record ID, cite its path and commit and identify the relevant heading, row or section. Do not invent an ID.

## 7. Source maturity and evidence quality

The MMR vocabulary is:
- `CURRENT`: source is available and within the configured freshness window.
- `STALE`: source exists but is older than the configured freshness window.
- `UNAVAILABLE`: source could not be retrieved or accessed.
- `INCOMPLETE`: source is present but does not contain enough evidence for the finding.
- `CONTRADICTORY`: authoritative sources disagree and the conflict is unresolved.

Source maturity (for example `PROPOSED`, `DRAFT`, `APPROVED`) is a separate field and MUST be copied faithfully from the pinned source. It is not replaced by the MMR evidence-quality state.

A review MUST NOT convert STALE, UNAVAILABLE, INCOMPLETE or CONTRADICTORY evidence into a pass. If material evidence is unresolved, the review outcome MUST disclose that limitation.

## 8. Risks, issues, dependencies and gates

MMR MUST reference the canonical record owner:
- Programme-level risks and issues remain in programme registers.
- Engineering risks and issues remain in the owning engineering repository's canonical register.
- Dependencies remain in the owning dependency map/register.
- Safety hazards remain in the authoritative safety requirements and hazard records.
- Gate state and closure remain in the programme's protected gate records and applicable engineering evidence.

MMR MUST NOT create a parallel risk or issue register. It MUST NOT copy a source record's mutable status or approval state. A finding may state an MMR assessment (for example WATCH or ESCALATE), which is explicitly not the source record's status.

## 9. Actions

An action reference SHOULD point to an existing canonical action/task/issue record. The reference MUST include its owner, due date and status only as observed at the pinned source revision, not as an independently maintained copy.

A programme MAY define an MMR-owned action location in its configuration. Until it does so, an MMR review MUST NOT silently create a new central action register. Every open MMR-owned action MUST have an accountable owner. An unknown due date MUST be represented explicitly as `null` with an explanatory note; it MUST NOT be fabricated.

An MMR action is a request for follow-up, not approval to modify a baseline, engineering task, gate, acceptance result or decision record.

## 10. Review outcomes and assessments

The review outcome vocabulary is:
- `ON_TRACK`: reviewed scope has no unresolved material exception based on available evidence.
- `WATCH`: material concern requires monitoring or follow-up.
- `ESCALATE`: a decision or intervention is required from an identified authority.
- `INCOMPLETE`: evidence or review coverage is insufficient to support a reliable conclusion.

These are MMR outcomes only. They MUST NOT be mapped automatically to programme readiness, acceptance, gate status, credit or milestone completion.

## 11. Decisions, approvals and escalation

The MMR record contains an approval reference, not an approval grant. Approval requirements, approver identities, role eligibility and escalation destinations MUST be defined by the owning programme and remain consistent with its existing approval procedure.

A reviewer MUST NOT claim independent review where the reviewer is also the implementation owner or where the programme's independence requirement is not met. AI-generated analysis is advisory and MUST NOT be represented as human approval.

Cross-programme decision references MUST be qualified, for example `PUB:D-133` and `ENT:ED-087`. Milestone identities MUST be programme-qualified, for example `kritva-program::V2-M4`; equal local IDs do not imply equal milestones.

## 12. Record lifecycle and corrections

A submitted review record is a point-in-time report. An approved review record MUST NOT be silently overwritten. Corrections MUST be made through a new amendment or superseding review record that references the prior record and explains the correction.

The programme configuration MUST specify who may submit, review, approve, amend and supersede records, and the retention policy. These controls are OPEN until approved separately for each programme.

## 13. Data protection and public/private boundary

Community and Enterprise records MUST remain in their respective repositories and authority domains. Public MMR material MUST NOT expose Enterprise-only data, private infrastructure details, personal data or credentials.

Enterprise may reference public Community evidence using immutable public commits. Community records MUST NOT contain or depend on private Enterprise material.

## 14. Validation and conformance

A conforming implementation MUST validate review records, source references, action references and programme configuration against the schemas published alongside this standard.

Validation MUST enable JSON Schema Draft 2020-12 format assertion for date-time and date values. Cross-field and referential checks that JSON Schema cannot express MUST be performed by the programme-level conformance checker.

Note (informative): format assertion depends on the validator's installed format checkers. With the Python `jsonschema` package, `date` is asserted as installed, but `date-time` is asserted only when the optional `rfc3339-validator` package is also installed; without it a timestamp with no timezone is accepted silently. A run that cannot assert `date-time` does not meet this section. `jsonschema` 4.26.0 with `rfc3339-validator` 0.1.4 asserts both formats (checked 2026-12-16 against the examples published with this standard). A programme's conformance checker should pin the validator and format-checker versions it uses, so that a result does not depend on the environment it runs in.

Validation MUST check:
- required fields, types, identifiers and timezone-aware timestamps;
- period ordering and full commit SHA format;
- programme identity and qualified cross-programme references;
- unique review IDs within a programme;
- evidence-quality and source-maturity separation;
- owner presence for open MMR-owned actions;
- approval-reference shape and programme ownership;
- no branch-only evidence pin;
- no automatic mutation of baseline, approval, gate or credit records.

Schema validity does not establish the truth of a finding, the adequacy of evidence, independent review or programme approval.

## 15. Programme configuration requirements

Each programme configuration MUST declare:
- canonical programme identity and repository;
- standard and schema versions in use;
- review cadence and reporting period rules;
- configured scope and source repositories;
- freshness policy;
- review, approval and escalation authorities;
- severity/threshold policy, if used;
- canonical action-record policy and location, or an explicit statement that MMR-owned actions are disabled;
- retention, amendment and supersession rules.

Unresolved values MUST be marked OPEN. They MUST NOT be inferred from the other programme's configuration.

## 16. Versioning and compatibility

The standard and schemas use semantic versioning independently of programme release versions. A breaking schema or normative change requires a MAJOR version increment and migration guidance. Additive optional fields may use a MINOR increment. Editorial corrections that do not change meaning may use a PATCH increment.

A programme MUST pin the exact standard/schema version it adopts. Updating a pin is a controlled programme change and does not retroactively alter approved historical reviews.

## 17. Open decisions — not approved by this proposal

| ID | Decision | State |
|---|---|---|
| MMR-OI-001 | Confirm formal document ID KSTD-GOV-006 and working designation MMR-001 | CLOSED 2026-12-24: the Owner confirmed the identifier and working designation (commit `35f15cb`, 2026-12-05), and on 2026-12-24, asked which of two documents that both named KSTD-GOV-006 keeps it, chose this standard (Owner, chat: "Yes to both", in answer to "1. Two documents share the ID KSTD-GOV-006: A, the MMR standard keeps it and the proposed review-register document gets a new ID"). The review-register convention now proposes KSTD-GOV-007 instead. Standard approval is not part of this item and remains pending |
| MMR-OI-002 | Community review cadence, authorities and escalation route | OPEN — programme owner |
| MMR-OI-003 | Enterprise review cadence, authorities and escalation route | OPEN — Enterprise owner |
| MMR-OI-004 | Canonical action-record home for each programme; MMR-owned actions remain disabled until approved | RESOLVED BY SEPARATE PROGRAMME DECISIONS: PUB:D-197 and ENT:ED-113 each locate the programme-local register at `v2/planning/mmr/actions.json`; no shared register |
| MMR-OI-005 | Programme-specific freshness windows and severity thresholds | OPEN |
| MMR-OI-006 | Retention, amendment and supersession controls for approved records | OPEN |
| MMR-OI-007 | Whether particular review classes require an independent human reviewer | OPEN |
| MMR-OI-008 | Adoption dates and pinned schema versions in both programmes | OPEN |

## 18. Approval record

| Field | Value |
|---|---|
| Document ID | KSTD-GOV-006 |
| Version | 0.1.0 |
| Status | DRAFT |
| Owner / Approver | Dinesh Annayya (interim) |
| Approval date | PENDING |
| Approval commit | PENDING |

**Approval statement:** This proposal is not an approved KRITVA standard until the Owner explicitly approves this version and records approval against the applicable repository commit. The Owner's confirmation of MMR-OI-001 establishes the document identifier and working designation only; it is not approval of this standard or resolution of MMR-OI-002 through MMR-OI-008.

---

**End of proposal**
