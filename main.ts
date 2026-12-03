// news-image-20261203: the entry program. It copies the front-page image
// drawn for Thursday 3 December 2026 to /output/entry.png.
// Node 22, standard library only. Run locally with:
//   MAKEFUN_OUTPUT_DIR=out node main.ts
// (the program creates the output directory itself).

import { copyFileSync, mkdirSync, statSync } from "node:fs";
import { join } from "node:path";
import { fileURLToPath } from "node:url";

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const entry = fileURLToPath(new URL("./entry.png", import.meta.url));
const dest = join(outDir, "entry.png");
// The harness promises a writable output dir, not that it already
// exists: create it, so a fresh container never fails the hand-in
// with ENOENT. Then verify the copy landed whole — the program runs
// twice and both runs must write the same bytes, so fail loudly here
// instead of handing in a partial file.
mkdirSync(outDir, { recursive: true });
copyFileSync(entry, dest);
if (statSync(dest).size !== statSync(entry).size) {
  throw new Error("entry.png copy incomplete");
}
