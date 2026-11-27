#!/usr/bin/env python3
"""Check a one-liner entry folder before bundling/submitting.

Reads the entry folder (never runs its code: the LINE value is extracted
with ast, not by importing or executing main.py) and checks every rule
the gate and the team's lessons require. Prints PASS/FAIL per check and
exits 0 only when everything passes.

Usage:
    python3 check.py [--config config.json] [--max-chars N] [entry-dir]

- entry-dir defaults to "entry" (relative to this script's folder's
  parent, or to the current directory when given as a path).
- --config reads max_chars / slug from your config.json (see
  config.example.json). --max-chars overrides it. Default limit: 200.
"""

import argparse
import ast
import json
import sys
from pathlib import Path

PLACEHOLDER_MARKERS = ("REPLACE ME", "YOUR-SLUG-HERE", "TODO", "FIXME")


def load_config(path):
    if path and Path(path).is_file():
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    return {}


def extract_line(main_path):
    """Return the LINE string from main.py, or None if not found.

    Parses the file with ast only; nothing in main.py is executed.
    """
    tree = ast.parse(main_path.read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if not isinstance(node, ast.Assign):
            continue
        for target in node.targets:
            if isinstance(target, ast.Name) and target.id == "LINE":
                try:
                    value = ast.literal_eval(node.value)
                except (ValueError, SyntaxError):
                    return None
                if isinstance(value, str):
                    return value
    return None


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("entry_dir", nargs="?", default="entry")
    parser.add_argument("--config", default="config.json")
    parser.add_argument("--max-chars", type=int, default=None)
    args = parser.parse_args()

    config = load_config(args.config)
    max_chars = args.max_chars or config.get("max_chars") or 200
    entry_dir = Path(args.entry_dir)
    results = []

    def check(name, ok, detail=""):
        results.append((name, ok, detail))
        status = "PASS" if ok else "FAIL"
        line = f"{status}: {name}"
        if detail:
            line += f" — {detail}"
        print(line)

    # 1. Folder and main.py exist.
    check("entry folder exists", entry_dir.is_dir(), str(entry_dir))
    main_path = entry_dir / "main.py"
    check("main.py exists", main_path.is_file(), str(main_path))

    line = extract_line(main_path) if main_path.is_file() else None

    # 2. The line itself.
    check("LINE is present in main.py", line is not None)
    if line is not None:
        text = line.strip()
        check("line is not empty", bool(text))
        check(
            "line is a single line",
            "\n" not in line and "\r" not in line,
        )
        check(
            f"line is within the limit ({len(text)}/{max_chars} chars)",
            len(text) <= max_chars,
            f"{len(text)} characters" if len(text) > max_chars else "",
        )
        bad = [m for m in PLACEHOLDER_MARKERS if m in line]
        check("line has no placeholder text", not bad, ", ".join(bad))

    # 3. README: exists, uses the 3 live make.fun badges, no placeholders.
    readme_path = entry_dir / "README.md"
    check("README.md exists", readme_path.is_file(), str(readme_path))
    if readme_path.is_file():
        readme = readme_path.read_text(encoding="utf-8")
        check(
            "README uses live make.fun badges",
            "make.fun/badge/" in readme,
        )
        has_shields = (
            "shields.io/badge" in readme or "img.shields.io" in readme
        )
        check(
            "README has no static shields.io badges",
            not has_shields,
            "found a shields.io badge URL" if has_shields else "",
        )
        bad = [m for m in PLACEHOLDER_MARKERS if m in readme]
        check("README has no placeholder text", not bad, ", ".join(bad))

    failed = [name for name, ok, _ in results if not ok]
    print()
    if failed:
        print(f"{len(failed)} check(s) failed out of {len(results)}.")
        return 1
    print(f"All {len(results)} checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
