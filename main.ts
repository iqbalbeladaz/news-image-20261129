// news-image-20261129 entry program (Node 22, standard library only).
//
// The finished picture lives beside this file as entry.png. This program
// hands that exact file to the harness as /output/entry.png. It reads no
// network, rolls no dice, and writes the same bytes on every run, so the
// grader's two runs agree byte for byte.
//
// To try it outside the grader's container, point MAKEFUN_OUTPUT_DIR at
// a scratch folder first:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const here = path.dirname(fileURLToPath(import.meta.url));
const destination = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";

fs.mkdirSync(destination, { recursive: true });
fs.copyFileSync(path.join(here, "entry.png"), path.join(destination, "entry.png"));
