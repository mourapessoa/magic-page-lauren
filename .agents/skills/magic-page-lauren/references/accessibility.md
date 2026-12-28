# Accessibility audit

Target [WCAG 2.2 AA](https://www.w3.org/TR/WCAG22/) for applicable web flows. Record the route, state, criterion, method, observed result, user consequence and retest. Scope conclusions to what was exercised.

1. Inspect headings, landmarks, document language, reading order, alternatives for images and table relationships. Prefer native controls. Verify name, role, state and value in the accessibility tree. Use ARIA only where needed.
2. Complete the task using Tab, Shift+Tab, Enter, Space, Escape and pattern-specific keys. Check logical order, focus visibility and obstruction by sticky layers. Provide alternatives to dragging. Verify modal entry, containment, close and return.
3. Check field names, visible labels, instructions, required states, invalid descriptions, error summary, retained input and status announcements. Test with an available screen reader and report when that check is unavailable.
4. Measure rendered foreground and composited background in relevant states and themes. Check 4.5:1 for normal text, 3:1 for large text and 3:1 where required for UI boundaries and graphical objects. Document exceptions. Never rely on hue alone. Sample the least favorable areas over gradients or images.
5. Test 200% text enlargement and reflow at 320 CSS px equivalent. Constrain legitimate two-dimensional content locally. Evaluate AA target size (24 by 24 CSS px or qualifying exceptions, including spacing). Aim near 44 px for touch comfort. Check pointer cancellation, touch, reduced motion and forced colors.
6. Pair automated checks with manual use. A passing scanner, screenshot or sampled route cannot certify the whole product.
