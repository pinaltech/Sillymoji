Status: running

# Polish board

The orchestrator's memory for `docs/polish-prompt.md`. Read this first after a summary or restart, then compare with
`git worktree list` and `subagent_status`.

Working branch since directory 21: **`polish/main`**, checked out in the main checkout. At 19:24 on 25 December someone rebuilt `assets/showcase-{light,dark}.png` there by hand (no agent did);
they are uncommitted and must not be touched, committed or reset. `main` stays at 405e6a6e. At the very end, bring `main` up to `polish/main` only if the checkout is clean by then; otherwise say so in the report.
My tools and briefs use `polish/main` as the base (`review.py --base polish/main`). `land.sh` ignores exactly those two files. The state before the job is 698a006a.

## Now

Owner request 5, 26 December, 05:10, word for word: "Fix the limitations as possible with weak emojis. You may use as many agents as possible, ideally all opus 5-6 medium reasoning, like previously."
Then, 05:37: **"Half the subagents please". At most FOUR agents at a time, critics included.** (Opus 5.6, medium, the two agent files in `.pi/agents`.) The owner is around now and then: answer in a sentence, carry on, don't wait.

The first job is finished (top of the report). `main` stays at 405e6a6e because of the owner's two uncommitted showcase files in this checkout (never touch them). `polish/main` holds everything landed so far, `polish/showcase` is one commit ahead of an older `polish/main`.

**State of request 5.** Everything redrawn is merged in the worktree `../worktrees/sillymoji-wk-int` (branch `polish/wk-int`, clean): 433 of 8,744 designs differ from f154c389 (the state before this request). NOT yet landed on `polish/main`.
- Lanes in it: GC (five faces with glasses, monocle, star eyes, lying nose), HB (ten faces with hands: paler hands, amber shade), S (small repairs, freckles out, instruments, 324 descriptions), F (font converter: smooth blurs, real fades, `scripts/font/blur.py`), Y (symbols and smileys, 37), O (objects, 47), T (travel, 62), A (animals, 22), G (food and activities, 37), L (flags, 21), N (siblings, 9), X (extended signs and regional flags, 61), P (people, 97 untoned). I looked at all of them.
- How it went: twelve cold critics named about 110 weak designs (`notes/wc-01` to `wc-12/answer.md`), artists redrew them, three more critics looked at the results: `wc-21` 121 of 132 fine, `wc-22` 128 of 142 fine, `wc-23` (people) 73 of 106 fine.
- The spec is done: 60 edits from `wk-spec` (run 1542d46d, verdicts in its output file) are pasted and committed in `wk-int` (spec 200 words shorter, rubric R8 and R18, AGENTS.md).
- An early font build of `wk-int` passed parity: mean 0.21, max 1.48 (`1f96e`, its ring is repaired since, so expect about 0.6). Before this request the maximum was 2.33. Extended font 58,749 of 65,535 glyphs, 12.1 MB.

**Next steps**
1. `wr-R` has ENDED (run 74e99c8d, report in the usual place, brief `notes/wr-R/brief.md`): critics' lists wc-21 and wc-22 (above all `1f38a` confetti ball, `1fad2` olives, `1f97b` sari, `1f38c` flags), `1f6a3` flat water, `1f9d8` toes, `1f90f` crab claw, descriptions "person with white hair". Look at it (`drawn2.sh` compares with `polish/main`; for the change since `wk-int` replace `polish/main` by `polish/wk-int` in a copy), then `../worktrees/tools/take.sh wr-R`.
2. `wr-Q` runs (1f6de85f-003c-41b0-886f-c0c66a5482b0, brief `notes/wr-Q/brief.md`): the points of wc-23 on people. Look at it, also `1f3ff` on dark, then `take.sh wr-Q`. Same files as R (`sports_lane_B.py`, `hands.py`): on conflicts read both sides, `resolve.py --dry` first; `resolve.py` always takes the lane's side, `done.sh wr-Q` removes the lane afterwards.
3. In `wk-int`: `git merge polish/main` (only the board differs), regenerate everything once (the seven generators of `scripts/tools/check-generated.sh`), `review.py --base polish/main --dir DIR lint` for each directory touched, total with `python3 ../tools/total.py f154c389`.
4. CHANGELOG under `## [Unreleased]`: a few lines under Emoji, Extended set, Fonts; correct older lines that are no longer true (freckles on fruit, "Real hands on the faces", bento and the like stay).
5. Land on `polish/main`: squash into about four commits: `feat(emoji): redraw N weak designs`, `fix(a11y)` for descriptions if it separates easily, `feat(fonts): smooth blurs and real fades in COLRv1`, `docs(spec): ...`; then `git merge --ff-only` in the main checkout (the pattern is in `land.sh`), commit messages like the earlier ones.
6. Final checks in a separate worktree with links to `node_modules` and `.venv`: `PATH="$PWD/.venv/bin:$PATH" bun run check:generated`; in the main checkout or `wk-int` fonts with the cache (`wk-int/.build/cache` is the newest; copy it), `bun run build:fonts`, `bun run qa:parity`, `bun run build:fonts -- --with-preview` (all fonts have to end in the `dist/` of the main checkout). Measure §29.4 again if the numbers changed. Look at a dozen redrawn glyphs with `fontview.py`. Showcase: `bun run build:showcase` in that worktree, commit it alone on a branch `polish/showcase` (delete the old one) on top of `polish/main`.
7. Report: a section "Your request: the weak emojis" near the top of `docs/polish-report.md` (how, numbers per directory from `total.py f154c389`, the best changes, what was tried and dropped, what is still weak, commits to revert), update the table and total at the top (`total.py` against 698a006a), "Unfinished or uncertain" (hands at 16px, `1f913 1f978`, blurs in the font, `231b 23f3 1f48d`, the 350 descriptions are SOLVED: take them out), "Decisions you may want to undo" (freckles are out; new: the owner's faces now have paler hands, `1f929` red stars, `2714` violet, `1f9e8` one cracker, `1f0cf` jester). New sheets in `.svg-loop/polish/`: `weak-emojis-1.png` and following, before (f154c389) and now, best 60 and most doubtful 20 (`sheet698.sh` shows how; replace the base).
8. Clean up worktrees (`sillymoji-wk-*`, `wr-*`), branches, `../worktrees/font-cache`; `Status: done`; the last answer to the owner: short, with the two commands from the top of the report (they still hold).

**Still weak, for the report:** from the lanes: `1f927 1fae1` hands weakest at 16px, `1f978` busy, `1f38c` pale on white at 16px, arms of Andorra, Moldova, Montserrat only a patch at 16px, `1f51e` digits at 16px, `1f10f`, `1f5bf` dim on dark, `1f64d` and `1f64e` alike at 16px, `idnt idsu ngke` keep a few crumbs of lettering. Kept on purpose although a critic named them: `1f48b`, `1f4a8`, `1f37e`, `1f945`, `1f4ec`.

**Tools for this request** (in `../worktrees/tools/`): `.venv/bin/python small.py OUT --px 16 --zoom 6 --base REF STEM ...` (true small sizes, before and after), `fontview.py FONT OUT STEM ...` (font left, master right), `drawn2.sh WORKTREE NAME SIZE COLS` (review sheets into `.svg-loop/rv/`), `take.sh`, `resolve.py`, `done.sh`, `total.py REF`. Images and new worktrees are visible to the read tool and to agent launches only one step later. `subagent_wait` directly after a launch may answer "nothing active": call it again. Load of 50 to 150 comes from other projects of the owner: long timeouts. Notices about "needs attention" or "running 30 min" are mostly late: ignore them for runs that have ended.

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
| 24 | `extended-preview/09-symbols` | 72 | done |
| 25 | `web-only/10-flags` | 3 | done |

## Lanes running

None.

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
- `subagent_wait` right after a launch sometimes answers "no active runs": call it again with the run id. Images written in one step are often visible only a second later: read them in the next step.
- `../worktrees/tools/faceprop.py [STEM ...]` measures how close brows, eyes and mouth come to the edge of the face.
- The 64-launch cap counts per run tree (one launch call), so it doesn't limit the job.

- 26 December, 02:45: load average 240 from other projects of the owner (Rust builds, Blender, voice recording). Not ours, leave them. Commands take several times longer: raise timeouts.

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
- Passing every measurement doesn't make a drawing right: look at it at 900px as a stranger would, before small sizes and numbers.
- Many descriptions were stale: compare every `@sym` text with the drawing.

## Accepted spec edits

- d01: R8 (fine specks evenly spread, minimum distance), R12 (marks on a tube curve like its visible end), §25.2 (upright wall is one shape; a box is one silhouette), §06/§25.3 pickle, §25/§25.1/§26 file names, tamale row. All were EDIT verdicts.
- d02: R22 (seams end at an edge or another seam, clipped), R17 (no window crosses on mosque, synagogue, temple, shrine), §20.4 (full-length livery stripes; roof signs before the body), §20.1 (scenic cards), §20 (`dark_rim` offset on small parts), §12.10 (no dark fringe around a light part), §06 row 05, about 60 stale paths. Rejected: lamps clear of stripes, spokes, building surfaces recipe, mountains recipe.
- d03: R12 (tape and grips on a stick), R22 (balls), §12.9 (crossing translucent strokes share one path), §12.10 (trims and caps are not exempt), §20.4 (paired X marks), §20.1 (`clip=` follows `g.xf`). Rejected: bows, rim formula, marks in rings, repainted strands.
- d04: R22 (clothes, bags, hems), R12 (labels, book bands), R13 (level liquid), §20 (rims off light parts, under a third of a part), R8/§20.1/§21.1 shortened. Rejected: back panels, binder rings, drum hoops, horn rims, wood grain, eyeball holes, hem on light parts.
- d05: R7 (signs of one set match), R18 (clear gap beside a flat slash), R21 (1.5px on badges), §12.10 (both directions, new heading), §19.1, §19.2, §06.9, §23 row shortened.
- d06: §13.1 (white over 30px of the outline is the pearl base), §13.3 rules 1 to 4 and 8 (fractions of height and width, spokes, star points and turns, crests never swapped and 0.5px clear of their stripe, identical flags share one function).
- eyes: §5.2 (eyes with whites), §4.3, §14.1, §14.3, §06, R3. Rejected: rims, iris percentages, warm tooth ramp.
- d24: §27.2 (contrast of one-colour signs), shorter wave list. Rejected: grid recipes.
- faces: §5.2 (layout with white eyes), §5.1, §5.3, §02, §06 (distorted face), R3. Rejected: border for all brows, own section 5.6.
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

Worked through in the revisit round. Nothing open.

- Whole-set look, 26 December (sheets by `../worktrees/tools/look.sh DIR OUT` in `.svg-loop/look/`): all directories except the smileys looked at (samples of the extended symbols and flags), nothing stands out as over-detailed. One find: `1f38c` has no poles on purpose (§13.4), but its description says "with soft wave shading and periwinkle hem" twice.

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

## Owner requests 2 and 3, 25 December: distorted face, proportions

**Done**: 607e5186 and f6b88d5d on `polish/main`, sections in the report, sheets in `.svg-loop/polish/`. Left open for the owner on purpose: the 8px border for raised brows on about 15 other faces. Mention all three requests at the top of the final report.
The `Layout` class in `lib_lane_A.py` holds the values. `1f479` keeps its proportions. Don't apply the rules to other faces.

## Owner request 4, 26 December: another loop on the edited faces, and port what works

Word for word: "Please do a feedback loop on the edited faces, there's huge obvious mistakes, and also, could some of the changes be ported over to the face emojis? Considering everything".
The owner is around now and then and writes into the chat: answer in one sentence, carry on, never wait for them. Keep the earlier wishes in mind (requests 1 to 3 above; "monster face is pretty good tho" is `1f479`).

- Two cold critics answered: `../worktrees/notes/crit-1/answer.md` (the six faces with white eyes) and `crit-2/answer.md` (all others). Both were right; I had approved the faces at 300px and missed the faults. **Judge faces at 900px first, then small.**
- Decided: brows 4.7px over white eyes, 5.6px over dark eyes, 7px for anger; nothing closer than 8px to the edge of the face; grins and faces without brows stay; `1f924` loses its brows; new cat ears and whiskers; one new hand module `scripts/smileys/hands.py`.
- `polish/faces-P` (brows, cats, 49 faces) and `polish/faces-R` (23 repairs, new hands, 29 faces) are approved and merged in `../worktrees/sillymoji-faces-int` (branch `polish/faces-int`, merge 99cb7927, 74 faces, regen clean).
- Contest over the six (`sillymoji-faces-A/-B/-C`) judged: `1f631` B, `1f633` C (mouth not wavy), `1f92a` A with its tongue for `1f61b 1f61c 1f61d 1f60b 1f975`, `1f644` B, `1f640` C on the new cat head, `1faea` C's features on a convex head; `1f479` only the smooth shade in the whites.
- Running: `faces-int` (ca851d02-dd1f-46da-be00-7c17bc6e8720), brief `../worktrees/notes/faces-int/brief.md`: brings the six over, repairs my list (`1fae0` fold like a scratch, `1f925` nose root, floating tongues of `1f626` to `1f629`, `1f630 1f625`, `1fae5`, `1f974`, `1f913`), loops over all faces.

When it ends:
1. Look at `six.png` and `all.png` in `../worktrees/notes/faces-int/`, and render the six and every doubtful face yourself at 900px. Ask what a stranger would laugh at. Send faults back with `subagent_resume` (at most twice).
2. A fresh cold critic (`spec-reviewer` agent with a task like `../worktrees/notes/crit-1/task.md`, all changed faces, detached worktree of `polish/faces-int`) BEFORE landing. Fix what it calls OBVIOUS.
3. `spec-reviewer` for `../worktrees/notes/faces-int/spec-proposals.md` (task = own intro + `../worktrees/tools/spec_task.txt`): brow weights and 8px border (§02, §5.1, §5.2, §5.3), tongue, hands, lens and paws (§14.2), distorted face (§06), cats, `1f924`; a border for ALL brows was rejected before only because the scope was six faces: say that this has changed.
4. Paste with `paste_spec.py`, CHANGELOG (merge with the lines on white-eyed faces, the distorted face and the hands under "Emoji"), two commits like 607e5186 and f6b88d5d, regenerate smileys, extended and preview, `git merge --ff-only` into `polish/main`, remove the `faces-*` worktrees and branches.
5. Report: a section "Your request: another look at the faces", with the table of what was ported and what not and why; correct the sections of requests 1 to 3 where they are out of date (the row "The same for all faces: No", "Open for you", the pictures). New sheets in `.svg-loop/polish/`: the six and all changed faces, start of the job (698a006a) against now.

## Next steps

None. The state before the whole job is commit 698a006a.
