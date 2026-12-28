# Close the loop with evidence

Carry a small table from plan through delivery. Each row links **user task | observed problem | intended behavior | changed file/component | before | after | evidence | verdict**. Use one row per acceptance criterion. Distinguish a measured change from a subjective improvement.

For example, an operator must reach invoice actions at 375 px. The page initially scrolls sideways. The fix confines horizontal scrolling to the named ledger region. Measure document and region widths, inspect the narrow screenshot and open the last row menu with touch and keyboard. A width measurement alone leaves the menu criterion unverified.

## Check the final implementation

- Run the project's applicable build, lint, type checks and tests after approval. Record exact commands, failures and pre-existing problems. Compare public component props, events, navigation, permissions, data operations, persistence and keyboard behavior with the baseline.
- Follow [visual regression](visual-regression.md). Test mobile, tablet and desktop, breakpoint neighbors and intermediate container widths. Inspect final screenshots, long strings, loading, empty, success and recovery states. Compare tables, buttons, focus, overflow, interactions and shared consumers.
- Check [accessibility](accessibility.md), [performance](performance.md) and [localization](internationalization.md). Investigate console, hydration and network errors in a safe preview. Document checks that cannot run.
- Recheck the whole screen after cleanup. Trace removed facts and actions to their surviving locations. For [filters](filters.md) exercise apply, cancel, reset, empty results and restoration. Verify identifiers, negative signs and meaningful punctuation survive wording edits.
- During polish recheck alignment, text rhythm, spacing, proportion, hierarchy and unnecessary repetition. After each fix recapture affected states and rerun relevant checks. Never reuse a stale passing result.

## Report the outcome

For each row mark **verified**, **failed**, **partially verified**, **unverified** or **not applicable** with a reason. Missing mandatory evidence prevents a fully verified conclusion. If a browser is absent, name what still works and the exact action needed to close the gap. If a fix fails its criterion, repair within scope or report the unresolved defect.

Deliver a concise change summary, changed paths, problem-to-fix evidence, distinct mobile and desktop outcomes, tests run, visual observations with viewport and state, remaining risks and limitations. Include artifact locations only if safe. Separate source review, geometry measurement, actual image inspection and interactive behavior. A screenshot cannot establish keyboard access.
