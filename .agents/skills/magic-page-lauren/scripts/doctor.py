"""Bounded, read-only project inventory. Does not run project scripts or load plugins."""
import argparse
import importlib.util
import json
import os
from pathlib import Path
import sys

SKIP = {"node_modules", "vendor", "build", "dist", "coverage", "target", "venv",
        "__pycache__", "out", "backups", "backup"}
LOCKS = {"pnpm-lock.yaml": "pnpm", "package-lock.json": "npm", "npm-shrinkwrap.json": "npm",
         "yarn.lock": "yarn", "bun.lock": "bun", "bun.lockb": "bun", "pubspec.lock": "pub",
         "poetry.lock": "poetry", "uv.lock": "uv"}
KNOWN = {"react", "react-dom", "next", "vue", "nuxt", "svelte", "@sveltejs/kit", "astro",
         "@angular/core", "react-native", "expo", "solid-js", "tailwindcss", "styled-components",
         "@mui/material", "bootstrap", "sass", "vite", "react-router", "vue-router", "playwright",
         "@playwright/test", "cypress", "vitest", "jest", "puppeteer", "axe-core", "storybook"}
LABELS = {"components", "ui", "layouts", "routes", "pages", "app", "tokens", "themes",
          "styles", "screenshots", "screens", "design-system", "e2e", "tests"}


def inspect(root, limit=5000):
    if not root.is_dir() or root.is_symlink() or root.resolve().parent == root.resolve():
        raise ValueError("Select a specific project directory")
    root = root.resolve(strict=True)
    issues, packages, signals = [], [], {}
    count = 0

    def add(key, path):
        group = signals.setdefault(key, {"count": 0, "examples": []})
        group["count"] += 1
        if len(group["examples"]) < 8:
            group["examples"].append(path.relative_to(root).as_posix())

    def error(exc):
        issues.append(f"Directory read failed: {exc}")

    for current, dirs, files in os.walk(root, onerror=error, followlinks=False):
        here = Path(current)
        dirs[:] = sorted(d for d in dirs if d not in SKIP and not d.startswith(".")
                         and not (here / d).is_symlink())
        for name in dirs:
            if name.lower() in LABELS:
                add(name.lower(), here / name)
        count += len(files) + len(dirs)
        if count > limit:
            issues.append(f"Entry budget of {limit} exceeded. Narrow the project root.")
            break
        for name in sorted(files):
            path = here / name
            if name.startswith("."):
                continue
            if path.is_symlink():
                if name in {"package.json", "PRODUCT.md", "DESIGN.md"}:
                    issues.append(f"Linked file skipped: {path.relative_to(root)}")
                continue
            if not path.is_file():
                continue
            if name in LOCKS:
                add(LOCKS[name], path)
            if name in {"PRODUCT.md", "DESIGN.md", "pubspec.yaml", "pyproject.toml",
                        "Cargo.toml", "Package.swift", "build.gradle", "build.gradle.kts"}:
                add(name, path)
            if path.suffix.lower() in {".css", ".scss", ".sass", ".less", ".vue", ".svelte",
                                       ".tsx", ".jsx", ".html", ".dart", ".swift", ".kt"}:
                add(path.suffix.lower(), path)
            if path.suffix.lower() in {".png", ".jpg", ".webp", ".avif"}:
                add("possible_visual_references", path)
            if name != "package.json":
                continue
            try:
                with path.open("rb") as stream:
                    raw = stream.read(524289)
                if len(raw) > 524288:
                    raise ValueError("manifest exceeds 512 KiB")
                doc = json.loads(raw)
                if not isinstance(doc, dict):
                    raise ValueError("invalid manifest")
                dependencies = set()
                for key in ("dependencies", "devDependencies", "peerDependencies"):
                    group = doc.get(key, {})
                    if not isinstance(group, dict):
                        raise ValueError(f"invalid {key}")
                    dependencies.update(group)
                scripts = doc.get("scripts", {})
                if not isinstance(scripts, dict):
                    raise ValueError("invalid scripts")
                manager = doc.get("packageManager", "")
                packages.append({"path": path.relative_to(root).as_posix(),
                                 "manager": manager.split("@")[0] if isinstance(manager, str) else None,
                                 "recognized": sorted(dependencies & KNOWN),
                                 "task_names": sorted(scripts)[:40]})
            except (ValueError, OSError, RecursionError) as exc:
                issues.append(f"{path.relative_to(root)}: {exc}")
    try:
        playwright = importlib.util.find_spec("playwright") is not None
    except (ImportError, ValueError, OSError) as exc:
        playwright = False
        issues.append(f"Playwright discovery failed: {exc}")
    return {"engine": "filesystem + JSON", "scope": "non-hidden metadata only, no links or build trees",
            "status": "partial" if issues else "inventory only", "issues": issues,
            "signals": signals, "manifests": packages,
            "python_playwright": "detected, launch unverified" if playwright else "unavailable",
            "remaining": "Inspect sources, alternate docs and browser tools. No rendered checks performed."}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    args = parser.parse_args()
    try:
        result = inspect(args.root)
    except (ValueError, OSError, RuntimeError) as exc:
        parser.error(f"Inventory unavailable: {exc}")
    print(json.dumps(result, indent=2))
    sys.exit(2 if result["issues"] else 0)
