# Read the product before asking

Limit inspection to the requested workspace. Read applicable instructions, worktree status and prior edits. Use non-writing tools. No installs, scaffolding, caches, saved reports, snapshots or commands that might generate files. Inspect an already running authorized preview in memory when available. Where only a screenshot exists, describe visible evidence and list unknowns. For a new project distinguish the brief from observed implementation.

## Build a short evidence record

- Read manifests, lockfiles, package manager declaration, dependencies and scripts as data. Identify framework and rendering model, routing, layouts, component boundaries, state ownership and service contracts.
- Trace a representative page to its shared controls. Check stylesheet order, CSS modules, utilities, inline styles, token sources, themes, media and container queries, shared breakpoints and actual reuse.
- Read [product context](product-context.md), existing design guidance, relevant copy, tests, browser tools, screenshot baselines and references. Check which tools can actually run. Distinguish an installed package from a working browser. The optional [doctor](../scripts/doctor.py) reads bounded metadata with Python 3.10+ using `python3 -IB /absolute/path/to/doctor.py .`. Review its limits and inspect relevant files directly.
- Name the likely task and interface class, such as SaaS, enterprise, dashboard, commerce, landing page, finance, CRM, ERP, content platform, portfolio, documentation, mobile or a specialist product. State what suggests this and any uncertainty. Do not infer audience demographics from a stack.

## Choose the experience by the decision being made

| Mode | Primary job | Design and verification |
| --- | --- | --- |
| PERSUADE | Evaluate a product, choose a price or convert | Put the promise, credible proof and next action in a deliberate sequence. Use authorized real imagery, preserve terms and give mobile a coherent story. Check that the offer and cost are understandable before action. |
| OPERATE | Reconcile, manage, compare or complete repeated work | Prioritize navigation stability, scan density, data relationships, efficient actions and recovery. Trace a frequent task and a consequential mistake. |
| READ | Learn, research or understand a report | Shape type measure, outline, anchors, wayfinding and examples. Test finding one answer, following a reference and resuming at the same passage. |
| EXPERIENCE | Explore a portfolio, gallery or interactive work | Let composition and art direction reveal the work. Keep essential controls discoverable by touch and keyboard. Test a reduced-motion path and return from detail. |

A SaaS pricing page can be PERSUADE while its invoice editor is OPERATE. In mixed journeys choose a primary mode per surface and explain transitions. Honor explicit direction.

## Ask exactly five, then stop

In one message give a short factual observation, then five numbered, single-focus questions adapted to this page. Include useful alternatives inline. Use known preferences as defaults to confirm. For a bare invocation with several possible targets, fold target selection into question 1. Never append another question or an approval request to this round.

Example for a CRM with a shared grid and the brand theme already in use:

1. **Goal.** Qual resultado mais importa na grade de clientes, localizar cadastros ou comparar saldos?
2. **Visual direction.** Mantemos o tema atual do CRM ou adotamos a composição mais sóbria dos relatórios?
3. **Responsiveness.** Devemos priorizar consulta por toque, comparação no desktop, experiências distintas por dispositivo ou apenas corrigir a quebra atual?
4. **Intensity.** Você prefere um ajuste leve, uma reorganização moderada, uma reconstrução profunda do fluxo ou um redesign completo?
5. **Constraints.** Quais limites da grade devo respeitar, como colunas obrigatórias, componentes existentes, APIs e dependências?

Wait for an actual reply. Silence and a timeout grant nothing. For partial answers state low-risk assumptions in the plan. Flag material uncertainty explicitly for confirmation with the plan, without inventing requirements. If no safe plan is possible, resolve only the blocking decision after the discovery round. Do not restart discovery on a refinement of the same plan.
