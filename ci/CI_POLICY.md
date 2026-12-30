# Continuous Integration Policy

Copyright (c) 2026 Kritva Robotics Private Limited.
SPDX-License-Identifier: Apache-2.0

| Field | Value |
|---|---|
| Document ID | Not allocated (KSTD-GOV-008 proposed) |
| Document | Continuous Integration Policy |
| Repository | `KritvaOS/kritva-standard` |
| Version | 0.1.0 |
| Status | APPROVED |
| Classification | PUBLIC |
| Owner | Dinesh Annayya (`dineshannayya`) |
| Last Updated | 2026-12-30 |

> **Status notice:** This document is APPROVED: the Owner approved version 0.1.0 on 2026-12-30, recorded in section 12. It writes down the CI policy that the Owner gave on 2026-12-29 and proposes how to apply it. No repository has to follow it before its own rollout is approved.

---

## 1. Purpose and scope

Hosted CI minutes cost money, and long jobs slow down every change. This policy keeps the automatic part of CI small and gives long validations to people to start.

It applies to every KritvaOS repository that runs GitHub Actions, public or private. Terms follow RFC 2119 ([GOVERNANCE.md](../GOVERNANCE.md) section 6).

## 2. Two kinds of CI

| | Preflight | Manual validation |
|---|---|---|
| Starts | By itself, on every pull request and every push to the default branch | Only when a person starts it (`workflow_dispatch`) |
| Contains | Light checks (section 3) | Everything else (section 5) |
| Check name | `Preflight (light)` | `Manual / <module> <validation> (<configuration>) @ <commit>` |
| Required to merge | MUST be, where the repository's plan offers required checks | MUST NOT be |
| Is evidence for | The change is well-formed | What the validation covers, at the named commit |

## 3. Preflight

The preflight contains only checks from this list, where the repository has something to check:

- syntax and elaboration of RTL, or a build check of the changed language that stays light;
- lint;
- validation of YAML, JSON and other configuration;
- checks of dependencies and of integration configuration;
- repository hygiene and file headers;
- fast unit tests.

Its budget is two billed minutes. Its timeout MUST NOT exceed 10 minutes. A check that breaks the budget moves to manual validation or is made faster.

## 4. Rules for the preflight

1. It MUST start on every `pull_request` and on `push` to the default branch only. A push to another branch starts nothing, because its pull request already checks the same change.
2. It MUST NOT use `paths`, `paths-ignore` or a branch filter on `pull_request`. GitHub leaves a filtered required check pending, and the pull request can then never be merged.
3. The job behind the required check MUST NOT have an `if` condition, `needs`, or `continue-on-error`. GitHub reports a skipped job as successful, so a skipped check would look passed. A preflight that needs several jobs MUST end in one gate job with `if: always()` that fails unless every other job succeeded.
4. A check that did not run MUST be shown as not run. It MUST NOT be shown as passed.
5. Workflows that pipe output MUST set `defaults: run: shell: bash`. Without it GitHub's default shell has no `pipefail`, and a failed command before a pipe passes.
6. A newer push to a pull request SHOULD cancel the older run (`concurrency` with `cancel-in-progress`).
7. The check name MUST stay the same, and no other workflow may use it.
8. Any failure is a reason not to merge. Where GitHub cannot enforce this, the person who merges checks it.

## 5. Manual validation

These MUST start only by hand. They MUST NOT start on pull request creation, on a new commit, on a push or on a schedule:

| Validation | Name in the form |
|---|---|
| Complete regression of a module | `full-regression` |
| Integration of several modules | `integration` |
| Synthesis | `synthesis` |
| Static timing analysis | `static-timing` |
| Gate-level simulation | `gate-level-simulation` |
| Physical design checks | `physical-design` |
| Randomized regression with many seeds | `random-regression` |
| Coverage measurement | `coverage` |
| Any other job over the budget of section 3 | A name of its own |

A form offers only the validations that the repository can really run. A schedule for a long job needs an Owner decision that names the job, its frequency and its cost.

## 6. Rules for manual validation

1. **Inputs.** The form SHOULD offer the module, the validation, the branch, the commit and the configuration.
2. **Exact commit.** The workflow resolves the selection to one full commit SHA before any job starts. Every job MUST check out that SHA, compare it with the checkout, and stop when they differ. A branch name alone is not enough, because the branch can move.
3. **Identification.** The commit MUST appear in the check name, on the run page and in a machine-readable result. GitHub attaches the check to the head of the branch that the workflow was started from. That can be another commit than the tested one.
4. **Honest result.** A request that cannot run MUST fail. When only part of a request can run, the rest is listed as not run. A run that is limited to one configuration says so and is not a complete result.
5. **Same commands.** CI calls the same targets or scripts that developers call. Moving a job to manual validation MUST NOT remove or weaken a test, an assertion or a script.
6. **Untrusted text.** Values from the form go to scripts through the environment. They are never pasted into a command.
7. **Artifacts.** Logs and reports SHOULD be kept for 90 days. What has to last longer is recorded in the repository with the run and the commit.

## 7. Evidence and merging

1. A task, a test closure or a synthesis claim cites a complete manual run at the exact commit. The preflight is never enough.
2. A pull request that changes implementation or tests names the manual runs on its final commit, or says which are missing. The reviewer decides whether that is acceptable.
3. A run that passed before a later commit counts for the earlier commit only.
4. CI results are software evidence. They are not physical, silicon or safety validation, independent review or Owner acceptance.

## 8. Security

Workflows have read-only permissions unless a job needs more. Actions are pinned to a full commit SHA. Tools have exact versions.

Security checks that a decision made mandatory, such as secret scanning and code scanning, keep the trigger that the decision gave them. This policy does not switch them off.

## 9. Self-check

A repository SHOULD have a script in its preflight that fails when another workflow gets an automatic trigger without being listed as an exception, or when a rule of section 4 is broken.

## 10. Applying the policy to a repository

1. List every workflow: triggers, contents, run times, and whether its check is required.
2. Put each job into the preflight or into manual validation. Record exceptions under section 8.
3. Open one pull request with both workflows. Show that every former check still exists, and what no longer runs by itself.
4. Show a passing and a failing preflight, a passing and a failing manual run, and a manual run of a commit that is not the head of the branch.
5. After the merge, the Owner makes `Preflight (light)` required, and removes required checks that no longer exist. An old name that stays required leaves every pull request pending.
6. Open pull requests take in the default branch, so that they get the new workflow.

GitHub offers a new `workflow_dispatch` workflow only when its file is on the default branch. The first run from the final file is therefore possible only after the merge.

## 11. Open items

| ID | Item | State |
|---|---|---|
| CIP-OI-001 | Approval of this document and of its ID | Document: CLOSED 2026-12-30, approved (section 12). ID: OPEN, Owner |
| CIP-OI-002 | Order of the rollout to the other repositories | OPEN, Owner |
| CIP-OI-003 | Which existing scheduled or security workflows are exceptions under section 8 | OPEN, per repository |

## 12. Approval record

| Field | Value |
|---|---|
| Version | 0.1.0 |
| Status | APPROVED |
| Approver | Dinesh Annayya (`dineshannayya`) |
| Approval date | 2026-12-30 |
| Approval commit | `e519de658d52d7c1fba7952c0ff638acd9ecff3c` (merge of #35; the approved text was last changed in `b7afe6d9f1bb1b8c525e4e5f83f863170599caf9`) |

**Approval statement:** The Owner approved version 0.1.0 as written on 2026-12-30 (chat: "Yes, I approve it", in answer to "Do you approve the policy as written?"). This is Owner approval, not independent review. The change that records it touches status and approval lines only, no rule.
