# CRITIQUE

Choose a representative task and actual experience mode. State evidence sources, widths and states available. Inspect a safe render when available, or follow [screenshot analysis](screenshot-analysis.md). Review in this order.

1. Reconstruct the first scan. Identify the primary and secondary information, likely reading order, visual weight, contrast, alignment, type hierarchy, grouping, rhythm and whether the first action is discoverable.
2. Trace navigation, labels, information organization, repeated facts, prioritization and the cost of a decision using [cognitive load](cognitive-load.md).
3. Evaluate [all ten heuristics](heuristics.md). Inspect states beyond the happy path. Match the visual direction against real product language, audience and identity using [product specificity](anti-ai-patterns.md).
4. Map first impression, confidence before commitment, moments of friction, high-stakes decisions, failure, recovery and final feedback. Describe likely emotional effects as hypotheses unless supported by user evidence. Record the behavior that supports each.
5. Report each finding with **problem, location and evidence, severity, user impact, recommended correction and estimated complexity**. Critical blocks a core task or risks material loss. High seriously impairs it. Medium creates recoverable friction. Low is a minor inconsistency. Small means local, medium crosses components and large crosses flows or contracts.

## Score with a visible basis

Apply the anchored 0–4 rubric in the heuristics guide independently to visual quality, responsiveness, accessibility, information architecture, interaction quality and design consistency. For each cite an observation and a compensating strength or limitation. Convert supported ratings to 0–100 by multiplying by 25. Report overall UX as the rounded arithmetic mean of all six supported dimensions only when all six and the applicable heuristics have enough evidence. Never average in heuristic scores a second time. Always show critical defects even with a favorable mean.

Use **unknown** for insufficient evidence and withhold the overall score when coverage is incomplete. A screenshot can support a visual judgment but cannot establish interactive quality or keyboard access. A single width cannot establish responsiveness. A detector cannot determine UX quality alone.

The optional [evidence tool](../scripts/evidence.py) computes these summaries from reviewed input. For `score` supply a JSON object with `dimensions` keyed by `visual, responsive, accessibility, architecture, interaction, consistency` and `heuristics` keyed by strings 1 through 10. Each entry holds `rating` (0–4, null, or for genuinely inapplicable heuristics "N/A") and a nonempty `evidence` string explaining the rating or limit. Missing entries are unknown. Report coverage alongside the numbers.
