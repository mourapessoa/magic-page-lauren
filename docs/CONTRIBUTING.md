# Contributing

1. Inspect the target branch, applicable instructions and local changes. Work on a narrow, reproducible case with synthetic content. Keep customer data, personal screenshots, credentials and generated reports out of the repository.
2. Put cross-cutting permission rules in the entry point and method-specific decisions in the owning reference. Keep internal links relative to the current file. Preserve explicit mode selection, the five-question discovery round, plan approval and the distinction between analysis and writes.
3. For a new mode provide a concrete trigger, decision procedure, observable success condition and failure case. Update the command directory, [mode examples](MODES.md) and expected routes in the validator. Avoid aliasing a mode to generic advice.
4. Keep scripts local and bounded. Validate data, paths and dependencies, preserve existing files and surface incomplete scans. Do not interpolate source into shell commands or browser probes. Test failure paths.
5. Run the [evaluation suite](../evals/README.md) and `python3 -IB scripts/validation/check.py --codex` in a prepared environment. Review a realistic conversation after changing a discovery or approval rule. Inspect generated images after changing rendering code.
6. Explain scope, behavior change, commands actually run, evidence, unverified areas and migration impact. Update the [change history](../CHANGELOG.md) for user-visible changes. Keep publication separate from local implementation.
