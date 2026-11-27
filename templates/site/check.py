#!/usr/bin/env python3
"""Check a static-site entry folder before bundling/submitting.

Reads the entry folder (never runs its code) and checks every rule the
gate and the team's lessons require. Prints PASS/FAIL per check (WARN
for advice that does not block) and exits 0 only when everything passes.

Usage:
    python3 check.py [--config config.json] [entry-dir]

- entry-dir defaults to "entry" (relative to this script's folder's
  parent, or to the current directory when given as a path).
- --config reads the numeric caps from your config.json (see
  config.example.json). Defaults match the gate in RULES.txt:
  3-4 screenshots of at most 256 KiB each, first load at most 64 KiB
  gzip-9, dossier text at most 160 KiB.

Checks: folder + main.ts + vendor/makefun-frontend.ts; main.ts hands the
site in the way RULES.txt describes; app/index.html present and within
size; app/ within its entry/byte caps; no file under app/ loads anything
over the network (the gate's references row); 3-4 real screenshots, each
a whole PNG/JPEG within its size and dimension caps; README uses exactly
the 3 live make.fun badges, no shields.io, no placeholders; LICENSE
present; every internal link, script and stylesheet names a file that
exists; first load (index.html + its stylesheets and scripts, gzip-9)
within budget; source bytes within the dossier text cap; every .js/.mjs
file parses (via node --check when node is on PATH, skipped otherwise).
"""

import argparse
import gzip
import json
import re
import shutil
import struct
import subprocess
import sys
from pathlib import Path

PLACEHOLDER_MARKERS = (
    "REPLACE ME",
    "YOUR-SLUG-HERE",
    "TODO",
    "FIXME",
    "<SLUG>",
    "<GITHUB-USERNAME>",
    "<REPO-NAME>",
    "<YEAR>",
    "<YOUR NAME>",
    "SAMPLE DATA",
)

SOURCE_EXTENSIONS = (".html", ".htm", ".js", ".mjs", ".css", ".json")
ABSOLUTE_URL_RE = re.compile(r"(?:https?|wss?)://")
PROTOCOL_RELATIVE_RE = re.compile(
    r"(?:src|href)\s*=\s*[\"']//|url\(\s*[\"']?//|(?:from|import\()\s*[\"']//"
)
RUNTIME_NETWORK_RE = re.compile(
    r"\bfetch\s*\(|XMLHttpRequest|new\s+WebSocket|sendBeacon|new\s+EventSource\s*\("
)
HREF_RE = re.compile(r"""(?:src|href)\s*=\s*["']([^"']+)["']""")
LINK_STYLESHEET_RE = re.compile(
    r"""<link[^>]+rel\s*=\s*["'](?:stylesheet|preload|modulepreload)["'][^>]*href\s*=\s*["']([^"']+)["']"""
    r"""|<link[^>]+href\s*=\s*["']([^"']+)["'][^>]*rel\s*=\s*["'](?:stylesheet|preload|modulepreload)["']""",
    re.IGNORECASE,
)
SCRIPT_SRC_RE = re.compile(
    r"""<script[^>]+src\s*=\s*["']([^"']+)["']""", re.IGNORECASE
)
PAGE_LINK_RE = re.compile(r"""href\s*=\s*["']([^"']+\.html?(?:#[^"']*)?)["']""", re.IGNORECASE)


def load_config(path):
    if path and Path(path).is_file():
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    return {}


def is_source_file(path, app_dir):
    if path.suffix.lower() not in SOURCE_EXTENSIONS:
        return False
    if "vendor" in path.relative_to(app_dir).parts:
        return False
    name = path.name.lower()
    return not (
        name.endswith(".min.js")
        or name.endswith(".min.mjs")
        or name.endswith(".min.css")
    )


def image_dimensions(path):
    """Return (width, height, kind) for a PNG/JPEG file, or None."""
    data = path.read_bytes()
    if data[:8] == b"\x89PNG\r\n\x1a\n" and len(data) >= 24:
        width, height = struct.unpack(">II", data[16:24])
        return width, height, "PNG"
    if data[:2] == b"\xff\xd8":
        i = 2
        while i + 9 < len(data):
            if data[i] != 0xFF:
                i += 1
                continue
            marker = data[i + 1]
            if marker in (0xD8, 0xD9) or 0xD0 <= marker <= 0xD7:
                i += 2
                continue
            if i + 4 > len(data):
                break
            length = struct.unpack(">H", data[i + 2 : i + 4])[0]
            if marker in (0xC0, 0xC1, 0xC2):
                height, width = struct.unpack(">HH", data[i + 5 : i + 9])
                return width, height, "JPEG"
            i += 2 + length
    return None


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("entry_dir", nargs="?", default="entry")
    parser.add_argument("--config", default="config.json")
    args = parser.parse_args()

    config = load_config(args.config)
    shots_min = config.get("screenshots_required_min", 3)
    shots_max = config.get("screenshots_required_max", 4)
    max_shot_kib = config.get("max_screenshot_kib", 256)
    first_load_max = config.get("first_load_max_gzip_kib", 64) * 1024
    dossier_cap = config.get("dossier_text_max_bytes", 163840)

    entry_dir = Path(args.entry_dir)
    results = []
    warnings = []

    def check(name, ok, detail=""):
        results.append((name, ok, detail))
        status = "PASS" if ok else "FAIL"
        line = f"{status}: {name}"
        if detail:
            line += f" — {detail}"
        print(line)

    def warn(name, detail=""):
        warnings.append((name, detail))
        line = f"WARN: {name}"
        if detail:
            line += f" — {detail}"
        print(line)

    # 1. Folder, program and vendor library.
    check("entry folder exists", entry_dir.is_dir(), str(entry_dir))
    main_path = entry_dir / "main.ts"
    check("main.ts exists at the entry root", main_path.is_file(), str(main_path))
    vendor_path = entry_dir / "vendor" / "makefun-frontend.ts"
    vendor_ok = vendor_path.is_file() and vendor_path.stat().st_size > 0
    check(
        "vendor/makefun-frontend.ts exists (the kit's copy, unchanged)",
        vendor_ok,
        str(vendor_path),
    )
    if main_path.is_file():
        main_ts = main_path.read_text(encoding="utf-8")
        check(
            "main.ts calls buildDossier",
            "buildDossier" in main_ts,
        )
        check(
            "main.ts honours MAKEFUN_OUTPUT_DIR",
            "MAKEFUN_OUTPUT_DIR" in main_ts,
        )
        check(
            "main.ts copies app/ and screenshots/ to the output",
            '"app"' in main_ts and '"screenshots"' in main_ts,
        )

    # 2. app/ structure and caps.
    app_dir = entry_dir / "app"
    check("app/ exists", app_dir.is_dir(), str(app_dir))
    index_path = app_dir / "index.html"
    index_ok = index_path.is_file()
    check("app/index.html exists", index_ok, str(index_path))
    if index_ok:
        check(
            "app/index.html is at most 1 MiB",
            index_path.stat().st_size <= 1024 * 1024,
            f"{index_path.stat().st_size} bytes",
        )
    if app_dir.is_dir():
        entries = [p for p in app_dir.rglob("*")]
        total_bytes = sum(p.stat().st_size for p in entries if p.is_file())
        check(
            "app/ holds at most 993 files and directories",
            len(entries) <= 993,
            f"{len(entries)} entries",
        )
        check(
            "app/ totals at most 16 MiB",
            total_bytes <= 16 * 1024 * 1024,
            f"{total_bytes} bytes",
        )

    # 3. Offline: no file under app/ loads anything over the network.
    source_files = []
    if app_dir.is_dir():
        source_files = [
            p for p in app_dir.rglob("*") if p.is_file() and is_source_file(p, app_dir)
        ]
    external_hits = []
    protocol_hits = []
    for path in source_files:
        text = path.read_text(encoding="utf-8", errors="ignore")
        rel = str(path.relative_to(app_dir))
        for m in ABSOLUTE_URL_RE.finditer(text):
            line_no = text[: m.start()].count("\n") + 1
            external_hits.append(f"{rel}:{line_no}")
        for m in PROTOCOL_RELATIVE_RE.finditer(text):
            line_no = text[: m.start()].count("\n") + 1
            protocol_hits.append(f"{rel}:{line_no}")
    check(
        "no absolute http(s)/ws(s) URL in app/ source",
        not external_hits,
        "; ".join(external_hits[:5]),
    )
    check(
        "no protocol-relative //host reference in app/ source",
        not protocol_hits,
        "; ".join(protocol_hits[:5]),
    )
    runtime_hits = []
    for path in source_files:
        if path.suffix.lower() not in (".js", ".mjs"):
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        if RUNTIME_NETWORK_RE.search(text):
            runtime_hits.append(str(path.relative_to(app_dir)))
    if runtime_hits:
        warn(
            "runtime network call in app/ JS (fetch/XHR/WebSocket)",
            "; ".join(runtime_hits)
            + " — the gate does not check run-time loads, but a call to "
            "another origin breaks the offline rule; keep it only if it "
            "loads a file under app/",
        )

    # 4. Screenshots: 3-4 real PNG/JPEG images within the gate's caps.
    shots_dir = entry_dir / "screenshots"
    shots = []
    if shots_dir.is_dir():
        shots = sorted(
            p
            for p in shots_dir.iterdir()
            if p.is_file() and not p.name.startswith(".")
        )
    check(
        f"screenshots/ holds {shots_min}-{shots_max} images",
        shots_min <= len(shots) <= shots_max,
        f"{len(shots)} file(s): " + ", ".join(p.name for p in shots),
    )
    for shot in shots:
        dims = image_dimensions(shot)
        check(
            f"screenshot {shot.name} is a whole PNG or JPEG",
            dims is not None,
        )
        check(
            f"screenshot {shot.name} is at most {max_shot_kib} KiB",
            shot.stat().st_size <= max_shot_kib * 1024,
            f"{shot.stat().st_size} bytes",
        )
        if dims is not None:
            width, height, _kind = dims
            long_side, short_side = max(width, height), min(width, height)
            check(
                f"screenshot {shot.name} is {width}x{height} "
                f"(long side at most 1280, short side at least 360)",
                long_side <= 1280 and short_side >= 360,
            )
    if shots:
        print(f"Cover screenshot (first by name): {shots[0].name}")

    # 5. README: exactly the 3 live make.fun badges, no shields.io.
    readme_path = entry_dir / "README.md"
    check("README.md exists", readme_path.is_file(), str(readme_path))
    if readme_path.is_file():
        readme = readme_path.read_text(encoding="utf-8")
        badge_count = readme.count("make.fun/badge/")
        check(
            "README uses exactly the 3 live make.fun badges",
            badge_count == 3,
            f"found {badge_count}",
        )
        has_shields = "shields.io/badge" in readme or "img.shields.io" in readme
        check(
            "README has no static shields.io badges",
            not has_shields,
            "found a shields.io badge URL" if has_shields else "",
        )

    # 6. LICENSE present.
    license_path = entry_dir / "LICENSE"
    check(
        "LICENSE exists (OSI-approved, required at the repo root)",
        license_path.is_file() and license_path.stat().st_size > 0,
        str(license_path),
    )

    # 7. No placeholder text left in the entry (README, LICENSE, app/).
    placeholder_files = []
    scan_targets = []
    if readme_path.is_file():
        scan_targets.append(readme_path)
    if license_path.is_file():
        scan_targets.append(license_path)
    scan_targets.extend(source_files)
    for path in scan_targets:
        text = path.read_text(encoding="utf-8", errors="ignore")
        bad = [m for m in PLACEHOLDER_MARKERS if m in text]
        if bad:
            try:
                rel = str(path.relative_to(entry_dir))
            except ValueError:
                rel = str(path)
            placeholder_files.append(f"{rel} ({', '.join(bad)})")
    check(
        "no placeholder text left (sample data, <SLUG>, TODO, ...)",
        not placeholder_files,
        "; ".join(placeholder_files[:5]),
    )

    # 8. Every internal link, script and stylesheet names a file that exists.
    missing_refs = []
    for path in source_files:
        if path.suffix.lower() not in (".html", ".htm"):
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        refs = set()
        refs.update(HREF_RE.findall(text))
        for groups in LINK_STYLESHEET_RE.findall(text):
            refs.update(g for g in groups if g)
        refs.update(SCRIPT_SRC_RE.findall(text))
        refs.update(PAGE_LINK_RE.findall(text))
        for ref in refs:
            clean = ref.split("#")[0].split("?")[0]
            if not clean or "://" in clean or clean.startswith(("data:", "mailto:")):
                continue
            target = (path.parent / clean).resolve()
            try:
                target.relative_to(app_dir.resolve())
            except ValueError:
                missing_refs.append(f"{path.name}: {ref} (outside app/)")
                continue
            if not target.is_file():
                missing_refs.append(f"{path.name}: {ref} (no such file)")
    check(
        "every internal link/script/stylesheet names a file in app/",
        not missing_refs,
        "; ".join(missing_refs[:5]),
    )

    # 9. First load: index.html + its stylesheets and scripts, gzip-9.
    if index_ok:
        first_load = {index_path}
        text = index_path.read_text(encoding="utf-8", errors="ignore")
        for groups in LINK_STYLESHEET_RE.findall(text):
            for ref in groups:
                if ref:
                    first_load.add((app_dir / ref.split("#")[0]).resolve())
        for ref in SCRIPT_SRC_RE.findall(text):
            first_load.add((app_dir / ref.split("#")[0]).resolve())
        total_gzip = 0
        missing_first = []
        for f in sorted(first_load):
            if not f.is_file():
                missing_first.append(str(f))
                continue
            total_gzip += len(gzip.compress(f.read_bytes(), compresslevel=9))
        check(
            f"first load is at most {first_load_max // 1024} KiB gzip-9",
            total_gzip <= first_load_max and not missing_first,
            f"{total_gzip} bytes gzip"
            + (f"; missing: {', '.join(missing_first)}" if missing_first else ""),
        )

    # 10. Dossier estimate: source bytes vs the 160 KiB text cap.
    source_bytes = sum(p.stat().st_size for p in source_files)
    pct = 100.0 * source_bytes / dossier_cap
    check(
        f"source bytes fit the dossier text cap "
        f"({source_bytes}/{dossier_cap} bytes, {pct:.1f}%)",
        source_bytes <= dossier_cap,
        "over the cap — the dossier would cut source files off" if source_bytes > dossier_cap else "",
    )
    if pct > 80:
        warn(
            "dossier text over 80% of its cap",
            f"{pct:.1f}% used — check the size again before adding features",
        )

    # 11. Every .js/.mjs file parses (node --check when node is on PATH).
    node = shutil.which("node")
    js_files = [
        p
        for p in source_files
        if p.suffix.lower() in (".js", ".mjs")
    ]
    if node is None:
        if js_files:
            warn("node not on PATH — JS syntax not checked", "run node --check yourself")
    else:
        bad_js = []
        for path in js_files:
            proc = subprocess.run(
                [node, "--check", str(path)],
                capture_output=True,
                text=True,
            )
            if proc.returncode != 0:
                err_lines = [
                    line.strip()
                    for line in (proc.stderr or "").splitlines()
                    if line.strip() and "Node.js v" not in line
                ]
                detail = next(
                    (line for line in err_lines if "Error" in line),
                    err_lines[0] if err_lines else "parse error",
                )
                bad_js.append(f"{path.relative_to(app_dir)}: {detail}")
        check(
            "every app/ .js/.mjs file parses (node --check)",
            not bad_js,
            "; ".join(bad_js[:5]),
        )

    failed = [name for name, ok, _ in results if not ok]
    print()
    if failed:
        print(f"{len(failed)} check(s) failed out of {len(results)}.")
        return 1
    print(f"All {len(results)} checks passed ({len(warnings)} warning(s)).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
