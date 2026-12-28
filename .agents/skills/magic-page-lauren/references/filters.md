# FILTERS

Give each result set one coherent filter area. Keep the relationship between the controls, the active criteria and the data visible. Apply the standard discovery and approval rules to any planned change.

## Inspection and plan

1. **Inventory.** Identify which results each control affects, including search, date presets, ranges, status, ownership and optional dimensions. Trace existing defaults, dependencies, URL parameters, query keys, pagination, saved views, exports and permissions. Separate scopes that intentionally control different lists. Do not merge a global date range and an unrelated row action.
2. **Group.** Prefer one labeled **Filtros** trigger for secondary controls such as period, status and owner. Put related date presets and custom dates in one period group. Keep high-frequency search or a genuinely essential control next to the trigger in the same toolbar. Preserve existing shortcuts inside their group by default. Keep them permanently visible only where the task or a stated requirement calls for it. Avoid loose chips, duplicated date buttons, distant reset links and one menu per option. Keep sorting and bulk actions distinct from filters.
3. **Show scope.** When criteria are active, show a meaningful count on the trigger and a concise summary near the results. Count active groups consistently. A date range is one group. Make defaults affecting interpretation visible. Allow removing one criterion or clearing the group. Name the reset action accurately if it restores defaults. Preserve mandatory restrictions and unrelated search.
4. **Design each size.** On desktop use the existing anchored panel or compact toolbar within the results area. Avoid clipping within scroll containers. For narrow widths use an accessible drawer, native dialog or inline disclosure with reachable actions, a scrollable body and room for the on-screen keyboard. Use the same state owner and applied criteria. Never depend on hover.
5. **Define acceptance.** In the plan name the controls being moved, what remains visible, the apply model, reset behavior, keyboard path, layout at each size and the data contracts to preserve. Keep the existing defaults. A frequent task alone does not authorize changing the initial query. Record any change to interaction semantics for explicit approval.

## State and interaction

- For explicit apply, keep draft and applied values separate. Opening restores the applied values. Cancel and Escape discard the draft. Apply validates dates and commits once. Disable duplicate submission while preserving a recovery path.
- For instant filtering, retain existing semantics, provide a clear undo or reset, debounce expensive searches as appropriate and ignore stale responses. Do not add a second apply step.
- Associate labels and group related fields. Expose open state where applicable. Move focus in a predictable order, contain it only for a modal, and return it to the trigger on dismissal. Announce meaningful result changes. Use visible focus and motion that respects reduced-motion settings.
- Preserve local date boundaries, back navigation, deep links, page and selection policy. A zero-result state should explain the active scope and offer a reset. A failed request should keep the criteria available for retry.

## Example and retest

For an invoice list, collect date presets, status and owner under **Filtros**. Keep **Buscar fatura** alongside it. If the operator selects March and overdue status, show **Filtros (2)** and **Março de 2026 · Vencidas** near the result count. Clearing the status keeps March. Opening and cancelling a draft period change keeps the current results. An export must use the same applied criteria as the list.

Exercise first load, applied filters, cancel, clear one, reset, invalid range, no matches, network failure, retry, browser history, rotation and crossing the layout transition while open. Check that results, visible summary, URL and export agree wherever those features exist. Verify with touch and keyboard. Never claim any of these checks from a screenshot alone.
