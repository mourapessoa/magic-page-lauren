# VISUAL QA

Detect available project Playwright tests, browser tools, DevTools, emulators and screenshot viewers. Verify launch. When a safe rendered target is available inspect it. Before approval or in read-only work use existing previews and in-memory captures only, with no file writes. For approved changes capture the original before editing, then repeat against the final version. For new surfaces document the missing baseline and compare against the approved design and neighboring screens.

## Viewport matrix

| Device | Width | Height |
| --- | ---: | ---: |
| Small mobile | 320 | 640 |
| Mobile | 375 | 812 |
| Large mobile | 430 | 932 |
| Tablet | 768 | 1024 |
| Small desktop | 1024 | 768 |
| Desktop | 1440 | 900 |
| Large desktop | 1920 | 1080 |

Use CSS pixels. Record product-specific substitutions and omissions. Add constrained containers, intermediate sizes, landscape and both sides of real breakpoints. Emulate touch where relevant and separately exercise a pointer and keyboard. A resized desktop window gives width evidence only.

## Collect comparable evidence

1. Freeze route, synthetic data, browser, device scale, theme, locale, time, scroll and interaction state. Wait for expected content and fonts. Hold animations still for comparison and test actual motion separately. Take full flow and focused captures for overlays, validation and extreme rows.
2. Use the project's runner for live interactions. For trusted, self-contained HTML snapshots the optional [visual helper](../scripts/visual.py) can render both files offline after approval. Use `python3 -IB /absolute/path/to/visual.py before.html --after after.html --output new-directory`. It blocks page scripts and external requests. Report any missing assets and state gaps. Never present this as a live application test.
3. Open and inspect the images. Compare reading order, missing controls, line breaks, proportions, baseline alignment, spacing, sticky layers and typography. Measure the viewport, document and scroll regions. Check the accessibility tree and actual tab, pointer and touch flows when available.
4. Compare pixels only in stable frames. Isolate timestamps, ads, animations and intended changes with scoped masks in an existing runner or disregard that diff with a reason. Review masked areas separately. Quantify unexpected differences and map them to an element and task. An exact match can preserve a defect. A changed pixel count is a review signal.
5. Report each state and width tested, intended deltas, regressions, blocked checks and actionable corrections. For unavailable DOM or browser evidence use [screenshot analysis](screenshot-analysis.md). Incomplete coverage remains partial.

For a complete dashboard comparison of two trusted HTML snapshots, append `--dashboard` to the helper invocation. This adds 1366 × 768. It reports button boxes, parent widths and fully contained body rows in the viewport. The flag requires both files. Unchanged sampled geometry, missing geometry, loss of all sampled actions or visible rows, page overflow or large desktop actions request review with exit code 2. The desktop screening thresholds are height over 48, width at least 320 or width at least 180 occupying over 80% of its parent. A long label or custom tile can justify that size. Inspect all reported actions even if they fall below those thresholds.

Bounds are sampled in CSS pixels for up to 300 nodes and the first 300 native table body rows. Row bounds cannot detect every occluding overlay, virtual grid or hidden label. Compare controls by name in the live app. Examine the underlying cause and verify [dashboard outcomes](dashboard.md) regardless of the exit code.
