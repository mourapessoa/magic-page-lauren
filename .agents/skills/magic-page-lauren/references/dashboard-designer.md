# Dashboard Designer

Adapted for Magic Page Lauren from [NickCrew/Claude-Cortex, dashboard-designer v1.0.0](https://github.com/NickCrew/Claude-Cortex/blob/main/skills/dashboard-designer/SKILL.md). [MIT license and attribution](../licenses/Claude-Cortex-MIT.txt).

Use this method inside [DASHBOARD](dashboard.md) for new views, neglected reports, KPI reviews, leadership briefings, monitoring and BI selection. [Lauren's workflow](../SKILL.md) governs discovery and approval. Keep the analysis in chat until a write is approved. Apply the relevant sections even when the user calls a dashboard by its business name.

## 1. Identify one primary decision

Write a one-sentence brief with the role, review rhythm, decision, evidence and follow-up action. Infer these from the actual workflow and distinguish assumptions. Embed unresolved choices in the existing discovery round. An executive and a dispatcher may need separate views of the same records. If nobody can act on the information, consider a scheduled summary or an alert and explain the trade-off before proposing more UI.

| Use | Typical review | Opening view and action |
| --- | --- | --- |
| Strategy | Director reviewing a week or month | Brief the result against plan, the largest driver and the decision to take. Lead with 3–5 figures. |
| Operations | Supervisor assigning today's work | Show the queue and its exceptions first. Group 8–12 relevant signals by task. If the team needs up to 15, move the less frequent ones into detail. |
| Analysis | Analyst investigating a specific question on demand | Persist cohort and comparison scope. Let the analyst explore many measures through selection, saved views and drill paths. |
| Live monitoring | On-call or support staff responding to a change | Lead with affected service, severity, duration and next action. Group 10–20 signals by system when the wallboard warrants them. Keep stale readings distinct from healthy ones. |

These counts describe possible inventories. The decision determines how many belong on screen. For an executive view, write the brief before laying it out. For a customer-facing view, use only the customer's permitted scope and vocabulary.

## 2. Qualify the numbers

Inventory the available measures, up to about twenty candidates in an initial pass. Associate each with a concrete decision. Retain reference-only facts in context. Exclude vanity counts from the headline unless someone can explain what changes when that count moves. Consolidate synonyms only after reconciling formula and time window.

For a broad report, group the candidates into three to five business themes and shortlist one to three per theme. Each proposed KPI needs an action, timely data, a meaningful baseline and an agreed definition. Document unknowns and the impact of each gap. A missing target stays unknown. Use a supported previous period if comparable, or label the raw observation and withhold the verdict.

For each retained measure, record these fields in a compact table or in the relevant plan item.

| Field | Required reasoning |
| --- | --- |
| Meaning and action | Name, audience, business owner, affected decision and next step |
| Calculation | Population, exclusions, numerator, denominator, aggregation, unit and grain |
| Provenance | Source field or existing selector, latest complete interval, time zone and refresh contract |
| Comparison | Target, prior interval or benchmark, direction of improvement and agreed warning threshold |
| Placement | Headline, supporting view or detail, destination and inherited filters |

Check the calculation on a known subset. Use totals for weighted rates. A team with 1 win from 2 decisions and another with 9 from 10 give 10/12 or 83.3% combined. Averaging the two percentages gives a misleading 70%. Distinguish percentage points from relative change. Suppress a ratio with a zero denominator and explain unavailable values. Compare partial periods at the same elapsed point. Do not assume that higher cost, latency or overdue counts mean improvement.

## 3. Pick the reading sequence

- **F pattern.** For a recurring review, place a narrow band of results across the top, a large trend at the reading start, a related breakdown alongside, then an exception list. Mirror the reading direction for RTL. Place the primary comparison near the top-left in LTR.
- **Z pattern.** For an executive briefing, move from the answer to its benchmark, then the strongest supporting evidence and the decision. Keep the argument short enough to repeat aloud.
- **Grid.** For monitoring, align comparable services in stable positions with shared scales and status labels. Give a critical incident a clear path to the affected records. For work queues, preserve row comparison and put the next action beside its record.

Maintain three levels of detail. Start with the few measures that change a decision. Use trends and segment comparisons to explain deviations. Give every investigation a route to a scoped table or record and a way back. A report may need six to ten supporting views across sections. Review density before placing more than six to eight charts on one screen. Fewer views usually suffice.

On a phone keep one to three primary measures in the opening view. Stack supporting charts, preserve comparisons and make remaining details reachable by touch. Plan this path together with the desktop composition. Validate both against [the working sizes](dashboard.md).

## 4. Guide attention and interaction

Give the leading value more weight through position and type. Use [compact dimensions](dashboard.md) and the project's type scale. Around 15–20% breathing room can be useful in a crowded composition. Adjust by inspection, preserving the working rows and avoiding empty panels.

Prefer a time series for change, sorted bars for rank and exact values in a table. Use part-to-whole charts only for a complete, compatible total with a few distinguishable slices. Above five segments use bars. Use consistent scales across comparable groups and direct labels where space permits.

Derive each title from the scoped data when reliable. “Two channels missed plan” should update when a filter changes. Use a descriptive title when the data cannot justify a conclusion. Show meaningful precision, locale and units. Offer exact figures in detail or export when abbreviating.

Place [grouped filters](filters.md) near the top with a visible period. For a new view propose the most frequent valid scope. Preserve defaults in existing views. Apply the same scope to headlines, charts, details and exports, or disclose intentional differences. Support drill-down by keyboard and touch with a clear return path.

Show the source and last successful update or data cutoff in the report footer. Make freshness visible next to live alerts. Distinguish the selected period from the ingestion time. Keep a failed refresh marked stale, even if the last values remain. Refresh only as fast as the underlying source and decision require. Preserve focus, selection and scroll on updates. Provide pause or manual refresh for sustained analysis.

## 5. Give color a consistent job

Start with neutral context and one primary data color. Use roughly four or five functional hues at most. Keep the same meaning across charts, status, legends and themes. For example, blue can encode current values, grey a comparison, teal an achieved goal, amber an approaching threshold and red a confirmed breach. Use text, icons, strokes or patterns alongside color. Make absent data explicitly unknown.

If the product lacks tokens, trial blue `#0077BB`, orange `#EE7733`, teal `#009988` and red `#CC3311` for marks. Check each against its actual background, neighbors and color vision simulations. Use a separate readable text color. Follow [WCAG checks](accessibility.md), including 4.5:1 for normal text and 3:1 for essential graphics where applicable. Never rely on red and green alone.

## 6. Compare BI options only when relevant

A request for the visual style of Power BI stays within the existing frontend. When platform selection is requested, compare the current setup with the closest candidates. Check data location, access boundaries, connectors, refresh latency, embedding, export, maintenance skills, accessibility, deployment model and total cost. Verify current capabilities, licensing and pricing against official sources before making procurement claims.

| Candidate | Evaluate first when | Validate in a small pilot |
| --- | --- | --- |
| Power BI | Microsoft data and self-service reporting dominate | Semantic model ownership, DAX skills and viewer access |
| Tableau | Analysts need exploratory visual comparisons | Authoring effort, sharing and deployment cost |
| Looker | Teams share governed business definitions | Modeling ownership, review process and time to change a metric |
| Grafana | Engineering needs time series and incident response | Alert routing, data source latency and business-user readability |
| Metabase | A small team wants SQL-backed reports | Complex calculations and permission boundaries |
| Looker Studio | Teams share lightweight reports from Google sources | Connector reliability, transformations and freshness |
| Retool | A work queue requires controlled actions on records | Authorization, audit trail and maintenance of write operations |

Return a recommendation, an alternative, a disqualifying constraint and one acceptance test. Consider existing CRM reporting for sales before a new platform. No purchase, integration or migration follows from advice alone.

## 7. Verify comprehension and correctness

- Check that every prominent measure has a definition, source, relevant comparison or documented gap. Recompute totals, direction and title text after filter changes. Verify labels, currency, precision and comparison dates.
- Confirm the default scope, date control, detail path, return, reset and export. Simulate missing data, delayed updates and a failed refresh when supported. Verify that status and accessible labels remain truthful.
- Ask a representative viewer to look for five seconds, then describe the result and the action. When no participant is available, mark this test unverified. An agent's visual review is separate evidence.
- For implementation, run the [rendered and functional checks](dashboard.md). Report the changed decision path, measurements and unknowns. Approval for UI work never implies publication.

## Worked decisions

**Weekly sales review.** A commercial director needs to decide which deals need support. Compare newly booked recurring revenue with quota. Define coverage as eligible open pipeline divided by remaining quota and win rate as won divided by all decided deals. Separate overdue open deals from losses. Check the CRM's definitions before combining them. Show a twelve-week trend and a ranked split by representative. Use a stage funnel only for a consistent cohort. Open a scoped list with value, stage, expected close and days overdue. Reconcile the regional total after drilling into one representative.

**Service reliability.** An on-call engineer needs to identify the affected service now. Show open incidents with severity, last successful sample, error trend, p95 latency by endpoint and recent releases. Link a breach to service detail and distinguish an absent sample from zero errors. Keep delivery health in a separate review with release frequency, change lead time, failed-change proportion and recovery duration. Agree on the event boundaries, aggregation and service targets before assigning status.

Query writing, warehouse modeling, standalone chart libraries and slide decks require their own scope. Hand off the verified definitions, grain, filters and decision to the appropriate data, engineering or presentation workflow. Lauren can implement the approved frontend with existing data and components. No additional skill installation is required.
