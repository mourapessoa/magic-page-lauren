# Approve a bounded change

After the discovery reply, post **Magic Page Lauren implementation plan** in chat. Record the objective, experience mode and specialized command, rationale, intensity, assumptions and exclusions. Use these ten items, even when the answer is “none” with a reason.

1. Current interface or new-product baseline, evidence source and unverified areas.
2. Problems, where they occur, affected users and consequences.
3. Opportunities ranked by task value. Identify what stays, what moves together, what becomes optional and the evidence for each removal. For filters include the [grouping plan](filters.md).
4. Mobile journey, navigation, priority information, touch and narrow layouts.
5. Desktop composition, useful density, actions, keyboard and tablet transition.
6. Proposed CSS and JavaScript work, state ownership and performance effects.
7. Existing components, files and shared consumers affected.
8. Additions and removals, migrations and optional context documents. If PRODUCT.md or DESIGN.md is missing, propose its creation as a separate choice. Identify exact sections and seek explicit permission for existing documentation edits. Leave unselected documents untouched.
9. Functional impact, retained contracts, risks and how to reverse the change without disturbing other work.
10. Acceptance criteria with observable outcomes, tests, all seven [baseline viewports](visual-regression.md) unless a supported product constraint justifies a documented substitution, browser availability, before/after evidence and fallback checks.

For a complete redesign show the existing and proposed reading order, layout regions and actions. For each reported defect name the component, observable baseline (or measure after approval), target and test. For business panels use the [dashboard checks](dashboard.md). Include the audience and cadence in item 1, [KPI choices and their definitions](dashboard-designer.md) in item 3, reading order and detail paths in items 4 and 5, refresh behavior in item 6 and reconciliation checks in item 10. Keep these inside the ten items.

Make material assumptions visible for explicit confirmation. Keep the proposal proportionate to the task. A documentation-only plan can mark UI changes inapplicable and validate accuracy against source. Finish with the following wording in Portuguese, or its faithful translation in the user's language.

> Este é o plano de implementação da Magic Page Lauren. Deseja aprovar este modo de execução?
>
> - Aprovar e executar.
> - Ajustar o plano.
> - Cancelar.

Wait. Only explicit approval of the displayed plan releases its defined work. Answering discovery, choosing a recommendation and accepting an assumption alone do not approve execution.

- **Approve and execute.** Proceed once for all approved files. For a plan-only assignment deliver the requested design in chat and keep implementation out of scope.
- **Adjust.** Revise and present the plan again. Wait for approval of the revision.
- **Cancel.** End without changes. Treat ambiguous replies as pending.

For a new dependency, feature, backend change, change to an unapproved document or shared impact outside scope, explain the delta, alternatives and consequences. Request a decision before crossing that boundary. Never infer permission to commit, publish, deploy or change remote data.
