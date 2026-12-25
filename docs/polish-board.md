Status: running

# Polish board

The orchestrator's memory for `docs/polish-prompt.md`. Read this first after a summary or restart, then compare with
`git worktree list` and `subagent_status`.

Working branch: `main` (the checkout was clean at the start, 698a006a).

## Now

- Directory 1, step 5/6. Reviewed all lanes: B, D, E approved. Sent back: A `1f9c1` (tangled grooves), `1f36d` (rim crescents), run `5bee95a5`; C `1f356` (blank meat), run `cac5a08a`. Everything else in A and C is approved.
- Integration worktree `../worktrees/sillymoji-d01-int`, branch `polish/d01-int`: B, D, E merged, plus the approved `leaf2()` and `plate()` fixes in `food/kit.py` (committed, looked at). Still to merge: A and C, then regen the directory because of `kit.py`.
- `spec-reviewer` launched for d01 (label `d01-spec`), input `../worktrees/notes/d01-spec/proposals.md`.

## Directories

| # | Directory | Designs | State |
|--:|:--|--:|:--|
| 1 | `regular/05-food-drink` | 132 | in progress |
| 2 | `regular/06-travel-places` | 221 | todo |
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

Directory 1, one workflow run `78ef7966-9501-40f3-a490-7b986c59b6fb` with five children, labels `d01-A` to `d01-E`, base 698a006a+board commit.
Worktrees `../worktrees/sillymoji-d01-<L>`, branches `polish/d01-<L>`, notes and briefs `../worktrees/notes/d01-<L>/`.
A fruit+sweet (34), B veg+ware (27), C bake+asian (30), D meal (21), E drink (20).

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

None yet.

## Revisit list

None yet.

## Decisions

- 2026-12-25: `git status` was clean, so work goes on `main`.
- 2026-12-25: setup done. Both agents start with the right model, and `restart_self` is available.

## Next steps

1. When the d01 artists finish: review `sheet` of each worktree at 300px, send faults back, then merge in an integration worktree.
2. Spec proposals of d01 to one `spec-reviewer`.
3. Checks, commit, fast-forward `main`, clean up, report, directory 2.
