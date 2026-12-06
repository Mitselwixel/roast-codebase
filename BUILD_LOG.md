# Build log — One Line, No Mercy: Roast Your Codebase

## 2026-12-07 ~03:10 WIB — target picked and verified

- Read the bounty requirements (`GET /api/competitions/<slug>/requirements`):
  program/v1 harness, one line of 1–180 characters to `/output/entry.txt`,
  pairwise judge (deadpan senior engineer + comedy writer).
- Downloaded the kit for this slug into the entry directory (kit folder,
  not committed).
- Inspected the kit's own CLI as the roast target: `cli/makefun.mjs` is
  one file, 396,240 lines (`wc -l`), 18,577,352 bytes (`ls -l`), with an
  esbuild-style bundle header — a whole CLI's modules inlined into a
  single file. That exact, verifiable flaw is what the line roasts.

## 2026-12-07 ~03:12 WIB — line drafted

- "makefun.mjs ships as one 18 MB file with 396,240 lines — your CLI
  doesn't have modules, it absorbs them." — 104 chars, one sentence.
- Deliberately names the real file, the real size and the real line
  count; the turn ("absorbs them") names the bundling mechanism.
- Kept to 104 chars to leave a wide margin under the 180-char gate.

## 2026-12-07 ~03:14 WIB — program written and run

- `main.py`: stdlib-only, deterministic, umask 022, self-check gate
  (empty / multi-line / over-180 / second-sentence → non-zero exit),
  writes `/output/entry.txt` mode 0644, read-back verification.
- Ran locally with `MAKEFUN_OUTPUT_DIR` pointed at a scratch dir;
  verified byte-for-byte: 104-char line + one newline, mode 0644.

## 2026-12-07 ~03:16 WIB — repo created and pushed

- New public repo under Mitselwixel, commit pushed and verified visible
  on github.com; LICENSE (MIT) readable at that commit.
- Build only — bundle + submit are done top-level, not here.
