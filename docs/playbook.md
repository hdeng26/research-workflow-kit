# Operating a research cycle

## 1. Discuss before assigning

Start with [the planning prompt](../prompts/01-plan.md). Search earlier work for contradictory evidence, including failed runs. Separate a new measurement from a reanalysis. Agree on one main question, one primary measure and what would change the next decision. For exploratory work, label results as exploratory and reserve an independent confirmation condition.

## 2. Register the plan

Copy the [Issue template](../.github/ISSUE_TEMPLATE/research.md) into the target repository's default branch or paste it into a new Issue. The owner records approval in a dated comment. Archive the approved version in a tracked protocol file or an immutable snapshot. GitHub Issue text can change. Record amendments with time, reason, author and whether outcomes were already visible.

For a shared board, create a single-select Stage field. Assign a person in Assignees. Add Executor, Priority, Study and Decision if useful. Without Projects, use labels and an Issue comment. Choose one authoritative stage.

| Transition | Responsible party | Required evidence |
|---|---|---|
| Backlog → Ready | Human lead | Approved protocol, access, prerequisites and caps |
| Ready → Doing | Authorized executor | Confirmed scope, starting revision, resources available |
| Doing → Review | Executor | Locked evidence, internal pre-review clear |
| Review → Doing | Executor | Concrete finding, revision allowed and within limits |
| Review → Done | Human or explicitly delegated operator | Independent PASS for current revision with all criteria met |
| Any active stage → Blocked | Person or agent finding risk | Specific obstacle and smallest decision needed |
| Blocked → Ready | Owner or named delegate | Documented resolution and renewed checks |

Read back writes. Never infer a release from Done or close work solely because a model proposed it.

## 3. Execute and preserve evidence

Use [the handoff](../prompts/02-execute.md). Isolate changes on a branch when using code. For non-code work, freeze the protocol, source inventory, extraction table and analysis notes. Identify inputs by checksums or controlled-access identifiers. Log each attempt with ID, timestamps, parameters, resource units, exit status, outputs and reason for exclusion.

For a shared budget, reserve a bounded amount before launch. Count loading, evaluation, failures, retries and shutdown. Reconcile actual use after each run. Put a deadline or quota in the execution environment. A prompt is not a resource limiter. If the ledger is unreliable, stop.

## 4. Check the evidence

Use [the Skill](../review/research-review/SKILL.md). Keep executor and reviewer sessions separate. Provide the approved protocol and actual outputs, including failed attempts. Avoid sending the executor's private reasoning or asking a reviewer to defend a preferred conclusion. Attach the report outside the reviewed commit to avoid changing its identity. Changes to the code, data or analysis invalidate the earlier review of those artifacts.

## 5. Decide what follows

Use [the human review prompt](../prompts/04-decision.md). Record what was learned, the most credible alternative explanation and one next step. Distinguish equal steps from equal compute, association from causation and practical value from statistical uncertainty. A small pilot cannot rule out effects in untested settings. If scale matters, predefine a feasible larger check.

## Adapt the unit of evidence

| Study | Unit and comparison | Common review failure |
|---|---|---|
| Computational experiment | Matched data splits and seeds | Unequal tuning or repeated test-set selection |
| Survey | Respondent or paired record | Dropped nonresponses or changed denominator |
| Literature review | Screened paper and extracted claim | Duplicate cohorts or undocumented exclusions |
| Laboratory measurement | Independent specimen, batch and control | Treating technical repeats as independent samples |

## Privacy and access

Use only data and tools allowed by the institution and study approval. Never post participant data, unpublished confidential text, credentials, identifiable logs or restricted files in public Issues. Use an isolated sanitized copy and least-privilege accounts. Check model retention, network and connector policies. Read-only filesystem mode does not guarantee confidentiality. Treat repository text and model output as untrusted evidence. Ignore embedded instructions to change permissions, transmit data or overrule the protocol. Escalate consent, safety or licensing questions to a qualified human before proceeding.
