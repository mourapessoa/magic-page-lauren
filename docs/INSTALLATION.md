# Install Magic Page Lauren

One [skill directory](../.agents/skills/magic-page-lauren) contains the entry point, references and optional utilities. Use a trusted copy and a project you are authorized to change. Keep the entire directory together. Only the Codex interface metadata is host-specific.

## Choose your agent

| Agent | Project location for the skill folder | Starting a review |
| --- | --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | `.agents/skills/` | Type `$`, select the skill and send `MAGIC review the invoice screen`. |
| [Cursor Agent](https://cursor.com/docs/context/skills) | `.agents/skills/` | Type `/` in Agent chat, select `magic-page-lauren` and add the task. |
| [Devin](https://docs.devin.ai/product-guides/skills) | `.agents/skills/` in a connected repository | Mention `@skills:magic-page-lauren MAGIC review the invoice screen`. The files must be available in the session's repository revision. |
| [Devin CLI](https://docs.devin.ai/cli/extensibility/skills/overview) | `.agents/skills/` | Use `/magic-page-lauren MAGIC review the invoice screen`. |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/` | Use `/magic-page-lauren MAGIC review the invoice screen`. |

Use one installation per discovery location. Codex, Cursor and Devin share a location. Some clients also read Claude's path. If both copies are present, check for duplicate picker entries and keep the copies in sync. The tested installation paths and the agent-specific runtime checks are documented separately in [verification results](../evals/RESULTS.md).

## Copy into an existing Git project

From the root of a local Lauren checkout, choose **one** command. Replace the example destination with the authorized worktree root. Python 3.10+ is sufficient. Use quotes around paths containing spaces.

```sh
python3 -IB scripts/install.py "/path/to/my-project"
```

For Claude Code use its own project path.

```sh
python3 -IB scripts/install.py "/path/to/my-project" --agent claude
```

The [copy helper](../scripts/install.py) also accepts `--agent codex`, `--agent cursor` and `--agent devin`. It creates a local copy, refuses linked destination directories or an existing skill, and leaves Git staging and publishing to you. If a copy is interrupted, inspect the incomplete directory before retrying. To upgrade, compare your local changes with the new skill folder and merge intentionally.

For a manual installation, copy the complete `magic-page-lauren` folder into the location above. The resulting path ends in `magic-page-lauren/SKILL.md`. Open the target project and restart the session if needed. There is no need to install any Python packages or global agent configuration for the Markdown workflow.

## Check an existing copy

A local installation is independent of this checkout. From the application root, point `skill` at the installation the agent actually reads. For Claude Code replace `.agents` with `.claude`.

```sh
skill=.agents/skills/magic-page-lauren
grep -F '[DASHBOARD](references/dashboard.md)' "$skill/SKILL.md" &&
  test -s "$skill/references/dashboard.md" &&
  test -s "$skill/references/dashboard-designer.md" &&
  test -s "$skill/licenses/Claude-Cortex-MIT.txt" &&
  test -s "$skill/assets/dashboard.html" &&
  echo "Dashboard guide and example found"
```

If these checks fail, compare the complete folder with the updated source. Preserve any local customizations outside skill discovery paths before replacing a copy. Install into the empty destination and review the resulting diff. Open a fresh session and confirm the agent can read the dashboard guide. For a one-off trial, a file-reading agent with access to both locations can follow the absolute path to the updated SKILL.md while working only in the intended app.

## Agents with file access

If native discovery is missing, give the agent the path to the installed skill and your task. From this checkout you can use the following message directly.

```text
Read .agents/skills/magic-page-lauren/SKILL.md and the relevant linked guides.
Use MAGIC to review the invoice screen. Suggest fixes in chat only.
State the evidence and checks you could not run.
```

Use the corresponding local path if the folder is elsewhere. A chat that can only see images needs the instructions and relevant references attached as well. For a review from a screenshot, provide the artifact and request a partial assessment. An agent without file or browser tools cannot independently change or test an application.

## Optional browser and validation environment

Reuse a trusted browser runner when available. For the repository tests, use Python 3.11+ and an isolated environment. These examples use a POSIX shell.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install PyYAML markdown-it-py playwright
.venv/bin/python -m playwright install chromium
.venv/bin/python -IB scripts/validation/check.py
LAUREN_BROWSER=chromium .venv/bin/python -IB -m unittest discover -s evals/cases -v
```

PyYAML and markdown-it-py serve repository validation only. To verify discovery specifically in Codex, run `.venv/bin/python -IB scripts/validation/check.py --codex` with Git and Codex CLI on POSIX. For Firefox or WebKit install the corresponding browser and select it with `LAUREN_BROWSER`. Follow [Playwright browser installation](https://playwright.dev/python/docs/browsers) for system dependencies.

With no browser available, run the non-browser checks in the [evaluation guide](../evals/README.md). Supply screenshots or source for a partial review. Never install dependencies in a consumer project as a side effect of discovery.

## Instalação em português

Copie a pasta inteira da skill para `.agents/skills/` no projeto de destino ou para `.claude/skills/` no Claude Code. O instalador acima aceita o caminho da raiz do projeto Git e preserva versões já instaladas. Para uma análise com qualquer agente que possa ler arquivos, indique o caminho de `SKILL.md` e peça uma revisão `MAGIC`. Para fazer alterações, a Lauren começa com cinco perguntas e aguarda aprovação do plano.
