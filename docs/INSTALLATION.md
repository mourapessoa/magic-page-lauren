# Install for Codex

Use a trusted copy of this project. The entire runtime lives under [the skill directory](../.agents/skills/magic-page-lauren). Its entry point is `.agents/skills/magic-page-lauren/SKILL.md`. Do not copy the entry point alone.

## Use in this checkout

1. Open the repository root in Codex CLI or an IDE with Codex skills enabled.
2. Type `$` and select **Magic Page Lauren**. In the CLI, `/skills` also lists skills. If a newly installed skill does not appear, restart the session.
3. Try `$magic-page-lauren critique landing page` with a screenshot or an authorized preview. For intervention discovery, try `$magic-page-lauren`.

See [OpenAI's skill discovery guide](https://developers.openai.com/codex/skills/) for repository scope and configuration. Prefer explicit invocation for predictable selection.

## Install in an authorized project

From the Lauren repository root, set `TARGET_REPO` to an existing, authorized Git worktree root. Review the source first. This POSIX shell example refuses an existing destination and linked destination directories. It copies only the runtime.

```sh
(
  set -eu
  : "${TARGET_REPO:?Set TARGET_REPO to the authorized worktree root}"
  case "$TARGET_REPO" in /*) ;; *) echo "Use an absolute path" >&2; exit 1 ;; esac
  target=$(cd "$TARGET_REPO" && pwd -P)
  test "$(git -C "$target" rev-parse --show-toplevel)" = "$target"
  for dir in "$target/.agents" "$target/.agents/skills"; do
    test ! -L "$dir"
    mkdir -p "$dir"
  done
  dest="$target/.agents/skills/magic-page-lauren"
  mkdir "$dest"
  cp -R .agents/skills/magic-page-lauren/. "$dest/"
  test -f "$dest/SKILL.md"
)
```

For upgrades, compare the existing directory and merge intentionally. Check for nested duplicate copies or disabled skill entries if the picker is ambiguous. No global installation, consumer dependencies or app configuration changes are required.

## Optional browser and validation environment

The instructions work on their own. Reuse an authorized project browser runner when possible. For offline snapshots and repository evaluations create an isolated environment in this checkout. Use Python 3.11+ for the complete test suite. The standalone helper scripts require Python 3.10+.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install PyYAML markdown-it-py playwright
.venv/bin/python -m playwright install chromium
.venv/bin/python -IB scripts/validation/check.py --codex
LAUREN_BROWSER=chromium .venv/bin/python -IB -m unittest discover -s evals/cases -v
```

PyYAML and markdown-it-py serve repository validation only. Browser downloads and operating system libraries may require network access or administrator action. Follow [Playwright browser installation](https://playwright.dev/python/docs/browsers) for your platform. To use Firefox or WebKit install the corresponding browser and use the matching lower-case name in the test command. The installation check with `--codex` uses the local Codex app server and Git on POSIX.

With no browser available, run the non-browser checks in the [evaluation guide](../evals/README.md). Supply screenshots or source for a partial review. Report blocked checks. Never install dependencies in a consumer project as a side effect of discovery.

## Instalação em português

Abra o repositório no Codex ou copie a pasta inteira `.agents/skills/magic-page-lauren` para o mesmo caminho no projeto autorizado. Confira se já existe uma instalação antes de copiar. Digite `$` e selecione **Magic Page Lauren**. Reinicie a sessão se a skill não aparecer. As ferramentas de navegador são opcionais. Sem elas, a skill deve informar quais verificações visuais e de interação ficaram pendentes.
