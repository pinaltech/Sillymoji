Status: running

# Polish board

The orchestrator's memory for `docs/polish-prompt.md`. Read this first after a summary or restart, then compare with
`git worktree list` and `subagent_status`.

Working branch: `main` (the checkout was clean at the start, 698a006a).

## Now

- Directory 1 is done and on `main`.
- Directory 2, step 4: five artists running. Next is step 5, reviewing every changed design.

## Directories

| # | Directory | Designs | State |
|--:|:--|--:|:--|
| 1 | `regular/05-food-drink` | 132 | done |
| 2 | `regular/06-travel-places` | 221 | in progress |
| 3 | `regular/07-activities` | 85 | todo |
| 4 | `regular/08-objects` | 268 | todo |
| 5 | `regular/09-symbols` | 224 | todo |
| 6 | `regular/10-flags` | 270 | todo |
| 7 | `regular/03-components` | 9 | todo |
| 8 | `regular/01-smileys-emotion` | 172 | todo |
| 9 | `regular/04-animals-nature` | 161 | todo |
| 10 | `regular/02-people-body` | 390 | todo |
| 11 | `preview/02-people-body` | 1 | todo |
| 12 | `preview/04-animals-nature` | 2 | todo |
| 13 | `preview/05-food-drink` | 1 | todo |
| 14 | `preview/06-travel-places` | 1 | todo |
| 15 | `extended/01-smileys-emotion` | 13 | todo |
| 16 | `extended/02-people-body` | 29 | todo |
| 17 | `extended/04-animals-nature` | 9 | todo |
| 18 | `extended/05-food-drink` | 1 | todo |
| 19 | `extended/06-travel-places` | 30 | todo |
| 20 | `extended/07-activities` | 399 | todo |
| 21 | `extended/08-objects` | 338 | todo |
| 22 | `extended/09-symbols` | 4,785 | todo |
| 23 | `extended/10-flags` | 1,128 | todo |
| 24 | `extended-preview/09-symbols` | 72 | todo |
| 25 | `web-only/10-flags` | 3 | todo |

## Lanes running

Directory 2, workflow run `089b7e99-1a2f-4c88-bca5-64ff7bb33849`, five children `d02-A` to `d02-E` (child run ids via `subagent_status`).
Worktrees `../worktrees/sillymoji-d02-<L>`, branches `polish/d02-<L>`, notes and briefs `../worktrees/notes/d02-<L>/`.
A buildings (28), B road vehicles (28), C rail, planes, signals, water and air (47), D places (39), E sky and time (79, of which 24 clocks).

## Tools of mine, outside the repo

- `../worktrees/tools/lanes.py SPEC.json [--check]` checks lane coverage, then makes worktrees, stem files and `brief.md` per lane.
  `../worktrees/tools/d01.py` writes the spec for directory 1; copy it for the next ones. `contest: true` for under 10 designs.
- Launch with the `subagent` tool, `tasks` with `cwd` per worktree; the task text points at the brief.
- The 64-launch cap counts per run tree (one launch call), so it doesn't limit the job.

## Lessons for later briefs

- Scattered marks (freckles, crumbs, grains): plain random placement clumps. Space them (`scatter()` in `food/bake.py`), keep them whole and off edges, hems and holes.
- Replacing a floating mark is better than deleting it if the surface would end up blanker than its neighbours.
- Grooves and strands: two or three faint ones per part. More reads as hair.
- Marks around a tube or can run edge to edge and curve like its visible end.
- A stacked solid is one wall shape under one top shape. Two shifted copies leave kinks at the ends.
- Many descriptions were stale: compare every `@sym` text with the drawing.

## Accepted spec edits

- d01: R8 (fine specks evenly spread, minimum distance), R12 (marks on a tube curve like its visible end), §25.2 (upright wall is one shape; a box is one silhouette), §06/§25.3 pickle, §25/§25.1/§26 file names, tamale row. All were EDIT verdicts.

## Revisit list

None yet.

## For later directories

- d04 `08-objects`, to follow the new R12: `1f941` (hoop should follow the head's front edge, `media.py`), `1f526` (grip lines, `light.py`), `1f52d` (gold rings, slight curve, `tools.py`).
- Propose in the next spec review: §06 category table still says "Crisp Wet Glaze" for food, against the matte rule; stale `scripts/lint-svg.ts` and old `src/` paths in §15.5, §27, §28.

## Decisions

- 2026-12-25: `git status` was clean, so work goes on `main`.
- 2026-12-25: setup done. Both agents start with the right model, and `restart_self` is available.

## Next steps

1. When the d02 artists finish: `sheet` of each worktree at 300px, doubtful ones at 460px, copies in `.svg-loop/rv/` of the main checkout (reading images inside a worktree also loads its AGENTS.md). Send faults back with `subagent_resume` on the child run id.
2. Merge the approved lanes into `../worktrees/sillymoji-d02-int`, apply good shared requests, one `spec-reviewer` on all proposals.
3. Checks (also world, preview and extended regen), squash with `git reset --soft main` into one artwork and one spec commit, `--ff-only`, clean up, report, directory 3.
