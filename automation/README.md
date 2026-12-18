# A serial Gemini → Codex → next Issue loop

Choose a path based on the work you want to delegate.

| Path | Best fit | Who calls Codex? | Who advances the queue? |
|---|---|---|---|
| [Agent-led](../prompts/06-gemini-loop.md) | Gemini or Antigravity with terminal access, lab-specific tools and an approved execution plan | Gemini invokes the helper after an isolated internal review | Gemini follows the Skill and verifies each transition |
| [CLI](research_queue.py) | Small, controlled edits to existing tracked documents or code using evidence already available | A local Python controller invokes Codex after two separate Gemini processes | The controller accepts only an exact PASS, then reads the next approved Issue |
| [Manual](../review/README.md) | First trial, restricted environments, research decisions | A separate reviewer | A human |

**Read [limitations](LIMITATIONS.md) first.** For live use, restrict the environment and set spending limits outside this kit. The CLI path allows automatic file edits and local commits. It is intended for trusted repositories and reviewed tasks only.

## Offline demonstration

In a disposable trusted environment with Python 3.9+, Git and a POSIX filesystem, from the kit root run

~~~sh
python3 -m unittest discover -s tests -v
~~~

Tests use temporary Git repositories, simulated GitHub responses and fake model processes. No provider calls, GitHub writes or credentials are needed. The process test checks that the actual controller and review helper invoke the expected executables in order.

## Set up a two-Issue pilot

1. Use a separate, disposable clone of your **study**, with a clean working tree. Keep this kit and all receipts outside it. Use a GitHub.com origin in standard HTTPS or SSH form. Use a trusted Git configuration and a local commit identity. Check the installed commands with `gh auth status`, `gemini --help` and `codex exec --help`. Authenticate each CLI separately. No keys belong in the plan.
2. Start with two low-risk Issues, such as checking a synthetic results table and updating its interpretation. Put the full acceptance criteria and stop rules in each Issue body. Have the owner approve them and add the exact label `research-ready` to both. The ordered plan controls release. A pending native dependency blocks execution until closed as completed. Review all discussion before launch.
3. From the study root, prepare a dedicated branch. Create and commit any empty destination files before freezing the base. Use a private directory outside both repositories for the plan and logs.

~~~sh
KIT=/absolute/path/to/research-workflow-kit
git switch -c research/pilot
git rev-parse HEAD
mkdir -m 700 ../pilot-control
cp "$KIT/automation/plan.example.json" ../pilot-control/plan.json
PLAN=../pilot-control/plan.json
~~~

4. Edit the plan. Replace the repository, base SHA, Issue numbers, exact tracked paths and limits. Every file that Gemini may change must already be tracked. Set up external quotas. Preview from the study root.

~~~sh
python3 "$KIT/automation/research_queue.py" "$PLAN"
~~~

5. Read each returned title, body, assignee and label list. Check that the repository, budget, data and scope match the owner's approval. Paste each corresponding digest into its approval field. A digest detects drift. It does not confer authority.
6. Choose **one** mode for this plan.

~~~sh
# Local commits and receipts. No GitHub writes by the controller.
python3 "$KIT/automation/research_queue.py" "$PLAN" --run

# Only when explicitly authorized to comment and close each passing Issue.
python3 "$KIT/automation/research_queue.py" "$PLAN" --run --close
~~~

For a native GitHub dependency chain, local mode stops at unresolved dependencies. Use an ordered list of otherwise unblocked Issues for the local demonstration. In close mode, the comment contains only the local revision and verdict digest. Agree in advance how the supervisor will inspect the local deliverables. No branch is published.

## What happens during execution?

1. The controller checks the live Issue, branch and approved snapshot. It refuses open blockers, pull requests and explicit hold labels. A lock excludes another controller in the same local Git repository.
2. Gemini CLI uses auto_edit. The controller checks the resulting tracked diff and commits permitted changes locally. No change, an untracked file, a mode change or an unexpected commit stops the queue.
3. A fresh Gemini CLI process in plan mode inspects the candidate. CLEAR requires the exact SHA, evidence and no findings. REVISE sends findings back to execution. Two internal attempts per external round are allowed.
4. The controller invokes the independent [Codex helper](../review/run_review.py) in read-only mode. REVISION_REQUIRED starts a new edit and internal review. At most three external reviews are allowed per Issue. BLOCKED, malformed output, missing evidence or any CLI error stops the run.
5. PASS writes an acceptance receipt. Close mode also posts a short comment, reads it back, closes the Issue as completed and verifies state. Only then is done.json written. The next Issue starts from this accepted commit on the same local branch.

## Recovery

The plan file has a sibling directory ending in .receipts. Keep it private. It contains the locked plan, Issue snapshots, per-attempt deliveries, internal verdicts, Codex packets and result digests. Reusing the same plan and mode skips verified completed Issues. Do not edit or delete receipts to reset review limits.

A partially completed Issue stops automatic resume. Inspect Git status, model outputs and GitHub activity before doing anything else. An API write may already have succeeded. Reconcile the revision and remaining attempts with the owner, then finish that Issue manually if necessary. For a newly authorized remaining queue, use a fresh plan based on the verified accepted revision. Never replay a consumed budget.

After the last Issue, use [human scientific review](../prompts/04-decision.md).
