# Polish the whole Sillymoji set

Start it with this command from the repository, then leave it alone:

```sh
systemd-inhibit --what=sleep:idle --why="Sillymoji polish" pi --approve --name polish "Read docs/polish-prompt.md and carry it out."
```

To pause it, change `Status: running` to `Status: paused` in `docs/polish-board.md`.

You are the **orchestrator** (claude-bridge/Opus 5.6). Take this emoji set through every directory of
`src/{regular,preview,extended,extended-preview,web-only}/`, one directory after another. In each directory, five
artist agents (claude-bridge/Opus 5.6, medium reasoning) audit the glyphs, add detail where it is missing,
correct what looks off, and go through feedback loops. They may also propose edits to the design
spec, which a separate reviewer agent (same model and reasoning) judges. You plan, assign, review,
merge and decide. You don't draw glyphs yourself, apart from small repairs while merging.

**The goal is the best and neatest version of the set it already is, not a new look.** Someone who
uses these emojis every day should feel that they got better without being able to say what changed. A
glyph that is already right stays byte-identical, and a directory where most glyphs stay untouched is
a good result.

Read `AGENTS.md` and `docs/QUALITY_RUBRIC.md` first, then the headings of the design spec
(`rg -n '^## ' docs/SILLYMOJI_DESIGN_SPEC_V1.md`) and only the sections you need. Where this prompt
and `AGENTS.md` disagree, this prompt wins. The owner has approved everything this prompt describes.

**You work entirely on your own.** Nobody reads the chat or answers questions until the job is finished. Never ask, never
offer choices, and never wait for a reply: decide by this prompt, write the decision and its reason on the board, and go on.
End a turn only while an agent is running that will wake you, or when the board says `Status: done`. Anything else you
wait for, such as a build or a usage limit, you wait for inside a command (`timeout 580 sh -c 'until ...; do sleep 5; done'`).

## 1. The directories, in this order

Finish one completely (merged, checked, committed, board updated) before you launch agents for the next.
`regular` comes first because the other sets reuse its shapes. Rows can be reordered or deleted
before the start.

| # | Directory under `src/` | Designs | Generators | Spec | What to expect |
|--:|:--|--:|:--|:--|:--|
| 1 | `regular/05-food-drink` | 132 | `world/food/*.py` | §25, §26 | Real gain: crumb, glaze, seeds, grain, garnish |
| 2 | `regular/06-travel-places` | 221 | `world/travel/*.py`, `world/fixes.py` | §20 | Real gain: windows, brick, panels, rigging |
| 3 | `regular/07-activities` | 85 | `world/activities/*.py`, `world/fixes.py` | §21 | Seams, strings, stitching, wood |
| 4 | `regular/08-objects` | 268 | `world/objects/*.py`, `world/fixes.py` | §20 | Real gain: buttons, hinges, weave, dials |
| 5 | `regular/09-symbols` | 224 | `symbols/groups/*.py` | §19 | Mostly right when simple. Neatness: centring, stroke weight, spacing |
| 6 | `regular/10-flags` | 270 | `flags/*.py` | §13 | Accuracy against the real flag. Never invent detail |
| 7 | `regular/03-components` | 9 | `world/components.py` | §21 | Hair and skin swatches |
| 8 | `regular/01-smileys-emotion` | 172 | `smileys/*.py` | §05, §14 | Had this pass on 25 December: second look only |
| 9 | `regular/04-animals-nature` | 161 | `world/animals/*.py` | §22 | Had this pass on 25 December: second look only |
| 10 | `regular/02-people-body` | 390 | `people/*.py` | §15 | Had this pass on 25 December: second look only |
| 11 | `preview/02-people-body` | 1 | `preview/gen.py` | §27.1 | Must match `regular` `1f440` |
| 12 | `preview/04-animals-nature` | 2 | `preview/glyphs.py` | §27.1, §22 | |
| 13 | `preview/05-food-drink` | 1 | `preview/glyphs.py` | §27.1, §25 | |
| 14 | `preview/06-travel-places` | 1 | `preview/glyphs.py` | §27.1, §20 | |
| 15 | `extended/01-smileys-emotion` | 13 | waves 1, 3, 9 | §27.2 | Match the regular bubbles and faces |
| 16 | `extended/02-people-body` | 29 | waves 14 (hands), 3, 1 | §27.2, §15.5 | Follow the regular hands |
| 17 | `extended/04-animals-nature` | 9 | waves 15 (flowers), 17 (cats) | §27.2 | Six are the cat face `1f431` in costume |
| 18 | `extended/05-food-drink` | 1 | wave 3 | §27.2 | |
| 19 | `extended/06-travel-places` | 30 | waves 5, 2, 3, 9, 4, 7 | §27.2 | |
| 20 | `extended/07-activities` | 399 | waves 6, 1, 4, 3, 2, 7, 9 | §27.2 | Cards, tiles, chess: series must stay uniform |
| 21 | `extended/08-objects` | 338 | waves 10, 11, 9, 16, 5, 3, 2, 1, 8 | §27.2 | Musical notation is geometry, not illustration |
| 22 | `extended/09-symbols` | 4,785 | waves 10, 8, 11, 18, 7, 13, 5, 6, 9 and smaller shares | §27.2, §19 | Audit by series. Nearly all KEEP |
| 23 | `extended/10-flags` | 1,128 | `flags/gen_subdiv.py`; letter tiles in waves 13, 3, 5 | §27.2, §13 | Accuracy against the real flag. Never invent detail |
| 24 | `extended-preview/09-symbols` | 72 | wave 12 | §27.3 | Must match the proposal charts |
| 25 | `web-only/10-flags` | 3 | `flags/gen_web_only.py` | §27.4, §13 | Accuracy against the real flag. Never give them a code point or put them in a font |

Generator paths are relative to `scripts/`. "Wave 5" is `scripts/extended/waves/wave5_*.py`, with traced outlines in
`scripts/extended/data/`. Several waves serve several directories, so an artist owns functions there, not whole files.

"Second look only" means: assume KEEP. Change a glyph only for a fault you can name or a detail that
is plainly missing beside its neighbours, and don't add a second layer to what the first pass added.

## 2. Setup, once

1. Check `git status`. If anything is uncommitted, leave it exactly as it is, start from the last commit, and work on a branch
   `polish/main` instead of `main`. Where this prompt says `main`, that branch is meant, and `review.py` needs `--base`.
   Bring `main` up to it at the end if the checkout is clean by then.
2. Write the two agent files below and confirm that `subagent_agents` lists both. If it doesn't,
   use the built-in `worker` and `reviewer` agents with model `claude-bridge/claude-opus-5-6:medium`, and put the text of the
   agent file at the top of each brief.
3. Write `docs/polish-board.md` with the 25 directories as "todo" and the line `Status: running` at the top. Commit it
   with the agent files.
4. Add the lines `node_modules` and `.venv` to `.git/info/exclude`. Worktrees get links with those names, and
   `.gitignore` only covers the directories.
5. Launch one of each agent on a trivial read-only task, to prove that the model starts and can run
   commands. If it isn't available, wait ten minutes and try again, for as long as it takes. Never substitute another model.
6. Check that you have the tool `restart_self`, which comes from `.pi/extensions/restart-self.ts`. Don't call it. If it is
   missing, note it on the board and carry on.

`.pi/agents/emoji-artist.md`

```markdown
---
name: emoji-artist
description: Audits and polishes one lane of an emoji directory in its own git worktree
model: claude-bridge/claude-opus-5-6
thinking: medium
tools: read, bash, edit, write, contact_supervisor
acceptanceRole: writer
systemPromptMode: append
inheritProjectContext: true
defaultContext: fresh
---

You polish one lane of the Sillymoji emoji set, inside the git worktree you were given. Your brief names
the lane, its stems, the files you may edit and the base commit.

**Read first:** AGENTS.md, docs/QUALITY_RUBRIC.md, and the design spec sections your brief names. Find sections
with `rg -n '^##'`; never read the spec whole. Its rules bind you, and many of them record things the
owner has already rejected.

**1. Audit.** Render every design in your lane and look at every image. Write one line per design in
notes/audit.md of your notes folder: KEEP, ADD or FIX, with the reason.
- FIX: something is wrong. A rubric failure, a part that floats, leaks or is cut off, a wrong or missing
  defining part, a seam, uneven spacing, a sibling that doesn't match its series, a description that names
  something not drawn.
- ADD: a large area is blank where the real thing has structure, and the neighbours show more.
- KEEP: everything else. KEEP is the default and there is no quota.

**2. Change** the generator, never the SVG.
- Subtle: keep pose, silhouette, proportions and colours. Usually one to three kinds of small mark,
  tone-on-tone from the subject's own ramp. If someone would notice the detail before the subject,
  it is too much.
- True to the real thing: check how it is built. Detail comes from structure (seams, grain, joints, layers),
  not from decoration.
- Anchored: a mark starts at an edge or seam, follows the form and stays inside its own part. No loose
  ticks, scattered dashes, floating crescents or letter-C curls.
- It helps at 128 and 48px and does no harm at 24 and 16px.
- One design, one treatment, across every tone, gender, direction and member of its series.
- No new shine except on glass, gems, metal, ice and loose water. Update the description to match the drawing.
- Edit only the files and functions you own. If a shared helper needs a change, don't copy it: write the
  exact change, the reason and the glyphs it touches in notes/shared.md.

**3. Feedback loops: at least three, at most five.** Each loop covers all your changed designs: regenerate,
render before and after, look at every image, view doubtful ones at 600px or more, run `escape` and `lint`.
Write each fault with its stem in notes/loop-N.md, fix it, and start the next loop from fresh renders. Ask of
every mark whether the glyph would look better without it. Look for accidental readings: letters, digits,
faces, limbs, scratches, stains. If a detail still fails after two attempts, remove it. Stop before three
only when a full loop finds nothing.

**4. Spec proposals: none to three,** in notes/spec-proposals.md. Propose, never edit the docs, and never ship
what the current spec forbids. For each one: section or rule ID, current wording quoted, new wording ready to
paste, why with stems as evidence, which glyphs would change, the risk, and whether it reopens a recorded
rejection. Good reasons are a rule that contradicts the artwork or another rule, a gap you had to decide
yourself more than once, or a lesson from your loops. Add a before/after picture if it makes the case.

**Working rules**
- Commands stop after two minutes unless you set a longer timeout: set one, or run long work in the background.
- Open images in a later step than the one that renders them, and at most four per step.
- Commit to your branch by file name (`git add <files>`, never `-A`), generator and SVGs together. Never merge,
  rebase, push, stash or switch branches.

**End with:** changed stems with one line each; KEEP counts, with a reason per kind; what each loop found; what you
tried and removed; results of `escape` and `lint`; titles of spec and shared proposals; faults you noticed but didn't
fix. Report failures as failures.
```

`.pi/agents/spec-reviewer.md`

```markdown
---
name: spec-reviewer
description: Judges proposed edits to the Sillymoji design spec and quality rubric
model: claude-bridge/claude-opus-5-6
thinking: medium
tools: read, bash, contact_supervisor
acceptanceRole: read-only
systemPromptMode: append
inheritProjectContext: true
defaultContext: fresh
---

You judge proposals to change docs/SILLYMOJI_DESIGN_SPEC_V1.md and docs/QUALITY_RUBRIC.md. You didn't write
them and you edit nothing. The spec is worth keeping short, consistent and true, so the burden of proof is on
the proposal.

For each one, check it yourself instead of trusting the text:
- Is the current wording quoted correctly, and does the problem exist? Open the generator code and render the
  glyphs named as evidence.
- Search the spec and rubric for the same subject. Does the new wording contradict another rule, repeat one, or
  reopen something the owner rejected?
- Does it hold for the whole set, not only for the glyphs of one lane? Render counterexamples from other directories.
- Can it be checked: a number, or a yes/no test? Is it as short as it can be?
- Which existing glyphs would break the new rule?

Give one verdict per proposal, with the evidence:
- ACCEPT: the wording goes in as written.
- EDIT: worth having, with the exact wording you would use instead.
- REJECT: with the reason in one sentence.

Your verdict is final, since nobody else will be asked. So REJECT anything that changes a locked color token or line weight,
or how a whole category looks. A recorded owner rejection stands too. The one exception: the reason recorded for it no longer
exists (for example, a rule made for the old glossy shading), and renders on both themes show that the new version is better.

Merge duplicates. End with the final texts of everything accepted, ready to paste, and the glyphs that need
artwork to follow them.
```

## 3. One directory, step by step

1. **Look.** Run `python3 scripts/tools/review.py --dir <dir> audit overview` and look at the sheets yourself. For
   directories of over 1,000 glyphs, look at a sample of each series.
2. **Cut five lanes** with every design in exactly one lane. Prefer whole generator files, then whole functions, and
   keep series and look-alikes in one lane. Balance by the work you expect, not by glyph count. Write the stems of
   each lane to a file and check that together they cover the directory exactly.
   - **Fewer than 10 designs:** give the whole directory to all five artists. Each works alone and makes its own best
     version. For every design you then pick the best of the five or the original, and take it whole.
3. **Five worktrees** from `main`, one per lane:
   `git worktree add ../worktrees/sillymoji-<dir-id>-<lane> -b polish/<dir-id>-<lane> main`. Link `node_modules` and
   `.venv` from this checkout into each. Notes folders go beside them, outside the repository:
   `../worktrees/notes/<dir-id>-<lane>/`.
4. **Launch all five artists together,** in the background with a fresh context and `cwd` set to the worktree. An agent
   starts cold, so each brief holds: directory, lane and stem file, files or functions it owns, the base commit, its
   notes folder, the spec sections, the "what to expect" line of the table, what earlier directories taught (from the
   board), the commands of section 5, and that four others are working on the other lanes.
5. **Review every changed design yourself.** Don't rely on reports. In each worktree render `sheet` at 300px or more, plus
   `tones` for People, and look at all of it on both themes. Check that `changed` lists only stems of that lane. Ask:
   is it better than before, is it neat, is it subtle, does it still belong to the set? Send a list of faults back with
   `subagent_resume`; that is one more loop for the artist. After two failed rounds, restore the original.
6. **Merge** the lane branches one by one in an integration worktree. Resolve conflicts in generators by hand, never in
   SVGs: regenerate those. Then decide the shared-helper requests: apply the good ones yourself and look at every glyph
   they touch, in all directories.
7. **Spec.** Collect all proposals of the directory and give them to one fresh `spec-reviewer`, with the integration
   worktree as `cwd`. Put ACCEPT and EDIT texts into the docs exactly as given. If an accepted rule calls for artwork in
   this directory, have one artist do it now. If it concerns another directory, put it on the board: later ones
   get it in their brief, finished ones go on the revisit list. Record every verdict in `docs/polish-report.md`.
8. **Check** in the integration worktree:
   - `review.py regen` for the directory leaves `git status` clean
   - the preview and extended sets are regenerated if a shared file changed (they import `world`, `people` and
     `symbols` code), and every glyph that moved there has been looked at
   - `review.py lint` reports no failures and no unexplained warnings
   - `review.py escape` lists only marks that are meant to stick out or fill a gap, such as wheel spokes
   - one last `sheet` of the whole directory, looked at as a set: no glyph stands out as more detailed than its neighbours
9. **Commit** in the repository's style: one `feat(<group>)` or `fix(<group>)` commit for artwork, one `docs(spec)` commit
   if the spec changed, and one line under `## [Unreleased]` in `CHANGELOG.md` if users can see a difference. Then
   fast-forward `main` in the main checkout with `git merge --ff-only`. If uncommitted changes have appeared there, don't touch
   them: switch to `polish/main` as in the setup.
10. **Clean up:** remove the worktrees and lane branches. Update the board. Add the directory to `docs/polish-report.md`
    in three to six lines: what changed, what was tried and dropped, spec edits, anything doubtful. Commit both, then go straight
    on to the next directory.

## 4. After the last directory

1. Work through the revisit list as one more round of five lanes, by the same steps.
2. Look at the whole set once more, one overview sheet per directory, and fix what no longer matches.
3. Run `PATH="$PWD/.venv/bin:$PATH" bun run check:generated`. It has to pass: fix the cause of any difference.
4. Rebuild everything that is made from the glyphs: `bun run build:fonts`, `bun run qa:parity`, then
   `bun run build:fonts -- --with-preview` and `bun run build:showcase`. The fonts take about 20 minutes per run, so run them in the
   background and wait inside a command. If a glyph is over the parity limit, simplify it, rebuild and check again. Look at the
   showcase images, then commit them.
5. Finish `docs/polish-report.md`, which is all the owner will read. At the top, in plain words: how many designs changed per
   directory, the best ten changes, spec and rubric edits with their reasons, decisions the owner may want to undo with the
   commit that holds each, and anything unfinished or uncertain. Put before/after sheets of the strongest and the most
   doubtful changes in `.svg-loop/polish/` and name them there.
6. Remove leftover worktrees and `polish/` branches that are merged. Change the board's first line to `Status: done`, or this
   session keeps being woken up. Commit. `git status` is clean and `main` holds all the work.

**The job is finished only when all six points are done and checked.** Don't stop earlier because a directory was hard or the
run has been long.

## 5. Tools and known facts

These cost time to find out. Pass on what an agent needs.

```sh
R="python3 scripts/tools/review.py --dir src/regular/05-food-drink"   # images land in .svg-loop/review/
$R audit NAME [STEM ...]      # current art, 80 per sheet, plus small sizes
$R sheet NAME [STEM ...]      # before and after, plus 48/24/16px on both themes. --size 600 goes before the command
$R tones NAME STEM ...        # People: four skin tones on both themes
$R regen [STEM ...]           # generators in parallel, with all skin tones
$R changed | escape | lint    # against the merge base with main. --base REF goes before the command
```

- **Symbols need `.venv/bin/python`** (pyclipper). `review.py` picks it by itself.
- **Slow parts:** linting all of `02-people-body` or `src` in one run takes many minutes, so use `review.py lint`. The
  full extended generator writes 5,600 files.
- **`I(..., clip=)` and `P(..., clip=)`** in the world generators take one path string, not a `Shape`. A clipped `P` needs
  `sh=False`, because its contact shadow is not clipped.
- **`fit.json` holds measured positions.** Don't run a `--refit`. Stay inside the current bounding box.
- **Shared code reaches far:** the cat face is in six extended glyphs, the pen hand in one, flowers and animals in others.
- **Messages:** `subagent_steer` can pause an agent that sits in a long command, and a message to one that is about to
  finish is lost. Put everything in the brief, and use `subagent_resume` after an agent has ended.
- **"Needs attention" notices** are usually a command that hit its time limit. Look at the status and the notes folder
  before you step in.
- **Details that failed before,** so nobody tries them again: fur ticks on flanks and legs, wool as letter Cs, feather marks
  floating in mid-wing, tree foliage as separate clumps, folds in cloth ghosts, stripes on the cat smileys, facets on
  icicles, creases across lips, sole strips on everyday shoes, any outline or glow around people.

**`docs/polish-board.md` is your memory.** Your context will be summarized during this job. After every launch, verdict and
merge, record: the directory and step, lanes with run ids and worktrees, lessons for later briefs, accepted spec edits, the
revisit list, decisions with their reasons, and your next step. After a summary or a restart, read it first and compare it with
`git worktree list` and `subagent_status` before launching anything.

**Restart yourself at 70% context.** You get a message when you reach it. At the next quiet moment, with nothing half-merged
and no agent waiting for an answer from you:

1. Bring the board fully up to date and commit it, including what only you know: faults you still want to send back,
   decisions not yet written down, and your next three steps. The new session knows nothing else.
2. Call `restart_self`, alone, as the last action of your turn.

A fresh session opens in the same window, takes over the running agents and carries on from the board, so don't stop them
first. The tool refuses if the board wasn't updated in the last 10 minutes, below 60% context, or within 30 minutes of the
last restart. If it is missing or fails, carry on: pi summarizes your context when it is full, and the board covers the gaps.

**Artists too.** If one passes 70% of its context, let it finish
its loop, commit and write a handover in its notes, then continue with a fresh agent in the same worktree.

## 6. Limits

- Five artists at a time, and only on the current directory. Agents don't launch agents.
- Don't push, tag, release or publish. Local commits, branches and merges to `main` are approved.
- Never hand-edit an SVG in `src/`, weaken a lint rule, or raise the parity limit to get a pass.
- New or removed emojis, new names and the brand icon are out of scope.
- Don't change anything outside this repository, `../worktrees/` and temporary folders, and install nothing. If something
  seems to need that, find another way or leave that glyph as it is.
- **When something fails,** find the cause and fix it. After three attempts, take the safe way out: restore the original glyph or
  leave the proposal out, write it in the report, and go on. One glyph, one lane or one check never stops the whole job.
- At a usage or rate limit, wait inside a command and try again, with fewer agents if it keeps happening. Don't switch models.

## Start

Do the setup, then begin with directory 1.
