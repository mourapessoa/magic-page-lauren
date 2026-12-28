# TABLE

Find the comparison users need to make. List columns by role (identifier, comparison value, status, secondary detail, action) and note business-critical combinations. Use synthetic realistic amounts, dates, translated headers, long IDs, negatives, blank values and a large result set. Check the grid on its actual page with sidebar and filters open.

## Preserve meaning at narrow widths

| Task | Strategy | Failure to prevent |
| --- | --- | --- |
| Compare many financial periods | Named, keyboard-scrollable region with local horizontal scroll, a visible continuation cue and row context | Page overflow, an overwide sticky column or amounts detached from units |
| Scan status and act | Compact priority columns with row details | Loss of account ID, balance or decision state |
| Inspect one record at a time | Labeled cards or grouped fields when cross-row alignment has little value | Duplicated focus stops and missing field labels |
| Read exceptions in dense records | Expandable details tied to the correct row | Lost sort, selection, focus or access to hidden fields |

Avoid automatic card conversion. Keep all required data retrievable. Indicators of more columns must work without a mouse. Test both scroll extremes. A sticky first column must leave enough viewport for the comparison itself.

## Engineer the grid

- Use a semantic table with a caption or accessible name, scoped headers and row identifiers. Put sorting in a named button and expose the active order with `aria-sort`. Use an interactive grid role only with the complete keyboard model.
- Allocate width to real content. Align headers with values, numbers to the logical end and tabular digits where available. Keep money, sign and unit together. Allow descriptions to wrap within bounded tracks. Use minimum row height and consistent padding with room to grow.
- Prefer natural column sizing for varied records. Use `table-layout: fixed` only with an intentional width and a plan for every column. Bound the parent with `min-inline-size: 0`. Apply `max-width: 100%` and `overflow-x: auto` on the local wrapper and a content-derived minimum width on the table. Never hide the overflow to fake a fix.
- Keep row actions distinct, reachable and non-overlapping. Check sticky header backgrounds, offsets, stacking and focus visibility. Use the existing overlay system to escape clipping. Check the last row near a viewport edge.

## Verify the business task

Exercise sort, filter, pagination, selection across pages, bulk scope and confirmation, row actions, empty data, no matches, loading, partial errors and retry. Preserve formatting, totals, exports, row identity and server contracts. Verify header alignment, wrapped rows and totals at zoom. Demonstrate the same record can be found, compared and acted on by touch and keyboard.
