// main.ts — hand in a static site for a make.fun site bounty.
//
// Run it after you built the site in app/ and took 3-4 real screenshots
// into screenshots/ (see README.md):
//
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
//
// Outside the grader, MAKEFUN_OUTPUT_DIR stands in for /output. The
// program copies app/ and screenshots/ into the output directory and
// writes /output/dossier.json with buildDossier from
// vendor/makefun-frontend.ts (the kit's copy, unchanged). It must write
// the same bytes on every run: no timestamps, no randomness, no network.
//
// Node 22, standard library only; nothing is installed before it runs.
import { cpSync, mkdirSync, rmSync, writeFileSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";
import { buildDossier } from "./vendor/makefun-frontend.ts";

const REPO_ROOT = dirname(fileURLToPath(import.meta.url));
const OUTPUT_DIR = process.env.MAKEFUN_OUTPUT_DIR || "/output";

// The gate's caps for a site bounty (RULES.txt): dossier text at most
// 160 KiB, 3-4 screenshots of at most 256 KiB each, app/ at most 993
// entries and 16 MiB, paths at most 1000 bytes. Passing the caps makes
// this program fail exactly where the scorer would.
const DOSSIER_CAPS = {
  text_max_bytes: 163840,
  screenshots: { max: 4, max_bytes: 256 * 1024 },
  app_max_files: 993,
  app_max_bytes: 16 * 1024 * 1024,
  app_path_max_bytes: 1000,
};

function main(): void {
  const out = resolve(OUTPUT_DIR);
  if (out === resolve(REPO_ROOT) || out === resolve("/")) {
    throw new Error(
      `main.ts: refusing to write the output into ${out} (set MAKEFUN_OUTPUT_DIR to a scratch directory, e.g. out/)`,
    );
  }
  rmSync(out, { recursive: true, force: true });
  mkdirSync(out, { recursive: true });
  cpSync(join(REPO_ROOT, "app"), join(out, "app"), { recursive: true });
  cpSync(join(REPO_ROOT, "screenshots"), join(out, "screenshots"), {
    recursive: true,
  });
  try {
    const dossier = buildDossier(out, DOSSIER_CAPS);
    writeFileSync(join(out, "dossier.json"), dossier);
  } catch (error) {
    const message = error instanceof Error ? error.message : String(error);
    console.error(`main.ts: cannot build the dossier: ${message}`);
    console.error(
      "Check app/ and screenshots/ against the gate in RULES.txt " +
        "(3-4 real screenshots, every file offline, app/index.html " +
        "present), then run again.",
    );
    throw error;
  }
  console.log(`Wrote ${out}/dossier.json`);
}

main();
