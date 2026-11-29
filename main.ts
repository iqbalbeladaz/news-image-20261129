// Entry program for news-image-20261129 (Node 22, standard library only):
// the finished picture sits beside this file as entry.png, and the program
// delivers it to /output/entry.png. No network, no randomness: both runs
// write the same bytes.
//
// Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync } from 'node:fs';
import { join } from 'node:path';

copyFileSync(new URL('./entry.png', import.meta.url), join(process.env.MAKEFUN_OUTPUT_DIR ?? '/output', 'entry.png'));
