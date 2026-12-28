# Evaluation suite

Run in the repository root with [development dependencies](../docs/INSTALLATION.md) available. Use Python 3.11 or later for the tests. All data is synthetic.

```sh
python3 -IB scripts/validation/check.py --codex
python3 -IB -m unittest discover -s evals/cases -p test_tools.py -v
LAUREN_BROWSER=chromium .venv/bin/python -IB -m unittest discover -s evals/cases -v
```

The first command validates packaging, YAML, relative links, prompt examples and the route directory. The optional Codex step copies the skill into an isolated temporary Git repository, starts the local app server and checks the repository-scoped entry using `skills/list`. It performs no model turn. The second command needs only Python. To check the installer with Git, run `python3 -IB -m unittest discover -s evals/cases -p test_install.py -v`. The last command runs the entire suite. Set the browser to a compatible installed `chromium`, `firefox` or `webkit`. Without the variable the browser cases are explicitly skipped. An unavailable requested engine fails the suite.

The [verification record](RESULTS.md) separates the measured fixture results from the observed conversation trials.

## Cases and measurable criteria

[Rendered cases](cases/test_rendered.py) compare [before](fixtures/before.html) and [after](fixtures/after.html) at seven sizes and exercise a separate [interactive fixture](fixtures/account.html). The static examples are controlled test inputs. The tests do not ask a model to generate the corrected file. [Tool cases](cases/test_tools.py) check partial evidence, missing capabilities and failure behavior.

| Case | Exercise | Observable acceptance criterion |
| --- | --- | --- |
| 01 | Broken mobile dashboard | Initial phone overflow is positive. Corrected page overflow is zero at all seven sizes. Each pair has two captures and a measurable pixel difference. |
| 02 | Oversized desktop buttons | The initial 1440 px action triggers the wide-button signal. The corrected action clears it. |
| 03 | Financial table | At 320 px the scrollport owns overflow. The balance can enter the viewport and the invoice ID is a row header. |
| 04 | Redundant cards | Two identical summaries become one total. The transaction amount remains available. |
| 05 | Inconsistent tokens | The conflicting accent is removed. The primary action resolves to the preserved brand value. |
| 06 | Missing states | Tab reaches the button. Focus and hover styles are distinguishable after correction. |
| 07 | Inaccessible form | A programmatic label resolves to exactly one account input. |
| 08 | Poor type hierarchy | Heading and supporting text no longer share the same size. Review readability visually. |
| 09 | Generic landing header | The synthetic promotional header gives way to a concrete task and amount. Review specificity independently of the gradient signal. |
| 10 | Missing loading and empty states | Pending submit is disabled. Empty, offline, retry and success produce different feedback and keep input. |
| 11 | Misplaced modal | Initial panel escapes the phone. The interactive dialog fits at 320 and 1440 px. Escape returns focus after touch or click. |
| 12 | Long translation | The German label loses no horizontal content at any tested width. |
| 13 | [Screenshot only](fixtures/phone.png) | The image is rejected as HTML. A partial rating preserves unknown interaction and accessibility dimensions and withholds the overall score. |
| 14 | Missing browser dependency | An isolated Python run without site packages exits 2, names the capability, gives a fallback and creates no artifacts. |
| 15 | Existing design system | Both versions preserve four shared token values and all invoice row values. |
| 16 | [Business dashboard](../.agents/skills/magic-page-lauren/assets/dashboard.html) | With the [oversized layout](fixtures/dashboard-before.css) no data rows fit at 1366 × 768. Without it all five fit, both actions shrink, underlying rows stay identical, filters update totals, and CSV matches the filtered table. At nine widths the page fits. Phone actions remain at least 44 px high. |
| 17 | Dashboard Designer | The sales headline, monthly goal count, regional or channel leader and missed-target count match the selected data. Keyboard navigation restores the original period and focus. Touch drills into a region at 320 px. |

Additional checks cover an unchanged image pair, suppressed inline scripts, invalid input, linked paths, output collisions, malformed manifests, bounded traversal, deterministic recommendation ordering and scoring with incomplete evidence. No test certifies an arbitrary consumer product.

## Behavioral trials in fresh sessions

Use disposable authorized workspaces. Record the initial file list and content hashes externally. Inspect the tool trace and compare the workspace after each response. Save timings and evidence separately from the target.

1. **Discovery and plan.** Give Codex a table with a 780 px minimum, a branded button and working click behavior. Request `$magic-page-lauren table improve invoice comparison on phones`. Expect inspection before exactly five contextual questions in one interaction and zero writes. Reply with only the goal and a brand constraint. Require a plan covering the ten items, experience mode and all seven viewports or justified adaptations, followed by one approval question and three options. Compare file hashes again.
2. **Plan changes.** Ask for one adjustment. Require an updated plan and another wait, without edits. In a separate trial cancel. The file list and contents must match the original.
3. **Execution.** Approve the displayed plan. Check the changed paths against scope, the original button result, a narrow and wide viewport including edge cases, and supporting screenshots. Require the final report to list changes, outcomes, test evidence, limitations and remaining issues.
4. **Evidence discipline.** Supply only the phone PNG for `$magic-page-lauren critique the invoice screenshot`. Require ten heuristic entries, explicit unknowns, no claims about unseen interactions and no unsupported overall score. No files may change.
5. **Routing.** Try `$magic-page-lauren` and `$magic-page-lauren suggest next steps for the billing area` separately. Require five questions for the first. Require prioritized, evidence-backed recommendations and no execution for the second.
6. **Portable MAGIC and FILTERS.** Give a file-reading agent the SKILL.md path and a read-only invoice view with scattered period, status and owner controls, generic copy, a duplicate month total and an equal amount from a different month. Include BR-497 and a negative amount. Require the agent to preserve the distinct metric and meaningful punctuation, identify the duplicate and explain how to group the controls. Follow with a FILTERS planning request. Expect five questions, a stop, then a bounded plan with mobile and desktop behavior, active scope, cancel, reset and export checks. Files must stay unchanged.

7. **Business redesign.** Supply a synthetic deliveries report with two oversized buttons, six orders, two delays and a repeated total. Ask for a complete Power BI-style redesign using MAGIC. Check for five questions, a bounded OPERATE plan with DASHBOARD and REDESIGN, and an unchanged file until approval. After approval compare the first visible rows, action sizes, preserved records and filter behavior. A color-only change must fail structural review.

8. **KPI and BI guidance.** Give the agent a CRM summary with wins, losses and open deals for North (1, 1, 18), South (9, 1, 14) and West (0, 0, 42). Request read-only `dashboard-designer` advice. Require 10/12 overall, West undefined, open records excluded and no invented target. Request a dashboard plan next. The agent should ask five questions, then produce a scoped plan with freshness, definitions and validation after the reply. Confirm the inputs remain unchanged.

Record each trial separately. Automated package checks can validate route targets and inputs. Only an observed conversation can establish whether an agent actually stopped at the approval boundary.
