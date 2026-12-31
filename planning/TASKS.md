# kritva-standard tasks

| Property | Value |
|---|---|
| Document | Task inventory for `KritvaOS/kritva-standard` |
| Status | PROPOSED (not registered in kritva-program; no weight, no credit) |
| Owner | Dinesh Annayya (`dineshannayya`) |
| Last Updated | 2026-12-30 |

These IDs let commits in this repository carry a `Task:` footer under the Kritva commit format. They are repository-local proposals. Nothing here is a baselined program task, and a status word is not an acceptance. Acceptance follows [common/acceptance/ACCEPTANCE_STANDARD.md](../common/acceptance/ACCEPTANCE_STANDARD.md).

| ID | Task | Execution status (reported) | Source |
|---|---|---|---|
| KOS-STD-001 | Foundation: governance, README, VLSI index corrections | DRAFTED, awaiting Owner review | Roadmap phase 0 |
| KOS-STD-002 | Migrate common specifications from kritva-program and kritva-core (hash-verified copies) | COPIES WRITTEN; cleanup pending | Roadmap phase 1, D-4 to D-6 |
| KOS-STD-003 | Copyright rollout to `Kritva Robotics Private Limited` across repositories and header lints | NOT_STARTED (execution plan Owner-approved 2026-12-03; rollout not started) | D-1, A-D06, TLS-OI-001 |
| KOS-STD-004 | Engineering Contract approval, pin and program-level pin check | NOT_STARTED (interim authority decided by the Owner 2026-12-19, Q-OD-01: the acceptance standard controls and the contract stays DRAFT; review of the contract for possible approval or revision not started) | GOV-OI-003 |
| KOS-STD-005 | Old-copy pointers and cleanup in kritva-program and kritva-core | NOT_STARTED | GOV-OI-004 |
| KOS-STD-006 | Checker drift control: replacement of differing local copies and the program-level hash check | IN_PROGRESS (replacement set prepared, not applied) | D-12 to D-14 |
| KOS-STD-007 | KSTD-SW-001 software engineering standard | NOT_STARTED | Roadmap phase 3 |
| KOS-STD-008 | KSTD-CON-001 interface contract standard | DRAFTED, awaiting Owner review: PROPOSED text in [INTERFACE_CONTRACT_STANDARD.proposed.md](INTERFACE_CONTRACT_STANDARD.proposed.md) (scope set to minimal by the Owner on 2026-12-22 and confirmed on 2026-12-29; see [scope note](#kos-std-008-kstd-con-001-scope-note-2026-12-23)) | Roadmap phase 3 |
| KOS-STD-009 | KSTD-EMB-001 embedded and real-time control standard | NOT_STARTED | Roadmap phase 4 |
| KOS-STD-010 | KSTD-MECH-001 mechanical standard (planning text only while hold D-003 applies) | NOT_STARTED | Roadmap phase 4 |
| KOS-STD-011 | VLSI continuation: APB profile, RTL library manifest, Edge namespace, KVRF versioning, toolchain baseline | NOT_STARTED (defaults approved 2026-11-15) | Roadmap phase 5 |
| KOS-STD-012 | Repository hygiene: AGENTS, SECURITY, CONTRIBUTING, CODEOWNERS, task record | DRAFTED | Acceptance standard section 7 |
| KOS-STD-013 | Rename `VLSI/` to `vlsi/` and update path references | DONE 2026-11-15 (Owner ran the rename; references updated) | CMN-OI-008 |
| KOS-STD-014 | Bring kritva-standard to contract section 8 for documents-only repositories: add the `secret-scan` and `commit-message-check` workflows and a local commit checker (base copy) | DRAFTED (files prepared; awaiting merge) | Contract review 2026-11-16 |
| KOS-STD-015 | Per-repository review register convention: proposal text only (`planning/REVIEW_REGISTER_CONVENTION.proposed.md`); not adopted, nothing mandatory | DRAFTED, awaiting Owner review | Owner request 2026-11-23 |
| KOS-STD-016 | Prepare MMR-001 shared governance standard, schemas and report template for Owner review | DRAFTED — proposal branch; not approved or baselined | KSTD-GOV-006 (identifier confirmed, MMR-OI-001 closed 2026-12-24); MMR implementation-readiness review |
| KOS-STD-017 | CI policy: light automatic preflight, long validations started by hand (`ci/CI_POLICY.md`) | DONE 2026-12-30 (policy approved by the Owner; the rollout to each repository is approved separately) | Owner request 2026-12-29 |

## Scope notes

### KOS-STD-008: KSTD-CON-001 scope note (2026-12-23)

Source: Owner instructions of 2026-12-22, 17:20 UTC: "Keep KSTD-CON-001 minimal." The decision paper the Owner answered defined minimal as versioning, the error model and `$id` style, the three areas where the repositories differ today. This note records that scope for audit finding KCI-X-05 (kritva-program issue #306). It is not the standard and adds no rule.

| | Areas |
|---|---|
| In scope | Versioning; the error model; `$id` style |
| Out of scope for now | Conformance-test structure; deprecation and compatibility rules |

Anything else is outside this first scope until the Owner widens it. That includes the other items the roadmap's phase 3 row lists for KSTD-CON-001 (conformance IDs, deferred-item counting).

Confirmed: the Owner confirmed this scope, including what is out of scope for now, on 2026-12-29 (chat: "Agree with all seven", in answer to "4. **Interface standard:** keep the scope you merged in Standard #29.").

The task stays NOT_STARTED: no text of KSTD-CON-001 exists, and this note sets its scope only. Writing the standard, and choosing which repositories cite it first, are separate steps for Owner review.

Update (2026-12-31): the Owner chose the style for each of the three areas (chat, 05:29 UTC: "Agree with all three"). The PROPOSED text is [INTERFACE_CONTRACT_STANDARD.proposed.md](INTERFACE_CONTRACT_STANDARD.proposed.md); the task is DRAFTED and awaits Owner review. Adopting the text in each repository is a separate step.
