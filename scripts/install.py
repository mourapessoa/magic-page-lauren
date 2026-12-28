"""Copy the complete skill into one selected repository without overwriting an installation."""
import argparse
from pathlib import Path
import shutil
import sys

NAME = "magic-page-lauren"
SOURCE = Path(__file__).resolve().parents[1] / ".agents/skills" / NAME
AGENTS = {"codex": ".agents", "cursor": ".agents", "devin": ".agents", "claude": ".claude"}


def install(target, agent):
    root = target.expanduser().resolve(strict=True)
    if not root.is_dir() or not (root / ".git").exists():
        raise ValueError("Select the root of the destination Git worktree")
    if not (SOURCE / "SKILL.md").is_file():
        raise ValueError("Source SKILL.md is missing")
    files = []
    for source in SOURCE.rglob("*"):
        relative = source.relative_to(SOURCE)
        if source.is_symlink():
            raise ValueError(f"Refusing linked source: {relative}")
        if source.is_file() and "__pycache__" not in relative.parts and source.suffix != ".pyc":
            files.append(relative)
    parent = root
    for part in (AGENTS[agent], "skills"):
        parent = parent / part
        if parent.is_symlink() or parent.resolve() != parent:
            raise ValueError(f"Refusing linked destination: {parent}")
        parent.mkdir(exist_ok=True)
    destination = parent / NAME
    if destination.exists() or destination.is_symlink():
        raise FileExistsError(f"Already present: {destination}. Compare versions before updating.")
    destination.mkdir()
    for relative in files:
        path = destination / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        with (SOURCE / relative).open("rb") as source, path.open("xb") as output:
            shutil.copyfileobj(source, output)
    return destination


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path, help="Destination Git worktree root")
    parser.add_argument("--agent", choices=AGENTS, default="codex",
                        help="Codex, Cursor and Devin share the default location")
    args = parser.parse_args()
    try:
        print(install(args.project, args.agent))
    except (ValueError, OSError, RuntimeError) as exc:
        sys.exit(f"Installation stopped: {exc}")
