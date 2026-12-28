# Architecture

## Runtime boundary

[SKILL.md](../.agents/skills/magic-page-lauren/SKILL.md) owns the safety rules, phases and command directory. [Interface metadata](../.agents/skills/magic-page-lauren/agents/openai.yaml) supplies the Codex picker name and starting prompt. Other agents can load the same Markdown instructions directly. The [installer](../scripts/install.py) copies the runtime into the selected host directory. The entry point links to each method directly. Method references link to supporting knowledge when relevant. Repository tools and evaluations stay outside the installable unit.

The design uses the general idea of a modular design skill, informed by the [Impeccable project](https://github.com/pbakaus/impeccable). The workflow, reference content, scripts, tests and scoring procedures here are independently authored. No external skill, remote service or shell command dispatcher is required.

## Dashboard Designer integration

[Dashboard Designer](../.agents/skills/magic-page-lauren/references/dashboard-designer.md) adapts the seven design stages of [NickCrew/Claude-Cortex v1.0.0 dashboard-designer](https://github.com/NickCrew/Claude-Cortex/blob/main/skills/dashboard-designer/SKILL.md). Its [MIT notice](../.agents/skills/magic-page-lauren/licenses/Claude-Cortex-MIT.txt) travels with the runtime. The adaptation couples audience, measurement, layout, hierarchy, color, platform selection and quality review to the existing [dashboard workflow](../.agents/skills/magic-page-lauren/references/dashboard.md).

Lauren uses one skill entry and accepts either spelling inside a prompt. The reference is local and has no runtime dependency on the upstream repository, other skills or a BI service. Dashboard questions feed the existing five prompts. Proposed KPI counts and chart densities guide review, with the product's data, design system, touch requirements and approved scope taking precedence. Data analysis and BI recommendations can stay read-only. Approved implementation uses the application's components and checks rendered results.

## Decision flow

| State | Evidence or transition | Permitted action |
| --- | --- | --- |
| Discover and analyze | Task, architecture, existing product/design records, preview and tools | Read-only inspection |
| Ask | Exactly five contextual prompts, then a user reply | Remain read-only |
| Plan | Objective, mode, scope, impact, acceptance criteria and assumptions | Show proposal in chat |
| Approve | Explicit approval, requested adjustment or cancellation | Execute agreed scope, revise and wait, or stop |
| Design and implement | Before evidence, separate device paths, existing components and state | Scoped implementation |
| Inspect and validate | Matched renders, interaction results and project checks | Fix in-scope regressions and retest |
| Deliver | Problem, change, observable result and confidence | Summarize evidence and limitations |

Pure reviews stop in chat. SUGGEST ranks interventions and waits. A plan approval applies once to its defined scope. Changes to persistent product knowledge require explicit inclusion. An agent follows the workflow through instructions. Use host permissions and review controls for hard enforcement.

## Local utilities

Run from the repository root, or resolve these paths against the installed skill directory. The `-I` flag isolates imports from the current project and `-B` avoids Python bytecode writes.

```sh
skill=.agents/skills/magic-page-lauren
python3 -IB "$skill/scripts/doctor.py" .
python3 -IB "$skill/scripts/evidence.py" suggest <<'JSON'
[
  {"command":"TABLE","evidence":"Balance unreachable at 375 px","count":1,"impact":4,"reach":2,"complexity":2},
  {"command":"INIT","evidence":"No product context in the application root or docs","count":1,"impact":1,"reach":2,"complexity":1},
  {"command":"AUDIT","evidence":"Two keyboard traps in the filter panel","count":2,"impact":4,"reach":3,"complexity":2}
]
JSON
python3 -IB "$skill/scripts/evidence.py" score <<'JSON'
{"dimensions":{"visual":{"rating":2,"evidence":"The primary action is clipped in both phone captures"}}}
JSON
```

- [doctor.py](../.agents/skills/magic-page-lauren/scripts/doctor.py) reads metadata and manifest names. It limits traversal to 5,000 entries, skips links and hidden or generated directories, and caps a manifest at 512 KiB. Inspect missing workspaces, framework conventions, route ownership, styles and product context directly. Discovery never executes package scripts. A package name cannot prove a launch.
- [evidence.py](../.agents/skills/magic-page-lauren/scripts/evidence.py) accepts up to 1 MiB of reviewed JSON via standard input. [Ranking](../.agents/skills/magic-page-lauren/references/suggest.md) uses measurable signals and assigned priorities. [Scoring](../.agents/skills/magic-page-lauren/references/visual-critique.md) keeps unknowns explicit. The examples produce AUDIT first and a null overall score respectively. The helper does arithmetic. The reviewer supplies the judgment.
- [visual.py](../.agents/skills/magic-page-lauren/scripts/visual.py) uses an offline Playwright browser with page scripts blocked, a CSS probe, fixed viewport frames, measured node bounds and exact pixel counts for matched images. It accepts trusted, self-contained UTF-8 HTML snapshots up to 2 MiB each. Keep scripts, external assets and live URLs out of snapshots. The evaluation harness runs known JavaScript separately for the interactive account and [sales dashboard](../.agents/skills/magic-page-lauren/assets/dashboard.html) fixtures.

After approval, an isolated local comparison can be run with the following command. Use a fresh output name for every run.

```sh
.venv/bin/python -IB .agents/skills/magic-page-lauren/scripts/visual.py \
  evals/fixtures/before.html --after evals/fixtures/after.html \
  --browser chromium --output lauren-captures
```

For a structural dashboard redesign, add `--dashboard` with both HTML files. This adds a 1366 × 768 capture and a `dashboard` block to each frame with action dimensions, parent width, fully contained table row counts and review reasons. Unchanged sampled geometry, missing layout evidence, loss of all sampled actions or visible rows, large desktop controls and page overflow return exit code 2 for investigation. Confirm the meaning of each change and any intentional sizing with the [dashboard guide](../.agents/skills/magic-page-lauren/references/dashboard.md). The interactive example requires an actual browser session because the offline comparator blocks scripts.

The output directory must be a new direct child of the working directory. It contains viewport PNGs and a JSON report. The probe samples up to 300 matching nodes per frame. Inspect visual evidence yourself, including intentional scrolling regions. An element outside a scrollport is a lead for review. Flag unreliable pixel comparisons and use the [visual QA protocol](../.agents/skills/magic-page-lauren/references/visual-regression.md) to reconcile intentional changes, layout and semantic evidence.

The report stays partial even on a successful capture because live behavior, screen readers, full accessibility, missing resources and offscreen content require separate checks. Exit code 2 indicates invalid input, failed tooling or reported gaps such as omitted nodes. Review the error and any partial output before retrying. Never infer a clean interface from an empty result.
