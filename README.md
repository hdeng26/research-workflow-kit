# Research Workflow Kit

A practical lab workflow for turning a research question into a reproducible experiment and a human decision. GitHub holds the record, Gemini runs the agreed work, and Codex checks a frozen revision. The researcher decides how to interpret the result.

[Read the three-page field guide](Research-Workflow.pdf) · [Try the worked example](example/README.md) · [Run your first study](docs/playbook.md)

## Automatic review and continuation

- **Already using Gemini or Antigravity?** Give it the [serial handoff prompt](prompts/06-gemini-loop.md) and the [Review Skill](review/research-review/SKILL.md). Gemini calls Codex after internal clearance and continues to the next approved Issue after verified acceptance.
- **Prefer a terminal?** Use the [serial queue runner](automation/README.md) to invoke Gemini, Gemini pre-review and Codex in separate processes. Try the offline tests first.
- **Before running either path**, read [limitations, costs and access requirements](automation/LIMITATIONS.md). The default CLI action only previews the plan.

## The workflow at a glance

~~~mermaid
flowchart TD
    A[Researcher + Codex discuss prior evidence] --> B[Approve a GitHub Issue]
    B --> C[Gemini confirms scope and executes]
    C --> D[Fresh Gemini session checks evidence]
    D -->|Defect| C
    D -->|Clear| E[Independent Codex technical review]
    E -->|Revision within limits| C
    E -->|Blocked or limit reached| H[Human intervention]
    E -->|Pass| Q{Next approved Issue?}
    Q -->|Yes, after verified handoff| C
    Q -->|No| F[Researcher + Codex interpret results]
    F --> G[Record decision on GitHub]
    G -. optional .-> N[Notion reports]
~~~

## Start in five minutes

1. Download the repository ZIP or clone it. For a no-account demo, read the [sample Issue](example/issue.md) and run the command below from the root with Python 3.9 or newer.
2. Compare the output with the [review and decision](example/README.md). Ask what would have been missed if only completion time had been checked.
3. For your own project, copy the [Issue template](.github/ISSUE_TEMPLATE/research.md) and [communication prompts](prompts). Keep private data in an approved environment. You do not need a GitHub Project or Notion to start.

~~~sh
python3 example/check.py
~~~

## Which part should I use?

| If you are… | Start here | Your output |
|---|---|---|
| A supervisor | [Field guide](Research-Workflow.pdf) and [decision prompt](prompts/04-decision.md) | One decision and a reopening condition |
| A researcher | [Playbook](docs/playbook.md) and [planning prompt](prompts/01-plan.md) | Approved question, controls and budget |
| An executor | [Gemini handoff](prompts/02-execute.md) and [delivery template](docs/delivery.md) | Reproducible evidence at one revision |
| A reviewer | [Review Skill](review/research-review/SKILL.md) and [CLI guide](review/README.md) | Findings tied to specific evidence |
| A lab coordinator | [Batch rules](prompts/05-batch.md) and [optional reports](docs/reporting.md) | A bounded queue and a short digest |

## What is automated?

The kit works manually with separate chat sessions. The standalone review helper checks one revision. The optional queue runner repeats that process across an approved list, handles bounded revisions and can comment and close Issues with explicit authorization. Setup, external resource limits, scheduling and GitHub Projects integration remain the operator’s responsibility. Any agent can be replaced by a human using the same inputs and acceptance criteria.

**Technical PASS** means the specified work meets its acceptance criteria under the evidence inspected. A null or negative finding can pass. **Go / Hold / Pivot / Stop** is a separate human decision. AI review cannot certify scientific validity, ethics, safety or publication readiness.

All examples are synthetic. Read the [privacy and review boundaries](docs/playbook.md#privacy-and-access) before using model tools with research material.
