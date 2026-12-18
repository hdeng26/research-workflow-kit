# Running the review

For automatic continuation see [the queue guide](../automation/README.md) and [limitations](../automation/LIMITATIONS.md). This page documents the single-review helper.

## Manual path

Open [SKILL.md](research-review/SKILL.md) as instructions. No installation is required. If your agent supports local skills, import the research-review folder using its normal mechanism. Give role A and role B in [the review prompt](../prompts/03-review.md) to separate sessions. Keep both receipts with the delivery. Never paste restricted evidence into a new service.

## Optional Codex CLI helper

Requirements are Python 3.9+, Git and an authenticated Codex CLI supporting the flags in run_review.py. Check local policy, tool permissions and inference costs first. Use an approved, sanitized, clean Git checkout. Remove unnecessary connectors and secrets. The CLI can transmit model inputs. Read-only sandboxing limits local writes but cannot guarantee data isolation.

1. Complete Stage A, then create an external plain-text packet containing the approved Issue, baseline commit, acceptance criteria, evidence paths, protocol and budget. Start it with exactly the following two lines, substituting the real commit. The helper checks this declaration but cannot authenticate it.

~~~text
INTERNAL: CLEAR
REVISION: <full Git commit SHA>
~~~

2. From the candidate repository root, run the helper by path. Keep packet and output outside that repository. Use a new output filename for each attempt.

~~~sh
python3 /path/to/kit/review/run_review.py ../packet.txt ../review-01.json --check
python3 /path/to/kit/review/run_review.py ../packet.txt ../review-01.json
~~~

The first command checks local prerequisites only. The second requests one model review. Exit 0 means a structurally valid PASS, 2 means revisions required, 3 means blocked, and other nonzero exits mean failure. Never use exit status alone to authorize a merge or new experiment. Inspect the output, revision, evidence and access record. The operator maintains counters and cost limits. The helper does not verify provider identity, sign results or enforce a campaign ledger.
