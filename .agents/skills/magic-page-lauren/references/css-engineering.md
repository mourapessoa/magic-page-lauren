# CSS engineering

Identify the owner of a failing rule using computed styles, cascade order, specificity, inherited variables and layout constraints. Check both the component and its parent. Follow the project's token names, stylesheet boundaries, conventions and theme selectors. Prefer a local correction or an existing variant to global overrides and duplicate systems.

- For overflowing grid tracks test `minmax(0, 1fr)` and a shrinkable child. For flex groups test `min-inline-size: 0` plus intentional wrapping. Check intrinsic image sizes and unbreakable strings. Fix the source of overflow.
- For forms use stable label alignment, flexible error space and content-sized heights. Size buttons to content by default. Use logical properties for writing direction.
- Reuse type, spacing, border, radius, color, shadow and transition roles. Use relative units with `min()`, `max()` or `clamp()` where the bounds are meaningful. Test user font settings and zoom.
- Keep focus visible, respect reduced motion and inspect dark mode and forced colors where supported. Trace unused styles across dynamic classes before removal. Check shared consumers after changing a token. Avoid adding a CSS library to solve local geometry.
