# SUGGEST

Inspect the target first. Reuse one evidence record. For missing context verify the correct app root and alternative documentation. Rank measured problems, then gaps in verification. Never manufacture a defect to fill three positions.

| Signal | Route |
| --- | --- |
| Generic phrasing combined with visual noise or disconnected actions | MAGIC |
| A dashboard lacks trustworthy comparators, uses stale totals or mixes decision windows | DASHBOARD |
| Oversized controls or repeated KPI tiles push the business comparison off screen | DASHBOARD |
| Date, status and other controls scattered across a single result set | FILTERS |
| Missing product context or design record | INIT or DOCUMENT respectively |
| Inconsistent spacing, gutters or alignment | LAYOUT |
| Unclear or clipping hierarchy | TYPESET |
| Broken reflow or unavailable mobile controls | ADAPT |
| Broken comparisons or row actions | TABLE |
| Keyboard, naming or contrast failure | AUDIT |
| Repeated choices and duplicated content | DISTILL |
| Conflicting tokens or repeated component drift | DESIGN SYSTEM |
| Missing feedback, broken states or interrupted input | HARDEN |
| Finish defects after the flow works | POLISH |

Record a count and location per issue. Merge symptoms with the same cause. Estimate impact from 1 (cosmetic) to 4 (blocked task or serious risk), reach from 1 (isolated) to 3 (shared flow), and complexity from 1 (local) to 3 (cross-cutting). Rank by descending impact, descending reach, ascending complexity, descending observed count and then command name. Use one row per intervention. A missing document alone should not outrank a demonstrated blocker.

The optional [evidence tool](../scripts/evidence.py) reads a JSON array from standard input with `suggest`. Each record uses `command`, `evidence`, `count`, `impact`, `reach` and `complexity`. Include only supported signals. It returns up to three measured recommendations. Fill remaining slots with relevant unverified checks, explicitly labeled as investigations, such as a keyboard audit or narrow viewport verification. If no relevant gaps remain, say so.

Present three ranked next steps when supported. State evidence, consequence, expected benefit, impact, complexity and a verification criterion for each. Explain any coverage limits. Wait for the user's choice. Never start modifications. A choice leads to five-question discovery and plan approval.
