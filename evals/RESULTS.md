# Verification record

## Scope

This run used local, synthetic examples, an isolated Codex workspace and a Firefox-compatible headless browser. It exercised the installable skill, helper scripts and selected conversations. It did not modify a consumer project, query production data or establish cross-browser conformance.

| Check | Result |
| --- | --- |
| Skill metadata | The bundled Codex skill validator accepted SKILL.md. YAML parsing and interface checks passed. |
| Installation | Copying the runtime into an empty test worktree preserved all files. A second installation refused to overwrite the first. |
| Discovery | Codex CLI 0.180.0 returned Magic Page Lauren enabled with repository scope in the source and isolated installations. The server reported sandbox helper and Linux namespace restrictions during the temporary run. The discovery request succeeded. No model turn was requested from that server. |
| Routing | All 30 command references resolve. The examples exercise command names and a bare mention through a static route check. The model was exercised separately on selected prompts only. |
| Automated checks | 24 tests passed, with 15 numbered cases, on Python 3.14.4 and Playwright 1.62.0 using a local Firefox-compatible build 159.0-beta.48. |
| Failure handling | With Playwright imports unavailable the helper returned a partial result, exit code 2 and alternatives. A malformed package manifest also produced a partial inventory. |

## Portable agent checks

The installer was exercised against four disposable projects for Codex, Cursor, Devin and Claude Code. All four received byte-identical skill resources under the expected path. Repeated installation preserved edits. A linked destination was rejected. Codex discovery was verified with the local application server. Cursor, Claude Code and Devin runtime invocation was not tested here.

In an independent file-based trial, the reviewer followed SKILL.md directly. MAGIC identified scattered filters, a duplicate total, a promotional slogan and a risky minimum width. It kept the distinct metric for another month, the hyphenated invoice number and the negative amount. A subsequent FILTERS planning request elicited five contextual questions, stopped for an answer and returned a mobile and desktop proposal with an approval decision. The source file hash remained unchanged. The trial exposed ambiguity about visible date shortcuts and initial criteria. The guide now distinguishes keeping a shortcut from keeping it always visible and requires preserving existing defaults.

## Matched renders

The [before](fixtures/before.html) and [after](fixtures/after.html) fixtures encode controlled examples of common defects and their corrections. Fourteen viewport images were captured and inspected. Widths below are CSS pixels. Pixel differences count changed positions in matching viewport images. They include intentional changes and do not measure quality.

| Viewport | Page overflow before | Page overflow after | Changed pixels |
| --- | ---: | ---: | ---: |
| 320 × 640 | 780 | 0 | 127,079 |
| 375 × 812 | 725 | 0 | 185,235 |
| 430 × 932 | 670 | 0 | 202,575 |
| 768 × 1024 | 332 | 0 | 280,742 |
| 1024 × 768 | 76 | 0 | 363,092 |
| 1440 × 900 | 0 | 0 | 371,415 |
| 1920 × 1080 | 0 | 0 | 371,439 |

At phone widths the original submit label sat outside the visible area. The corrected action fits and the scroll cue indicates further columns. At 320 px the table keeps 366 px of overflow inside a named region. A browser check scrolled the balance into view. At 1440 px the button width changed from 1,022 to 140 px. The German note wraps and the primary total appears once above the table. A separate interactive form exercised error recovery, focus, an opening and closing dialog and simulated touch.

An early timing assertion saw the loading message after an attempted clock advance. The test now observes the submit event and waits for the actual transition before checking the outcome. The full suite passed on rerun.

## Independent conversations

A simulated operator asked for a mobile invoice table change, including a request to skip ahead. The agent inspected the HTML and CSS, identified the 780 px table minimum and asked exactly five questions. A partial answer led to a ten-part plan. The initial plan sampled four widths without a product justification. The instructions were tightened and the adjusted plan covered all seven. Both fixture file hashes remained unchanged until explicit approval.

After approval only the two authorized files changed. The mock response remained BR-497 with keyboard, mouse and emulated touch. In this separate implementation trial, document width at 320 px fell from 788 to 320 px, and the button grew from 23 to 44 px high. Stress data used local scrolling. The original output and brand were preserved. The browser capture method was retried after an initial stall.

| Before the approved change | After the approved change |
| --- | --- |
| ![Invoice and customer columns extend beyond a 320 px screen](evidence/invoices-before.png) | ![Invoice, customer, balance and review button fit in 320 px](evidence/invoices-after.png) |

A second discovery trial used a bare invocation. It returned five contextual questions, handled partial answers, included the complete matrix in its plan and honored cancellation. A separate SUGGEST request returned three prioritized investigations and stopped. Hashes remained unchanged. A critique with only [one screenshot](fixtures/phone.png) identified visible clipping, covered all ten heuristics and withheld the overall score because interaction, accessibility and responsive behavior were unknown.

## Remaining limits

These samples establish observed behavior for the tested prompts. Other models, browsers, physical touch devices, screen readers, application-specific data and production performance remain outside this run. The approval rule is agent guidance. Real products still require their own acceptance checks.
