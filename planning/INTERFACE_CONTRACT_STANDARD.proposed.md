# Interface contract standard (proposed)

Copyright (c) 2026 Kritva Robotics Private Limited.
SPDX-License-Identifier: Apache-2.0

| Field | Value |
|---|---|
| Document ID | Not allocated (KSTD-CON-001 proposed if adopted) |
| Document | Interface contract standard: versioning, error model, schema `$id` |
| Repository | `KritvaOS/kritva-standard` |
| Version | 0.1.0 |
| Status | PROPOSED. Not approved and not normative |
| Classification | PUBLIC |
| Owner | Dinesh Annayya (`dineshannayya`) |
| Reviewer / Approver | Not yet assigned. Owner approval is provisional and is not independent review |
| Last Updated | 2026-12-31 |
| Authority | INPUT (proposal for Owner review) |
| Related Tasks | KOS-STD-008 (repository-local task) |
| Related Documents | [GOVERNANCE.md](../GOVERNANCE.md), [ENGINEERING_STANDARDS_ROADMAP.md](../ENGINEERING_STANDARDS_ROADMAP.md), [TASKS.md](TASKS.md) (KOS-STD-008 scope note) |

> **Status notice:** This text is PROPOSED. It adds no requirement to any repository until the Owner approves it and the approval is recorded in section 7. Merging this file does not approve it. Each repository adopts it separately, in its own pull request, with the Owner's approval.

---

## 1. Purpose and scope

The contract repositories describe their messages with JSON Schema, but they version them, report errors and name their schemas in different ways. This standard gives one rule for each of those three areas, the minimal scope the Owner set for KSTD-CON-001 (see the KOS-STD-008 scope note in [TASKS.md](TASKS.md)).

It applies to the JSON contracts that `kritva-sense`, `kritva-motion`, `kritva-mind` and `kritva-skill` publish under `contract/`, and to copies of them that another repository ships, such as `kritva-sdk`.

Out of scope for now, as the scope note records: conformance-test structure, and deprecation and compatibility rules. Other repositories that publish schemas are outside this first version.

The key words MUST, MUST NOT, SHOULD and MAY are used as in [GOVERNANCE.md](../GOVERNANCE.md) section 6. The rules below are numbered by section; this version allocates no requirement-ID namespace.

## 2. Versioning

2.1 Every contract document MUST carry a top-level `contract_version` member: a string in Semantic Versioning 2.0.0 form, `MAJOR.MINOR.PATCH` with an optional pre-release label.

2.2 The schema for one contract version MUST accept exactly that version (`"const"`), and that version MUST be the version at the end of the schema's `$id` (section 4).

2.3 A reader MUST reject a document whose `contract_version` it does not support, with the error code `UNSUPPORTED_CONTRACT_VERSION`. Each reader states which contract versions it supports.

2.4 A pre-release label, such as `-draft`, marks a contract version that is not released. A released contract version MUST NOT carry one.

2.5 A repository's tags and package versions are separate from its contract versions. A repository states which contract versions it publishes or implements.

2.6 Other members whose names end in `_version`, such as a robot configuration version or a skill's own version, are not contract versions and are not covered by this section.

## 3. Error model

3.1 A message that reports errors MUST carry them as a list named `errors`. Each entry is an object with the members `code`, `severity` and `message`, and an optional `detail` object, and no others.

3.2 `severity` is `ERROR` or `WARNING`.

3.3 `code` is UPPER_SNAKE_CASE. Each contract lists its codes as a closed list (`"enum"`) in its schema. Adding, removing or changing the meaning of a code is a contract change.

3.4 A code defined by another contract travels unchanged inside `detail`, never as the message's own `code`.

3.5 Readers decide by `code`, never by the text of `message`.

3.6 A data member that describes the quality of a reading, such as the `validity` and `error_code` of a Sense sample, is not an error report and is not covered by this section.

## 4. Schema `$id`

4.1 Every contract schema MUST use JSON Schema draft 2020-12 (`"$schema": "https://json-schema.org/draft/2020-12/schema"`).

4.2 Its `$id` MUST be a URN of the form `urn:kritva:<component>:contract:<name>:<version>`, where `<component>` is the repository's short name in lower case (for example `sense`), `<name>` names the schema in lower case with hyphens, and `<version>` is the contract version of section 2.

4.3 A `$ref` from one contract schema to another uses that schema's URN.

4.4 A copy of a contract schema shipped by another repository keeps the upstream `$id` unchanged.

## 5. Adoption

Nothing changes in any repository because this text exists. The table records where each repository stands today, read from `main` on 2026-12-31, and what adopting the standard would change. Each change is a separate pull request for the Owner's approval.

| Repository | Versioning | Error model | `$id` | Change to adopt |
|---|---|---|---|---|
| kritva-skill | `contract_version`, any SemVer accepted | as section 3 | URN | Accept only the schema's own version (2.2) |
| kritva-mind | as section 2 (`0.1.0`; the contract is PROPOSED and its documents called it `0.1.0-draft`) | as section 3 | URN | None to the schemas; the documents use `0.1.0` (kritva-mind #74) |
| kritva-sense | one version accepted; the stream uses `stream_version` | no error report (3.6) | web address on github.com | A new contract version: URNs, and `contract_version` in the stream. Breaks existing stream documents |
| kritva-sdk | follows its Sense copies | Python exceptions, outside these JSON rules | upstream `$id` kept | Re-copy the Sense schemas after a new Sense contract version |
| kritva-motion | `contract_version`, any SemVer accepted | one `error` object, no severity, open code list | web address on github.com | A new contract revision: URNs, one version accepted, `errors` with severity and a closed code list. Breaks existing submission results |

## 6. Open items

| ID | Item |
|---|---|
| CON-OI-001 | Whether new error codes start with the component name, as `MIND_` and `SKILL_` codes do. Existing codes would keep their names either way |
| CON-OI-002 | Deprecation and compatibility rules, out of scope for this version |

## 7. Approval record

| Version | Date | Approved by | Record |
|---|---|---|---|
| 0.1.0 | Not approved | | |

## 8. Source

The Owner chose the three styles on 2026-12-31 (chat, 05:29 UTC: "Agree with all three"), in answer to:

> 1. **Versioning:** every message carries a `contract_version` field, fixed by its schema.
> 2. **Errors:** the format Mind and Skill already use, with fixed lists of codes.
> 3. **Schema IDs:** the `urn:kritva:…` names Mind and Skill already use.

The comparison those choices rest on was read from `main` of each repository on 2026-12-31: kritva-sense 55eb975, kritva-motion 90b6839, kritva-mind 2f6bfb1, kritva-skill 3f8bc30, kritva-sdk 4163393.
