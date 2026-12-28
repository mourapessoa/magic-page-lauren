# Performance audit

Define a repeatable action and compare the same build type, route, viewport, data, connection, hardware and cache state. Separate cold load from warm navigation. Use the project's budget and profiling tools. Record units, run count, variability and environment. Avoid claims based solely on source size.

- Trace the largest visible content and image transfer. Reserve space via dimensions or aspect ratio. Use appropriate sources and formats. Lazy-load offscreen media while prioritizing the actual critical image. Inspect font fallback and swap shifts.
- Measure layout shifts on data arrival, hydration, validation and skeleton replacement. Look for repeated layout reads after writes, forced reflow, excess painting and costly animations.
- Profile long input tasks, redundant effects, hydration warnings, repeated requests and component renders. Narrow subscriptions before adding memoization. Evaluate large grids with real row counts and keyboard navigation.
- Check duplicate CSS, unused chunks and dependencies against production output. Test removal across themes and lazy routes. Recheck interaction latency and visual fidelity after changes. Report unavailable metrics as unknown.
