"""Validate local skill packaging, reachable documentation, metadata and prompt routing."""
from pathlib import Path
import ast
import json
import os
import subprocess
import tempfile

try:
    import yaml
    from markdown_it import MarkdownIt
except ImportError as exc:
    raise SystemExit(f"Validation unavailable: {exc}. Install PyYAML and markdown-it-py.") from exc


ROOT = Path(__file__).resolve().parents[2]
NAME = "magic-page-lauren"
SKILL = ROOT / ".agents/skills" / NAME
ENTRY = SKILL / "SKILL.md"
COMMANDS = set("MAGIC DASHBOARD FILTERS SHAPE SUGGEST INIT DOCUMENT EXTRACT CRITIQUE AUDIT REDESIGN POLISH BOLDER "
               "QUIETER DISTILL HARDEN ONBOARD ANIMATE COLORIZE TYPESET LAYOUT DELIGHT "
               "OVERDRIVE CLARIFY ADAPT OPTIMIZE TABLE ADAPTIVE RESPONSIVE".split())
COMMANDS.update(("DESIGN SYSTEM", "VISUAL QA"))
ALIASES = {"DASHBOARD-DESIGNER": "DASHBOARD"}
PARSER = MarkdownIt().enable("table")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def metadata():
    start, raw, _ = ENTRY.read_text(encoding="utf-8").split("---\n", 2)
    meta = yaml.safe_load(raw)
    require(not start and meta["name"] == NAME, "Incorrect frontmatter or skill name")
    require(isinstance(meta["description"], str) and 1 <= len(meta["description"].strip()) <= 1024,
            "Invalid description")
    interface = yaml.safe_load((SKILL / "agents/openai.yaml").read_text(encoding="utf-8"))["interface"]
    require(interface["display_name"] == "Magic Page Lauren", "Invalid display name")
    require(25 <= len(interface["short_description"]) <= 64, "Invalid short description")
    require(f"${NAME}" in interface["default_prompt"], "Missing skill mention")


def documents():
    # Parse actual Markdown tokens so shell snippets and inline examples do not become links.
    files = {ROOT / "README.md", ROOT / "CHANGELOG.md", ROOT / "evals/README.md"}
    files.update(ROOT / "docs" / f"{name}.md" for name in
                 ("INSTALLATION", "USAGE", "MODES", "ARCHITECTURE", "CONTRIBUTING"))
    files.update((ROOT / "docs").rglob("*.md"))
    files.update((ROOT / "evals").rglob("*.md"))
    files.update(SKILL.rglob("*.md"))
    graph, routes, aliases, examples = {}, {}, {}, set()
    for path in sorted(files):
        graph[path] = set()
        for token in PARSER.parse(path.read_text(encoding="utf-8")):
            children = token.children or []
            for i, child in enumerate(children):
                if child.type == "code_inline" and child.content.startswith("$" + NAME):
                    examples.add(child.content)
                if child.type not in ("link_open", "image"):
                    continue
                href = child.attrGet("href" if child.type == "link_open" else "src")
                if href.startswith(("https://", "http://")):
                    continue
                dest = (path.parent / href).resolve(strict=True)
                limit = SKILL if path.is_relative_to(SKILL) else ROOT
                require(dest.is_relative_to(limit), f"Escaping link in {path}: {href}")
                graph[path].add(dest)
                if path == ENTRY and child.type == "link_open":
                    label = children[i + 1].content
                    if label.upper() in ALIASES:
                        aliases[label.upper()] = dest
                    if label in COMMANDS:
                        require(label not in routes, f"Duplicate route: {label}")
                        require(dest.parent == SKILL / "references" and dest.suffix == ".md",
                                f"Invalid command reference: {label}")
                        routes[label] = dest
    require(set(routes) == COMMANDS, f"Missing commands: {COMMANDS-set(routes)}")
    require(len(set(routes.values())) == len(COMMANDS), "Expected dedicated references")
    for alias, command in ALIASES.items():
        require(aliases.get(alias) == routes[command], f"Alias {alias} must link to {command}")
    require(list(SKILL.rglob("SKILL.md")) == [ENTRY], "Keep a single installable entry point")
    seen, remaining = set(), [ENTRY]
    while remaining:
        path = remaining.pop()
        if path not in seen:
            seen.add(path)
            remaining.extend(graph.get(path, set()))
    for part in SKILL.rglob("*"):
        if part.is_file() and part.suffix in {".md", ".py", ".txt", ".html"}:
            require(part in seen, f"Unreachable skill resource: {part}")
    require(SKILL / "references/dashboard-designer.md" in graph[routes["DASHBOARD"]],
            "DASHBOARD must load its design method")
    vocabulary = set(routes) | set(aliases)
    used = set()
    for example in examples:
        mention, *words = example.upper().split()
        require(mention == "$" + NAME.upper(), f"Invalid mention: {example}")
        if not words:
            continue
        phrase = " ".join(words)
        match = next((key for key in sorted(vocabulary, key=len, reverse=True)
                     if phrase == key or phrase.startswith(key + " ")), None)
        require(match is not None, f"Unrouted example: {example}")
        used.add(match)
    require("$" + NAME in examples and used == vocabulary, f"Examples missing for {vocabulary-used}")
    print(f"{len(files)} documents, {sum(map(len, graph.values()))} link targets, "
          f"{len(routes)} command routes, aliases: {len(aliases)}, {len(examples)} prompt examples checked")


def discovery():
    """Ask the real Codex app server to discover an isolated copy, without a model turn."""
    import shutil
    with tempfile.TemporaryDirectory() as tmp:
        base = Path(tmp)
        (base / "codex").mkdir()
        project = base / "project"
        dest = project / SKILL.relative_to(ROOT)
        shutil.copytree(SKILL, dest)
        subprocess.run(["git", "init", "--quiet", str(project)], check=True)
        requests = [
            {"id": 1, "method": "initialize", "params": {
                "clientInfo": {"name": "lauren_validation", "version": "1.0"}}},
            {"method": "initialized"},
            {"id": 2, "method": "skills/list", "params": {"cwds": [str(project)], "forceReload": True}},
        ]
        # Keep stdin open until both replies arrive. Some servers close immediately at EOF.
        import selectors
        with subprocess.Popen(["codex", "app-server", "--listen", "stdio://"], cwd=project,
                              env={**os.environ, "CODEX_HOME": str(base / "codex")},
                              stdin=subprocess.PIPE, stdout=subprocess.PIPE, bufsize=0) as server:
            try:
                with selectors.DefaultSelector() as ready:
                    ready.register(server.stdout, selectors.EVENT_READ)
                    for request in requests:
                        server.stdin.write((json.dumps(request) + "\n").encode())
                        if "id" not in request:
                            continue
                        while True:
                            require(ready.select(15), "Codex response timed out")
                            line = server.stdout.readline()
                            require(line, "Codex app server closed without responding")
                            response = json.loads(line)
                            if response.get("id") == request["id"]:
                                require("result" in response, f"Codex failed: {response.get('error')}")
                                break
            finally:
                server.terminate()
        group = response["result"]["data"][0]
        matches = [s for s in group["skills"] if s["name"] == NAME and s["scope"] == "repo"]
        require(not group["errors"] and len(matches) == 1, "Expected one repo-scoped skill")
        item = matches[0]
        require(item["enabled"] and Path(item["path"]).resolve() == dest / "SKILL.md",
                "Incorrect Codex discovery path or disabled skill")
        require(item["interface"]["displayName"] == "Magic Page Lauren", "Incorrect interface")
        print("Codex skills/list recognized the isolated repository installation")


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--codex", action="store_true", help="Check discovery with Codex CLI on POSIX")
    args = parser.parse_args()
    metadata()
    documents()
    for folder in (SKILL / "scripts", ROOT / "evals/cases", ROOT / "scripts"):
        for source in folder.rglob("*.py"):
            ast.parse(source.read_text(encoding="utf-8"), filename=str(source))
    if args.codex:
        discovery()
    print("Package checks passed")
