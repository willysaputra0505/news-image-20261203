// news-image-20261203: the entry program. It copies the front-page image
// drawn for Thursday 3 December 2026 to /output/entry.png.
// Node 22, standard library only. Run locally with:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync } from "node:fs";
import { join } from "node:path";
import { fileURLToPath } from "node:url";

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const entry = fileURLToPath(new URL("./entry.png", import.meta.url));
copyFileSync(entry, join(outDir, "entry.png"));
