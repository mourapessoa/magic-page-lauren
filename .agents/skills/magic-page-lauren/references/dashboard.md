# DASHBOARD

Use OPERATE for decision support. Identify the person, the decision, the comparison that explains it and the next action. A Power BI reference suggests compact, coordinated views of the same data. Preserve the host's identity and stack. This instruction does not require a BI service or a chart dependency.

Apply [Dashboard Designer](dashboard-designer.md) to identify the audience, cadence, KPI definitions, comparisons and visual hierarchy. For pure KPI advice or tool selection, inspect available evidence and answer in chat. For UI plans and changes, integrate the result into the normal five questions and ten plan items. Use one approval for the agreed scope.

## Inspect the real report

Follow [discovery](discovery.md) and the [entry point](../SKILL.md). In read-only inspection trace the URL, tab, layout shell, mounted components, styles, data selectors, permissions, filters, drill paths and exports. Check which installed skill copy and build are active when results appear unchanged. Use a safe preview or supplied evidence. Mark missing measurements pending.

Record what fits above the fold at the user's working size. Include the navigation and any sticky headers. Locate repeated cards, disconnected controls and the first useful comparison. For each reported button identify the accessible name, container, rendered width and height, variant, applied size rules and action. Distinguish a toolbar action from a clickable data tile.

For implementation or planning, adapt [the five questions](discovery.md) to this evidence. Carry known choices forward. Here is an example for a weekly sales review.

1. Qual decisão a diretoria precisa tomar na reunião semanal de vendas?
2. A apresentação deve seguir o relatório da marca ou uma visão executiva compacta?
3. Como priorizar a consulta no celular e a comparação no notebook?
4. Qual profundidade de mudança cabe aqui, desde ajustes leves até a reconstrução completa?
5. Quais regras de dados e de acesso preciso preservar, incluindo metas e atualização do CRM?

Wait for the reply, then include the following choices in the [plan](planning.md). Observe its approval gate.

## Compose for a decision

Map every existing item to a destination. For a full redesign, propose and implement a new reading order and spatial composition. For a local repair keep unrelated regions intact. A useful arrangement for sales management follows.

```text
Sales performance    Period and applied scope       Filters    Export
Net sales vs plan    Gap to plan    Orders    Average order value
Trend and target over time          Contribution by channel
Exceptions by branch, largest shortfall first         Open details
```

- Lead with the business answer. Use a single aligned strip of distinct measures with units, period, comparator and signed variance when available. Keep secondary context in labels or accessible detail. Avoid a hero, repeated tiles and empty decorative panels.
- Use a shared time axis for trends, sorted bars for contribution and a table for exact values and next actions. Pick marks that answer the question. Label units, scales, actual and target directly. Start magnitude bars at zero. Distinguish status with text or shape alongside color. Provide accessible values for charts.
- If the task is reconciliation, put exception rows first and move charts below or omit them. When only a list exists, improve grouping and comparison using current fields. Never invent KPIs, targets, deltas, actions, historical values or data feeds. Keep missing data distinct from zero, handle zero denominators and aggregate ratios from their underlying totals.
- Use [FILTERS](filters.md) for a compact entry with visible period and applied scope. Keep frequent actions near their data. Preserve URL state, reset, cancel, export scope, sorting, selection and navigation. Verify totals and details against the same authorized subset and time zone.
- The [interactive example](../assets/dashboard.html) shows a sales report with synthetic data. Study its composition offline when useful. Keep example data and branding out of consumer projects.

## Engineer density

Respect existing tokens, legibility and input capabilities. These are starting values in CSS pixels for a pointer-operated desktop, adjustable for the actual product.

| Region | Starting treatment | Check |
| --- | --- | --- |
| Header and actions | A compact heading and one wrapping toolbar. Use the small button variant, typically 32–36 high with 10–14 inline padding | Short labels take intrinsic width. Check all affected actions, including secondary and row buttons. |
| Indicators | 24–28 value type, 12–14 labels, roughly 80–108 per strip in height | Compare meaningful numbers on one baseline. Allow growth for translations and zoom. |
| Analysis | Grid with a wider primary plot and a smaller ranked comparison, 12–20 gaps | Labels, axes and exceptions remain readable. Let charts resize to their parent. |
| Detail | Aligned numbers, compact 32–40 rows for single-line data, sticky headers only where helpful | First actionable rows appear early. Preserve long values, menus and [table access](tables.md). |

Trace accidental `width: 100%`, minimums, `flex: 1`, grid stretching and inherited padding to the owning rule. Set the scoped action group to wrap, size buttons to content and allow the title column to shrink. Use the shared compact variant where available. Avoid global button overrides, forced fixed heights, zoom, transforms, clipped overflow and tiny text.

For tablet reflow by available container width. On phones lead with the key result and its comparison, then the most helpful breakdown. Use paired indicators only where labels and values fit. Keep filters reachable, touch targets near 44, axes legible, full labels available and comparison scrolling local to the table. Test coarse input on wide screens too.

## Prove the intervention

After approval, before editing, capture the real baseline. Repeat with matching route, build target, data, filters, zoom and scroll after implementation. Follow [visual regression](visual-regression.md) at all seven sizes plus the user's working viewport, defaulting to 1366 × 768 for a business laptop. Exercise a loaded, empty and constrained state where supported.

1. Show before and after captures and record section order, first useful comparison position, fully visible data rows and page overflow. Set the goal from the task. For the example above the KPI strip, trend, breakdown and first exception rows should fit on a laptop. A different task may prioritize a working queue instead.
2. Report each named action with before and after bounding boxes, the corrected cause and an interaction result. Check keyboard, touch, focus, wrap and disabled/loading behavior. A smaller container around the same giant button fails.
3. Change and clear a filter. Reconcile KPIs, charts, totals, drill-through and export against a known record. Test responsive labels, table actions, permissions and back navigation where available.
4. Run the [business and comprehension checks](dashboard-designer.md) with the same filter and time range.
5. Mark each criterion met, failed or unverified. Unchanged information hierarchy on a full redesign, a still-oversized control, hidden essential content or a broken action requires another implementation pass within scope. Trace the loaded route, build, cache and computed styles. Recheck after correction. If blocked, report the specific failure or partial verification. Never count a changed file, a different color or a screenshot pixel delta as proof of a successful redesign.
