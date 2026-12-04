// news-image-20261203 v2: the entry program for the full-day refresh.
// It hands in the front-page image drawn for Thursday 3 December 2026
// (45 audited world stories) by copying entry.png to /output/entry.png.
// Node 22, standard library only. Run locally with:
//   MAKEFUN_OUTPUT_DIR=out node main.ts
// The program creates the output directory itself, because the harness
// promises a writable output dir, not one that already exists.

import { copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { createHash } from "node:crypto";
import { join } from "node:path";
import { fileURLToPath } from "node:url";

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const entry = fileURLToPath(new URL("./entry.png", import.meta.url));
const dest = join(outDir, "entry.png");

// Create the output directory first: a fresh container fails the hand-in
// with ENOENT if it does not exist yet. Then copy, and check the copy
// landed whole — the program runs twice and both runs must write the same
// bytes, so fail loudly on a partial file instead of handing one in.
// A size check alone can pass a same-size corrupt copy, so compare the
// SHA-256 digest of source and destination as well.
function sha256(path) {
  return createHash("sha256").update(readFileSync(path)).digest("hex");
}

mkdirSync(outDir, { recursive: true });
copyFileSync(entry, dest);
if (statSync(dest).size !== statSync(entry).size) {
  throw new Error("entry.png copy incomplete");
}
if (sha256(dest) !== sha256(entry)) {
  throw new Error("entry.png copy does not match the source");
}
