Status: running

# Polish board

The orchestrator's memory for `docs/polish-prompt.md`. Read this first after a summary or restart, then compare with
`git worktree list` and `subagent_status`.

Working branch since directory 21: **`polish/main`**, checked out in the main checkout. At 19:24 on 25 December someone rebuilt `assets/showcase-{light,dark}.png` there by hand (no agent did);
they are uncommitted and must not be touched, committed or reset. `main` stays at 405e6a6e. At the very end, bring `main` up to `polish/main` only if the checkout is clean by then; otherwise say so in the report.
My tools and briefs use `polish/main` as the base (`review.py --base polish/main`). `land.sh` ignores exactly those two files. The state before the job is 698a006a.

## Now

- Directories 1 to 23, the letter scale fix, the centring fix (6fb0f051) and the owner's new eyes (c6ee2c25) are done and on `polish/main`. `docs/polish-report.md` has their sections.
- Running: the owner's requests 2 (contest `dist`: A to D finished and look good, E runs, d782999e-9a0d-4422-a8a0-6b427c4291f0) and 3 (study `prop-A` to `-C`).

## Directories

| # | Directory | Designs | State |
|--:|:--|--:|:--|
| 1 | `regular/05-food-drink` | 132 | done |
| 2 | `regular/06-travel-places` | 221 | done |
| 3 | `regular/07-activities` | 85 | done |
| 4 | `regular/08-objects` | 268 | done |
| 5 | `regular/09-symbols` | 224 | done |
| 6 | `regular/10-flags` | 270 | done |
| 7 | `regular/03-components` | 9 | done |
| 8 | `regular/01-smileys-emotion` | 172 | done |
| 9 | `regular/04-animals-nature` | 161 | done |
| 10 | `regular/02-people-body` | 390 | done |
| 11 | `preview/02-people-body` | 1 | done |
| 12 | `preview/04-animals-nature` | 2 | done |
| 13 | `preview/05-food-drink` | 1 | done |
| 14 | `preview/06-travel-places` | 1 | done |
| 15 | `extended/01-smileys-emotion` | 13 | done |
| 16 | `extended/02-people-body` | 29 | done |
| 17 | `extended/04-animals-nature` | 9 | done |
| 18 | `extended/05-food-drink` | 1 | done |
| 19 | `extended/06-travel-places` | 30 | done |
| 20 | `extended/07-activities` | 399 | done |
| 21 | `extended/08-objects` | 338 | done |
| 22 | `extended/09-symbols` | 4,785 | done |
| 23 | `extended/10-flags` | 1,128 | done |
| 24 | `extended-preview/09-symbols` | 72 | todo |
| 25 | `web-only/10-flags` | 3 | todo |

## Lanes running

dist-D second task, in `sillymoji-dist-D` (holds prop-A and dist-D).

## Tools of mine, outside the repo

- `../worktrees/tools/lanes.py SPEC.json [--check]` checks lane coverage, then makes worktrees, stem files and `brief.md` per lane.
  `../worktrees/tools/d01.py` writes the spec for directory 1; copy it for the next ones. `contest: true` for under 10 designs.
- Launch with the `subagent` tool, `tasks` with `cwd` per worktree; the task text points at the brief.
- `../worktrees/tools/collect.sh ID DIR RUNPREFIX...` prints all reports, shared requests and proposals of a finished directory and copies the review sheets.
- `../worktrees/tools/paste_spec.py REPORT.md`, run in the integration worktree, pastes a reviewer report (Current/New pairs and path tables); check its SKIP lines.
- `../worktrees/tools/land.sh ID DIR "feat msg" "docs msg"` squashes the integration branch, checks regen, fast-forwards `main` and cleans up. Edit CHANGELOG and docs in the integration worktree and commit first.
- `../worktrees/tools/flagtri2.sh WORKTREE BASE OUT` shows reference, base and current for changed regular flags.
- `../worktrees/tools/ba.sh OUT FILES...` makes before (HEAD)/after pairs of uncommitted SVGs at 300px; `ba_small.sh` at 130px, `ba_dark.sh` on dark. Write sheets in one step and read them in the next.
- `../worktrees/tools/count.py DIR` in an integration worktree counts changed SVGs and those that look different; use its number in the
  CHANGELOG, the commit title and the report.
- `../worktrees/tools/leak.py DIR` lists soft paint outside the silhouette (leaked shadows). Needs numpy; run it with the system Python.
- `../worktrees/tools/spec_task.txt` is the standing part of every `spec-reviewer` task; put the directory, the path of `proposals.md`, the overlaps
  and what a follow-up artist is already doing in front of it.
- `../worktrees/tools/merge.sh ID` makes the integration worktree and the spec copy; `drawn.sh ID DIR [SIZE]` makes before/after sheets of only the designs whose drawing changed.
- "Needs attention" and "running 30 min" notices often arrive long after the run has ended: check the status once, then ignore them.
- `../worktrees/tools/board.py done N start N now '..' lanes '..'` edits this board. A `subagent_steer` follow-up gets lost easily; resume the agent after it ends instead.
- Notices from the harness ("needs attention", "running 30 min", "completed") are automated and usually late. After a `subagent_wait` ends, read the report file in a later step than the wait.
- For large series, compact sheets (`--size 200`) of all changed designs per lane are enough, plus `light.png`/`dark.png` of `collect.sh` for small sizes.
- `lanes.py` reads the lessons below, so rerun `dNN.py` right before `lanes.py dNN.json`. Launch agents only after the worktree exists, never
  in the same step (the agent files are found in the worktree's `.pi/agents`).
- Reports of agents: `~/.pi/agent/sessions/--home-julia-Work-PinalTech-Sillymoji--/subagent-artifacts/<run id>*_output.md`.
- The extended and symbols generators need `.venv/bin/python`. The extended generator takes about 30 seconds, the people generator many minutes.
- Contests: `pick.py ID FILE STEM=LANE ...` builds the integration worktree from the winning functions; `contest.sh ID DIR [SIZE]` puts base and all five versions side by side; `drop.sh ID` cleans up after a contest.
- `../worktrees/tools/center.py [BASE]` measures how far changed SVGs move and how well they are centred.
- Launch text that works: "Polish lane L of DIR. Your full brief is in <notes>/dNN-L/brief.md: read it first and carry it out completely, following
  your agent instructions. Work only inside your own worktree (your working directory) and your notes folder. Work to the end without
  asking questions, commit to your branch, and finish with the report your instructions describe."
- The 64-launch cap counts per run tree (one launch call), so it doesn't limit the job.

## Lessons for later briefs

- Scattered marks (freckles, crumbs, grains): plain random placement clumps. Space them (`scatter()` in `food/bake.py`), keep them whole and off edges, hems and holes.
- Replacing a floating mark is better than deleting it if the surface would end up blanker than its neighbours.
- Grooves and strands: two or three faint ones per part. More reads as hair.
- Marks around a tube or can run edge to edge and curve like its visible end.
- A stacked solid is one wall shape under one top shape. Two shifted copies leave kinks at the ends.
- Clip stripes, seams and window bars to their part so they run edge to edge. A pill or round cap that stops short, or sticks out, reads as a sticker.
- A traced font outline is often uneven: equal parts must match within 1.5px when turned (§27.2). Draw one and turn it; check the code chart first.
- Look for a sibling's treatment before inventing one (roof tiles, window bars, door seams): one construction per kind of thing across the whole directory.
- Rims on dark objects: narrow and quiet. The default `dark_rim()` is too wide for anything under 80px and glows on white.
- Two dots over a bar, or a seam under two lamps, read as a face. Check every new dot and line against what is already there.
- Details that failed: paper fringe as ticks (reads as stitches), a net as separate squares, a full second pass of lines on a small handle. Repeated ticks in a row nearly always read as stitches or thorns.
- `DARK_RIM` in `objlib.py` takes `(opacity, (dx, dy))` for a narrow object; ask for an entry in shared.md.
- Letters and digits stay as they are: their size is fixed in the symbols directory.
- Shadows and blushes are clipped to the surface they fall on: a blur that leaks onto the background is invisible to lint. Scan for soft paint outside the silhouette (`python3 /home/julia/Work/PinalTech/worktrees/tools/leak.py DIR` does it).
- A contact shadow is a dark shade of the surface's own colour (Shader 4), never orange on violet, red, white or brown.
- A cool rim belongs on the dark part only, never over gold, red, white or pink parts of the same subject, and not on parts under about 8px.
- A stalk, antenna, tuft or tail starts behind the body it grows from; rings and bands on it run edge to edge.
- Two level dots over a round thing read as a face (`1fa7f`): move them to one side, or off.
- A contact shadow is never lighter than its surface: a white part on a dark one gets `shadow=` in `P()`/`L()` with the `deep` of the surface (§12.8).
- A trim, hem or sole along an outline fills the outline itself, and the part under it ends short (§12.10); insetting the trim leaves a dark hairline.
- `leak.py` over a large directory times out: copy only your changed SVGs to a temporary folder and scan that.
- A coloured part on white paper takes `shadow=PAPER_SHADE` (`objlib.py`), or its shadow is an orange smudge.
- Many descriptions were stale: compare every `@sym` text with the drawing.

## Accepted spec edits

- d01: R8 (fine specks evenly spread, minimum distance), R12 (marks on a tube curve like its visible end), §25.2 (upright wall is one shape; a box is one silhouette), §06/§25.3 pickle, §25/§25.1/§26 file names, tamale row. All were EDIT verdicts.
- d02: R22 (seams end at an edge or another seam, clipped), R17 (no window crosses on mosque, synagogue, temple, shrine), §20.4 (full-length livery stripes; roof signs before the body), §20.1 (scenic cards), §20 (`dark_rim` offset on small parts), §12.10 (no dark fringe around a light part), §06 row 05, about 60 stale paths. Rejected: lamps clear of stripes, spokes, building surfaces recipe, mountains recipe.
- d03: R12 (tape and grips on a stick), R22 (balls), §12.9 (crossing translucent strokes share one path), §12.10 (trims and caps are not exempt), §20.4 (paired X marks), §20.1 (`clip=` follows `g.xf`). Rejected: bows, rim formula, marks in rings, repainted strands.
- d04: R22 (clothes, bags, hems), R12 (labels, book bands), R13 (level liquid), §20 (rims off light parts, under a third of a part), R8/§20.1/§21.1 shortened. Rejected: back panels, binder rings, drum hoops, horn rims, wood grain, eyeball holes, hem on light parts.
- d05: R7 (signs of one set match), R18 (clear gap beside a flat slash), R21 (1.5px on badges), §12.10 (both directions, new heading), §19.1, §19.2, §06.9, §23 row shortened.
- d06: §13.1 (white over 30px of the outline is the pearl base), §13.3 rules 1 to 4 and 8 (fractions of height and width, spokes, star points and turns, crests never swapped and 0.5px clear of their stripe, identical flags share one function).
- eyes: §5.2 (eyes with whites), §4.3, §14.1, §14.3, §06, R3. Rejected: rims, iris percentages, warm tooth ramp.
- d23 (a7dc0c83): §13.1 (`ONE_PIECE`), §13.4 (rectangles), §27.2 (names of colours, whole fields, faceted curves), long list of regions cut. Rejected: thresholds.
- d22: §27.2 (weight words, separate parts, `50px` on discs, one ramp for turned pairs, no solid outlines, clipped cells, runes), two cuts. Rejected: size table, rings on discs, sprite accents, partner series, dark tiles.
- d21: §12.8 (`storm` deep under red and orange parts on paper, `PAPER_SHADE`), §20 (rim 50%), §27.2 (colour of notation, crossing bars, length of rests). Rejected: recipes for notes, pages.
- d20: §25.2 (walls of tiles), §27.2 (chess hem, sprite eyes). Rejected: card recipe, domino numbers, hem on every part.
- d19: §27.2 (equal parts of a traced sign match within 1.5px). Rejected: ban on tracing, painted highlights.
- d18: §12.8 (a pale part on a dark and a white surface). Rejected: steam colour on dark tiles.
- d17: R12 (straps, glasses arms), §27.2 shortened. Rejected: costume rule, `fill(d, r)` note, shorter whiskers.
- d16: §15.2 (gloves: inner rim), §27.2 hands, §14.2 shortened. Rejected: stick figures, one outline per pose.
- d15: §14.4 (extended hearts), §27.2 (soft bubble hems, two lines deleted). Rejected: tail recipe, rim limit for `1f571`.
- d14: Shader 6 wording. Rejected: a rule for loose stones.
- d13: §25.2 shortened. Rejected: glass edge past the liquid line.
- d12: §12.8 (a contact shadow is never lighter than its surface; `shadow=` in `objlib.P()`), two shortenings.
- d10: §12.10 (a trim fills the outline), §15.6 (garment parts along the outline, kiss), §15.7 (busts too, hips against the hem), R15 (skin), §15.5 rule 14 shade values, §15 shortened. Rejected: recipes for soles and shirts, thumb shadow, heart shadow.
- d09: §22.2 (cool rim only on dark parts, swan), §12.8 (`sh=True` on parts that receive shadows), §21.1 and R22 shortened. Rejected: eye-size range for faces, rings on horns, petal creases, belly recipes in §12.10.
- d08: §5.4b (sweat roots), §12.8 (blushes and shadows clipped), §12.7 (opaque cloud hem), §07 (anchor halos locked), Shader 4 (shadow in the surface's own colour), Shader 5 shortened, §14.4 anger symbol and fight cloud. Rejected: translucent shade in §12.10, monkey hands, cracked hearts.
- d07: §4.5 dark hair row and column title, §21.2 cropped subjects shortened. Rejected: curl and strand rules.

## Revisit list

- Text only, in the final round after all directories: about 6,200 descriptions of the world, extended and preview sets say the name twice ("Sillymoji bridge at night: bridge at night: a deep ...").
  Fix it in `make()` of `scripts/world/reg.py:47` and `scripts/symbols/reg.py:30`: leave the name out when `look` already starts with it. Commit it apart from artwork.
- d01, low priority: `1f366`, `1f348`, `1f95c` (crossing translucent strokes add up, §12.9), `1f330` (brown under the pale base, §12.10).
- Glowing shadows of pale parts (§12.8, d12): give the part `shadow=` with the `deep` of the surface: `1f69d` (`rock`), `1f961` (`redware`), `1fa72` (`red`), `1f969` (`steakside`), `1f9e8` (`red`),
  `1f371` (`nori`), `1f373` (`slate`), `1f3ae` (`slate`), `1f4ec` (plum opening, `mailbox()`), `1fa98` (brown), `1f39a` (fader cap), `1f45a` (`purple`, not the placket), `1f68f` (`blue`).
- Low priority: `1f3c2 1f3ca 26f7` (all tones): the goggle strap ends in round caps at the hat, `beanie(goggles=True)` in `sports_lane_B.py` (R12).
- `1f9ea`: the green liquid runs to the silhouette, so no glass shows below the surface (R20). Inset it like `2697`.
- `1f371`: the dark interior sticks out above the red box (step at both upper corners); one outline for the box (§25.2, `food/asian.py:36`).
- d23, low priority: light blue drawn as cobalt on `pecal idsn ark` (`_snap()` in `gen_subdiv.py`).
- d22, low priority: `2717 2718` have ragged brush ends beside the smooth `2713 2714`; `236f` bars stand 1.5px off the frame (check the chart: join or 3px apart).
- d02, low priority: `1f30d` (blue outside the land at the right edge, §12.10).

## For later directories

- Glowing shadows of pale parts (§12.8), use `shadow=`: all done.
- d23 `extended/10-flags`: the white-field base is fixed (`light_edges()` in `gen_subdiv.py`, 137 flags, on `polish/main`; count them in the report and the CHANGELOG line). Check emblem clearance, star points and turns against the Commons sources in `scripts/flags/commons_src/`.
- §12.10 fringes: flags, preview and extended are not scanned yet.

## Decisions

- d06: Peru keeps its state arms (Noto shows the plain civil flag) and Oman its 1/4 hoist band (a 2026 decree may widen it to 1/3; Commons disagrees). Both go in the report as doubtful.
- d06: Caribbean Netherlands (`1f1e7-1f1f6`) stays the Dutch flag, its official one, although Noto shows Bonaire's.
- d05: `26bd` keeps the pale edge around its dark rim patches; it holds the outline on dark.
- 2026-12-25: `git status` was clean, so work goes on `main`.
- 2026-12-25: setup done. Both agents start with the right model, and `restart_self` is available.

- For every directory: a lane's "faults noticed but not fixed" are read and either fixed in the follow-up, put on the revisit list or left with a reason.
- Contest directories (under 10 designs): all five artists draw everything, the best version per design is taken whole.
- d08: the anchors `1f600 1f979 1faeb 1f97a` keep their wider eye halo; the reviewer's text records it as locked.

## Owner request, 25 December: eyes with whites

**Done**: c6ee2c25 and fe7416f6 on `polish/main`, section in the report, sheet `.svg-loop/polish/eyes-before-after.png`. Mention it at the top of the final report.

## Owner request 2, 25 December: redraw `1faea` (distorted face)

The owner forwarded a critique: eyes should bulge symmetrically and look up, the warp should be a fisheye and not a melted blob, the mouth says queasy instead of shock; ink and gloss "drift". (The image it names doesn't exist, the owner says.)
Checked against Emojipedia and the file: points 1 to 3 hold, and §06 of the spec orders the mismatch, so it changes too; point 4 doesn't (ink is `#3B1A2E`, both eyes have hero lens and dots).
Decision: entry **D** (branch `polish/dist-D`, run 5fe0fc37-4b9a-4bba-ad9a-b9db7efa0bba): the round "o" and the smaller irises say shock, the bent whites show the lens, distinct from `1f644 1f633` at 16px. B, C, E look sad (frown), A has a chin like a strawberry.
Still to do on D, after the study: brows further from the edge (they are about 2px from it) and in the brow weight of the study, mouth about 3 to 4px higher, then spec-reviewer (§06 line, §5.2 bent white), own commits, section in the report, before/after sheet in `.svg-loop/polish/`.
Contest `dist` (`../worktrees/tools/dist.py`): worktrees `sillymoji-dist-A` to `-E`, A to D launched at 23:40 (run 7bf014d6-72c5-47a8-97bb-5dbd32d13fd5), E as soon as d23-F has ended. Then the same steps as for the eyes: pick, one more loop, spec-reviewer (§06), own commits, own section in the report.

## Owner request 3, 25 December: proportions of all hero faces (a study first)

Word for word: "Consider if these should be part of new spec and have artists see if this can be considered or why not (with 16px etc) with: eyebrows should be half as thick as the mouth line, the facial features are too outwards, they should be a little
more condensed towards the center of the face, this would basically make a invisible border for the outest most point a pixel of a facial feature, like the corner of an eyebrow, can be from the yellow edge of a face; move the mouths higher, blush inner on the horizontal, eyebrows and eyes lower together"
Added later: "the face feedback was given mostly about the faces with whites in the eyes, i am not sure whether it is to be applied to other faces. They also mentioned: 'monster face is pretty good tho'".
**Scope:** target `1f631 1f633 1f92a 1f644 1f640` (and `1faea` after its contest). `1f479` (ogre) is good: byte-identical. All other hero faces only if the study shows that they get better or that the five would look foreign without it.
It is a question with a yes/no per point, so: (1) measure today's faces, (2) a study by artists on a sample of faces with variants per point and at 128/48/24/16px on both themes, (3) spec-reviewer, (4) decide per point with the reason,
(5) if yes: apply it to the target faces, normal review; to others only as said under Scope; spec §05, §14; own section in the report that answers every point, also the ones not done and why.
Measured (`../worktrees/tools/faceprop.py`, `../worktrees/notes/faceprop-today.txt`): distance to the edge of the sphere, median of 112 faces: brows 8.8px (some touch it), eyes 23, mouths 17.
**Decision (three studies agree):** entry **A** (`polish/prop-A`) for the five faces: brows 2/3 of the mouth line (4.7px; half falls under 3:1 contrast at 16px), border 8px, 2 to 3px condensing, closed mouths 2 to 4px up, open ones 1.5 to 2, `1f92a` 0, eyes 2 to 3px down, blush 5px in.
Other faces: no (angry ones lose their anger, grins run into the eyes, brows would weigh the same as closed eyes). Open for the owner, not done: the 8px border at full brow weight for raised and cocked brows (`1f632 1f928 1f925 1f913 1f60f ...`, 15 faces under 6px), pictures `../worktrees/notes/prop-C/q7-border-only.png`.
prop-A is merged into `sillymoji-dist-D`; the artist of dist-D (resumed) brings `1faea` to the same rules. Next: review, `spec-reviewer` for the proposals of prop-A and dist-D (§5.1, §5.3, new §5.6 or §5.2, §06), land both as own commits, report, before/after sheet.
Brief of the study: `../worktrees/tools/prop_brief.md` (replace `@L@`), three artists (`prop-A` to `-C`), each alone, worktrees from `polish/main` AFTER `1faea` has landed.
This lifts "second look only", the locked feature layout and the anchor faces for this subject. Starts after the `dist` contest and d23-F (five artists at a time).

## Next steps

1. Owner requests 2 and 3 above (contest `dist`, study `prop`).
2. Directory 24 (`d24.py`, `lanes.py d24.json`) as soon as five artist slots are free.
3. Directories 24 and 25 are cut: `python3 ../worktrees/tools/d24.py` writes both (25 is a contest).

If `/tmp/o7.txt`, `o8.txt` or `o9.txt` are gone or generator lines moved, delete them: the scripts rebuild them with `extmap.py`. If `lanes.py` reports missing designs, line numbers in `d20.py` moved.

The routine that works, per directory (NN):
1. Review: `sheet` of each worktree at 300px, doubtful ones at 460px, copies in `.svg-loop/rv/` of the main checkout (reading images inside a worktree also loads its AGENTS.md). Read reports, `shared.md` and `spec-proposals.md`.
2. Merge all lanes into `../worktrees/sillymoji-dNN-int`, then one fresh `emoji-artist` there fixes the combined fault list and unifies treatments across lanes. At the same time one `spec-reviewer` in a detached copy `sillymoji-dNN-spec` judges all proposals, concatenated in `notes/dNN-spec/proposals.md`.
3. `paste_spec.py`, resume the follow-up artist for artwork that new rules call for, `count.py`, CHANGELOG, `land.sh`, report, board, next directory. Cut the next lanes while agents run.

After directory 25: section 4 of the prompt (revisit round, whole-set look, `check:generated` with `.venv/bin` first in PATH, fonts, parity, showcase, top of the
report, before/after sheets in `.svg-loop/polish/`, clean-up, `Status: done`). The state before the whole job is commit 698a006a.
