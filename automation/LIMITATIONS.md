# Limits and trust boundaries

## What the portable kit does and does not enforce

| Capability | Included | Requires local integration |
|---|---|---|
| Independent review | Fresh Gemini process and separate Codex CLI, full candidate SHA, JSON and evidence checks | Authenticated reviewer identity, signed receipts, complete source coverage checks and independent human replication |
| Queue | Explicit order, GitHub Issue snapshots, basic label and native blocker checks, optional verified comment and closure | GitHub Projects custom fields, automatic Backlog promotion, cross-repository dependencies, webhooks and team-wide locks |
| Revisions | Two internal attempts per external round, three external rounds per Issue, prior findings included | Cross-plan attempt ledger, incremental review, finding deduplication and multi-Issue batch review |
| Research execution | Auto-edit existing tracked files in a dedicated branch | Experiment schedulers, remote compute, tests requiring write permissions, new files, datasets, notebooks with untracked outputs and specialist safety reviews |
| Resources | Model call timeouts and retry limits | Hard compute, token and API spending enforcement, process-tree termination, approvals and quota monitoring |
| Recovery | Skip verified completed Issues on the same plan | Human reconciliation of partial attempts, interrupted writes, changed plans or expired credentials |

## Read before enabling live execution

- Use an isolated environment, trusted Git hooks and sanitized materials. Remove unrelated connectors, credentials and writable mounts. GitHub CLI, Gemini CLI and Codex CLI can access the operator's environment and may send data to external services. Use an account with read-only Issue access for local trials. Write mode needs permission to comment and close.
- Model instructions are behavioral guidance. Path checks happen **after** editing. They cannot undo commands, reads, ignored files, network requests or side effects. A read-only Codex sandbox does not isolate every integration. An allowlist, digest and local lock do not provide a security boundary.
- Approve the plan privately. Issues, model results and repository text may contain prompt injection. Only title, body, labels, assignees and number are hashed. Comments and Project fields are not monitored. Use the hold or blocked label and stop the process if circumstances change. Concurrent edits can race API checks.
- Live operation depends on installed CLI versions, authentication, plan-mode support, model availability, context length, tool policies, GitHub permissions and rate limits. Permission prompts can interrupt an agent. Do not disable safeguards to force continuation.
- Execution is serial and foreground only. The controller makes local commits. It never intentionally pushes or merges. The close option writes to GitHub before publication of local evidence. Use it only where local technical completion is an acceptable closure rule.
- Exact PASS only. Conditional verdicts require human review. The program cannot prove every file was inspected or every claim is true. Related models can share blind spots. A study can pass technically and still have weak evidence or unacceptable ethical risk.
- The agent-led prompt can cover richer local procedures but relies on the host agent following instructions. It is not a deterministic scheduler. The offline tests simulate the CLIs and GitHub. They do not establish that a particular live installation works. Pilot on disposable materials first.
