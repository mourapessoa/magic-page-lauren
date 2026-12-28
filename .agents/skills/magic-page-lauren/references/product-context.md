# INIT and product knowledge

Find PRODUCT.md at the application root and inspect equivalent product briefs, route labels, roles, tests, customer-facing terms and workflow diagrams. In a monorepo identify the owning package. Existing decisions take priority over inferred personas. Treat contradictions as open decisions.

For INIT, use discovery to clarify the task, design constraints and relevant product boundaries. Draft context in chat first. If PRODUCT.md is absent, propose creating it at the agreed location. If present, propose a targeted diff. Only write the agreed sections after explicit approval. For documentation-only work preserve the behavior of every screen.

Organize the result around decisions a future contributor can use.

| Section | Evidence to capture |
| --- | --- |
| Purpose and objectives | Problem solved, business outcome, signs of successful completion |
| Audience and personas | Roles, devices, frequency, access needs, constraints and permissions |
| Primary tasks | Trigger, inputs, expected result and cost of a mistake |
| Workflows | Entry, decision points, alternate paths, recovery and completion feedback |
| Functional constraints | API contracts, data rules, permissions, supported devices and offline needs |
| Vocabulary | Exact product terms, units, localization and prohibited ambiguities |

Tie decisions to a route, source path or user statement. Mark unknowns without fictional metrics or personal information. Keep brand and token decisions in [design documentation](document.md). Verify that a representative task and a recovery flow can be traced from the document back to the product.
