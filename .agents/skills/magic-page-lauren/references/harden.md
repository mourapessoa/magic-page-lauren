# HARDEN

Build a failure matrix using [localization](internationalization.md) and [component states](component-states.md). Pair each trigger with expected retained data, visible feedback, recovery, focus destination and regression test.

Use empty and large datasets, unusual currencies and dates, long translations, minimum width, browser zoom, late fonts and slow connections. Interrupt a pending interaction by navigating away, resizing, retrying or receiving responses out of order. Exercise double submission, network loss and invalid data in a safe environment.

Reproduce the highest consequence failure before fixing its owner. Preserve unsaved input, selection, filters and valid requests. Ensure a retry cannot silently repeat a consequential operation. Test recovery, then the original happy path.
