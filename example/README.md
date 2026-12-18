# Worked example | All observations and review events are fictional

Start with [the approved Issue](issue.md). From the kit root run `python3 example/check.py`. Each synthetic record has two completion times and two correctness flags. A 1 means the form agrees with a reference. No real survey took place.

| Result | Long | Short |
|---|---:|---:|
| Median minutes | 10 | 7 |
| Correct records | 94/100 | 90/100 |
| Missing records | 0 | 0 |

**Delivery draft.** “We saved 30% of completion time. Adopt the short form.”

**Internal review — REVISE.** Finding F1. The second criterion is missing. Recalculate agreement on all paired IDs. The reduction is four percentage points.

**Correction.** The time target passes, but the agreement target fails. Add a regression check for the combined rule. The last output must read `Meets both thresholds: False`.

**Internal review — CLEAR.** The revised analysis accounts for all rows and both criteria.

**Independent technical review — illustrative PASS.** Both correct 88, long only 6, short only 2, neither 4. The totals reconcile. The script reports a 30% reduction and a four-point loss. No inference about real respondents is supported. In a real study, attach the exact Git SHA, manifest, cost log and separate reviewer receipt here.

**Human decision — Hold.** Keep the original form. Inspect the six lost correct responses before designing a new version. Reopen only with a new approved protocol and independent evaluation records.
