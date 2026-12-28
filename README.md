# Magic Page Lauren

**Intelligent UX/UI Engineering**

*From product understanding to verified experiences.*

Magic Page Lauren is a repository-scoped Codex skill for designing, implementing and checking product interfaces. Start with the job someone needs to do. Finish with evidence that they can do it at the intended screen sizes.

| Principle | What it changes |
| --- | --- |
| **01 · Intelligence** | Understand the product, inspect the architecture, diagnose UX problems and rank interventions by observed impact. |
| **02 · Adaptive UX** | Give mobile, tablet and desktop their own composition. Preserve workflows, data meaning, component contracts and design tokens. |
| **03 · Visual Verification** | Compare before and after renders, inspect screenshots, exercise interaction states and report gaps in verification. |

## What it solves

An account manager can lose access to a payment action when a table overflows. A customer can submit twice when a loading state is invisible. A reader can miss a critical instruction when every element competes for attention. Lauren connects each symptom to a user task, a scoped change and an observable acceptance test.

- Five contextual discovery questions in one round, followed by a ten-part plan and explicit approval before any write.
- Four experience modes. **PERSUADE** helps someone decide, **OPERATE** supports productive work, **READ** supports comprehension and **EXPERIENCE** guides exploration.
- [28 prompt commands](docs/MODES.md) covering product context, critique, design systems, responsive engineering, tables, visual craft, accessibility, performance and regression checks.
- An evidence-based critique with ten heuristics and six dimensions. Unsupported scores remain unknown.
- Optional local tools for metadata discovery, ranking, scoring and Playwright comparison at seven viewport sizes. Missing capabilities are reported.

## Install in Codex

Open this checkout in Codex or copy the complete [skill folder](.agents/skills/magic-page-lauren) into `.agents/skills/` in an authorized target repository. Preserve any existing installation. Open Codex in that project, type `$` and select **Magic Page Lauren**. See [installation and browser setup](docs/INSTALLATION.md).

The instructions run without a package installation. Optional Python helpers use Python 3.10+. Browser capture requires Playwright and a compatible browser. Existing browser tools can be used directly.

## Try it

Enter these prompts in Codex. The words after the skill mention select an approach.

- `$magic-page-lauren`
- `$magic-page-lauren redesign dashboard`
- `$magic-page-lauren responsive tabela de clientes`
- `$magic-page-lauren critique landing page`
- `$magic-page-lauren polish formulário de cadastro`
- `$magic-page-lauren audit interface`
- `$magic-page-lauren distill dashboard`
- `$magic-page-lauren suggest next steps for the billing area`

### Example interaction

For `$magic-page-lauren table the financial ledger`, Lauren inspects the current table, styles and test tools and asks five questions. The operator replies “Keep the brand and APIs. I need to compare balances on a phone.” Lauren proposes an **OPERATE** plan with a named scroll region, aligned amounts, keyboard-reachable row actions and mobile and desktop checks. The operator chooses **Approve and execute**. The final report pairs each accepted change with a result or an explicit verification gap.

### Uso em português

Abra a pasta do projeto no Codex e digite `$magic-page-lauren` com o pedido. Para mudanças, responda às cinco perguntas sobre objetivo, direção visual, responsividade, intensidade e restrições. Você pode responder parcialmente. Revise o plano e escolha **Aprovar e executar**, **Ajustar o plano** ou **Cancelar**. Para receber apenas recomendações, use `$magic-page-lauren suggest melhorias na tela de pedidos`. [Veja a conversa de exemplo](docs/USAGE.md).

## Compatibility and limits

Use with existing HTML, CSS, JavaScript and framework projects. Native, canvas and Flutter screens can be reviewed through supplied captures or available platform tools. A screenshot cannot prove keyboard support or DOM semantics. The bundled offline renderer accepts self-contained HTML snapshots. Live application checks require an authorized preview and appropriate tools. The approval workflow is an instruction to the agent. Filesystem permissions remain a separate control.

See the [verification record](evals/RESULTS.md) for browser measurements, before-and-after captures and observed approval behavior.

## Repository

| Location | Content |
| --- | --- |
| [SKILL.md](.agents/skills/magic-page-lauren/SKILL.md) | Workflow, permissions and routing |
| [References](.agents/skills/magic-page-lauren/references) | Specialized playbooks loaded as needed |
| [Bundled helpers](.agents/skills/magic-page-lauren/scripts) | Metadata, evidence and offline visual comparison |
| [Validation](scripts/validation/check.py) | Metadata, Markdown links, prompt routing and optional Codex discovery |
| [Evaluations](evals/README.md) | Fifteen cases, runnable tests, verification limits and behavioral trials |
| [Architecture](docs/ARCHITECTURE.md) | Design decisions and evidence boundaries |

Read the [usage guide](docs/USAGE.md), [contribution guide](docs/CONTRIBUTING.md), [change history](CHANGELOG.md) and [rights notice](LICENSE).
