# ANIMATE

Name the state transition and what the user needs to understand about it. For disclosure, keep control and panel orientation clear. For reorder, preserve item identity. Omit motion with no informational role.

Use existing duration and easing tokens. Prefer opacity and transforms when suitable. Avoid layout thrashing, prolonged blocking and indiscriminate transitions. Semantic state and focus must settle correctly even if animation never starts or ends. Honor `prefers-reduced-motion` in CSS and JavaScript with an immediate or subtle equivalent.

Test rapid reversal, unmount, keyboard, interruption and reduced motion. Profile repaint and dropped frames. Compare settled screenshots separately from the moving sequence.
