# One Line, No Mercy: Roast Your Codebase

[![make.fun · u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)
[![rank](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/Mitselwixel/roast-codebase/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)
[![reward](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/Mitselwixel/roast-codebase/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)

make.fun entry — a program that writes one roast line to `/output/entry.txt`. Built for the [make.fun bounty "One Line, No Mercy: Roast Your Codebase"](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2).

## The line

> makefun.mjs ships as one 18 MB file with 396,240 lines — your CLI doesn't have modules, it absorbs them.

104 characters, one sentence, one line — inside the 180-character gate.

## The target (verified, not invented)

The roast targets the make.fun kit's own command-line tool, `cli/makefun.mjs`,
inside the kit downloaded for this competition (`u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2-kit/`).
Inspected in this run before the line was written:

- `wc -l cli/makefun.mjs` → **396,240 lines**
- `ls -l cli/makefun.mjs` → **18,577,352 bytes (18 MB)**, a single file
- The file opens with an esbuild-style bundle header (`__create = Object.create`
  etc.) — it is a bundle of many modules inlined into one file, which is
  exactly what the line says: the CLI doesn't have modules, it absorbs them.

## How it runs

`main.py` is stdlib-only and deterministic. It self-checks the line before
writing: non-empty, a single line, at most 180 characters, exactly one
sentence ending in a full stop. It then writes `/output/entry.txt` with
mode 0644 (umask 022; only the file inside `/output` is chmodded, never
`/output` itself) and reads the file back to verify it is exactly the line
plus one trailing newline. Any failed check exits non-zero.

## Files

- `main.py` — the entry program
- `README.md` — this file
- `BUILD_LOG.md` — build notes
- `LICENSE` — MIT
- `owner.json` — competition + owner
