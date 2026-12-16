# Kritva Monitoring and Management Review Standard

Copyright (c) 2026 Kritva Robotics Private Limited.
SPDX-License-Identifier: Apache-2.0

| Field | Value |
|---|---|
| Document ID | KSTD-GOV-006 (PROPOSED; provisional identifier, Owner confirmation OPEN) |
| Repository | `KritvaOS/kritva-standard` |
| Version | 0.1.0 |
| Status | PROPOSED — not approved |
| Classification | PUBLIC |
| Owner / Approver | Dinesh Annayya (`dineshannayya`) — Owner / sole interim approver |
| Last Updated | 2026-12-16 |
| Approval | PENDING |

> This proposal defines a common review and reporting method. It does not approve a programme, create authority, change a baseline, accept engineering work, close a gate or award credit. AI-generated content is advisory.

## 1. Purpose

The Monitoring and Management Review (MMR) is a periodic, evidence-based review of programme health, delivery, dependencies, risks, issues, gates, decisions and follow-up actions. It consolidates references to authoritative records so that authorised programme reviewers can assess current conditions and decide what requires attention.

MMR is a review mechanism, not a system of record for the underlying engineering or programme entities.

## 2. Scope and ownership

This standard defines reusable requirements, vocabulary, record structure and evidence rules.

- `kritva-standard` owns this common standard, schemas and report template.
- `kritva-program` owns Community MMR configuration, Community review records and Community authority.
- `kritva-enterprise-program` owns Enterprise MMR configuration, Enterprise review records and Enterprise authority.
- Engineering repositories remain authoritative for engineering-owned tasks, risks, issues, dependencies, hazards, reviews and technical evidence.
- Community and Enterprise decision streams, baselines, approvals, gates and records remain independent.

Enterprise may consume Community/public evidence only as explicitly authorised, commit-pinned, read-only input. It must not edit, approve, supersede or imply authority over Community records. Use qualified cross-program identifiers (for example `PUB:D-133` and `ENT:ED-087`). Milestone identity is programme-qualified (for example `kritva-program::V2-M4`).

## 3. Normative language

The terms MUST, MUST NOT, REQUIRED, SHOULD, SHOULD NOT and MAY are to be interpreted as normative requirements. A programme may strengthen a requirement but MUST NOT weaken a MUST or MUST NOT without an approved amendment to this standard.

## 4. Core principles

1. **Single source of truth.** Every decision, baseline, approval, gate, risk, issue, dependency, hazard, engineering task and acceptance has one canonical owner and record.
2. **Reference, do not replicate.** MMR records identify and assess authoritative records; they do not copy mutable descriptions, status, ownership, approval or disposition into a competing register.
3. **Evidence before assertion.** Material findings MUST cite evidence pinned to immutable revisions.
4. **Authority stays local.** A review may recommend, escalate or request action. Only the authority named by the governing programme or engineering process may approve, accept, waive, close or rebaseline.
5. **No credit effect.** MMR publication, validation, review outcome or action closure MUST NOT change task weights, progress, accepted credit or baseline.
6. **Explicit uncertainty.** Missing, inaccessible, stale, conflicting or incomplete evidence MUST remain visible.
7. **Independent records.** Community and Enterprise reviews MUST be separately configured, approved, stored and retained.

## 5. Review record

Each review record MUST conform to `schemas/mmr-review.schema.json` and include:

- unique review identifier within its programme;
- programme identity and review period;
- creation timestamp and schema version;
- commit-pinned source references;
- findings and their MMR assessments;
- references to applicable risk, issue, dependency, gate, milestone and decision records;
- action references or explicitly MMR-owned actions, where authorised;
- escalations and review outcome;
- approval reference or explicit pending/not-required disposition.

Approved records MUST be immutable. A correction MUST be made through a traceable amendment or superseding record; the original record and its approval evidence MUST remain discoverable.

## 6. Evidence and source references

Git-backed evidence MUST identify repository, full 40-character commit SHA and repository path. Branch names and mutable URLs alone are insufficient. CI evidence MUST identify the run and the source commit. External evidence MUST use a stable locator and identify its publisher, revision or retrieval timestamp, and integrity digest where available.

A finding MUST reference at least one source in `source_ids`; every referenced ID MUST resolve to exactly one entry in the enclosing review's `sources` array. An assessment of `NOT_APPLICABLE` MUST include a rationale in `uncertainty` or the finding statement.

Each source reference MUST declare its evidence state: `CURRENT`, `STALE`, `UNAVAILABLE`, `CONFLICTING` or `UNKNOWN`. A state is an MMR observation about retrievability/freshness, not a mutation of the source record's status or maturity.

The MMR author MUST distinguish:
- observed facts;
- source-owner attestations;
- reviewer assessments;
- recommendations;
- decisions made by an authorised human authority.

A successful software check, simulation, AI assessment, completed checklist or merge MUST NOT be represented as physical safety validation, independent human review or programme acceptance unless the governing process explicitly says so and the required authority has recorded it.

## 7. Findings and status vocabulary

Finding assessment values:

- `ON_TRACK`: reviewed evidence supports the configured expectation.
- `WATCH`: an emerging concern or uncertainty warrants monitoring.
- `AT_RISK`: credible threat to an objective, milestone, gate or commitment.
- `BLOCKED`: a specific dependency, decision, authority or condition prevents progress.
- `INCOMPLETE`: required evidence is missing, inaccessible, stale or conflicting; a reliable assessment cannot be made.
- `NOT_APPLICABLE`: the configured review scope explicitly excludes the item, with rationale.

These values describe the MMR assessment only. They MUST NOT be copied into canonical engineering or programme records as their official status.

A review outcome MUST be one of `SATISFACTORY`, `ATTENTION_REQUIRED`, `BLOCKED`, `INCOMPLETE` or `PENDING_APPROVAL`. A review outcome is not an approval, acceptance, gate closure, waiver or milestone completion.

## 8. Risk, issue, dependency, hazard and gate references

MMR MUST use the canonical register or record for each entity. Programme-level risks remain in programme-level risk registers; engineering-level risks remain in the owning engineering repository. A materialised risk may be linked to an issue, but the risk record MUST NOT be silently replaced or deleted.

Safety hazards and safety requirements remain in their designated safety records. MMR may report evidence gaps and escalate them, but MUST NOT declare a hazard safe, accept residual risk, close a safety gate or substitute software evidence for required human/physical review.

Gate status and closure remain controlled by the applicable programme gate-closure record and governing approval process. MMR MUST only report the source's state at the pinned revision.

## 9. Actions

Existing canonical action records MUST be reused and referenced wherever available. MMR MUST NOT create a duplicate action merely to provide a consolidated view.

A programme MAY authorise MMR-owned actions in its configuration. Such actions MUST have a stable ID, accountable owner role or named owner, explicit due-date disposition (`KNOWN` with a date, `UNKNOWN`, or `NOT_APPLICABLE`), status and originating review. Completion evidence MUST be present when status is `COMPLETED`; it MUST NOT be represented as evidence of programme acceptance or gate closure. An MMR-owned action is a follow-up obligation only; it does not authorise changes to task scope, baseline, acceptance, credit or gate state.

The authoritative action-record location and approving authority for each programme are OPEN until recorded in that programme's approved configuration. Until then, MMR may reference existing actions but MUST NOT establish a central action register.

## 10. Programme configuration

Each programme MUST maintain its own configuration conforming to `schemas/mmr-program-config.schema.json`. It defines programme identity, review cadence, required source classes, authoritative record locations, approval route, retention policy and whether MMR-owned actions are permitted.

Community and Enterprise MUST NOT share a mutable configuration, approval ledger, review register or action register. Enterprise public inputs MUST be pinned to exact Community repository commits and explicitly marked read-only.

## 11. Review and approval

The programme configuration MUST identify the review owner, required reviewers, approval authority and any independent-review requirements. The review author MUST NOT self-approve where the programme's governance requires independent approval.

A review that awaits approval MUST remain `PENDING_APPROVAL`. Approval MUST reference the programme's canonical approval record and the exact immutable review revision. A review cannot approve itself.

Approval requirements, reviewer roles, cadence, severity thresholds, retention duration and amendment mechanics are programme decisions; they MUST be recorded in the approved programme configuration or governing policy. They are OPEN in this common proposal until each programme supplies its configuration.

## 12. Validation requirements

A conforming implementation MUST validate:
- JSON Schema Draft 2020-12 structure;
- programme identity and unique review IDs within programme scope;
- timestamp syntax and review-period ordering;
- full commit SHA and repository/path requirements for Git evidence;
- explicit evidence states and no implicit positive status;
- references qualified by repository/programme where identifiers can collide;
- accountable owner and due-date disposition for open MMR-owned actions;
- approval references against the correct programme authority stream;
- immutability and traceability of approved records.

Schema validity MUST NOT be presented as validation of the truth, completeness or adequacy of a finding. Human review remains required under programme governance.

## 13. Prohibited effects

MMR MUST NOT:
- change or approve a baseline, task weight, credit or progress value;
- accept engineering deliverables or close engineering tasks;
- approve safety, security, design, procurement or release gates;
- approve, amend or supersede decisions;
- create waivers or alter sequencing exceptions;
- edit source repositories or refresh pinned public inputs without the source owner's approved process;
- convert unavailable or unverified evidence into PASS, COMPLETE or ACCEPTED.

## 14. Versioning and compatibility

This proposal uses independent semantic versioning for the MMR standard, each schema contract and each programme configuration. The identifiers and versions are independent: the standard ID is `KSTD-GOV-006`, while the schema `$id` values identify their own artefacts. A schema change that removes or changes the meaning of a required field, enum or authority boundary is a breaking change and requires a major version. Additive optional fields may be minor changes. Clarifications that do not alter validation or meaning may be patch changes.

Every review record MUST declare its schema version. Programme configurations MUST declare the compatible standard/schema version. A migration MUST preserve old records and their original validation context.

## 15. Adoption and open decisions

This document is PROPOSED and has no normative force until approved by the Owner of `kritva-standard`.

Open items before adoption:
1. Confirm document ID `KSTD-GOV-006` under the governance roadmap; `KSTD-GOV-001` is already assigned to `GOVERNANCE.md`.
2. Confirm Owner approval and any independent-review requirement for this standard.
3. Confirm programme-specific approval roles, cadence, retention and severity thresholds.
4. Confirm authoritative action-record home in Community and Enterprise before enabling MMR-owned actions.
5. Confirm exact amendment/supersession mechanics and schema compatibility policy.
6. Confirm pilot scope and exit criteria separately in each programme.

## 16. Related artefacts

- `schemas/mmr-review.schema.json`
- `schemas/mmr-source-ref.schema.json`
- `schemas/mmr-action.schema.json`
- `schemas/mmr-program-config.schema.json`
- `templates/MMR_REPORT.template.md`

All related artefacts are PROPOSED and MUST be reviewed together.