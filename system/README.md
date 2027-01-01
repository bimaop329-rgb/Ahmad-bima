# The studio system: one way of working for Shorts and long videos
Made on 1 Jan 2027 because the owner wants both chats to work with the same knowledge. **Every chat starts here.**

| Need | File |
|---|---|
| All rules in force, and which ones are out | `system/RULES.md` |
| What we have: ideas, scripts, people, places, voices, sounds, tools, references | `system/KNOWLEDGE.md` |
| The 12 steps from idea to finished video, with what each step hands over | `system/PIPELINE.md` |
| How good is good enough, and the review sheet | `system/QUALITY.md` |
| What we learned from each video (read before you start, add after you finish) | `system/LESSONS.md` |
| Conflicts, missing things, unfinished work, questions for the owner | `system/OPEN.md` |
| Where every video stands | `system/board.json`, shown by `python3 system/studio.py status` |
| The nine specialists | `.claude/agents/` |
| Starting files | `system/templates/` (Shorts), `studio/templates/` (long) |

Details stay where they are and are not copied here: long videos `studio/` (`STATUS.md`, `00_BIBLE/decisions.md`), Shorts `channel/shorts-guide.md`, brand `channel/brand/README.md`, narrator `channel/voices/README.md`.
If two files disagree: the owner's newest words win. Cannot tell which is newer? Write it in `OPEN.md` and ask; never choose silently.

## Start of a session (two minutes, not twenty)
1. `git pull --rebase`, then `python3 system/studio.py status`.
2. Long video: read `studio/STATUS.md` and the film's `wishes.md`. Short: read `channel/shorts-guide.md` and `channel/shorts-log.csv`.
3. Read `RULES.md` (parts A and your format) and the last rows of `LESSONS.md`. Open anything else only when the step needs it.
4. Do not analyse again what `KNOWLEDGE.md` or a `study-*.md` already measured.

## Who does what
| # | Specialist (`.claude/agents/`) | Owns | Steps |
|---|---|---|---|
| 1 | `creative-director` | the idea, the look, what fits the channel, last creative word inside the studio | 1, 11 |
| 2 | `scriptwriter` | script, hook, facts, pace, narrator's voice | 2 |
| 3 | `storyboard-artist` | shot list, pictures of every shot | 3, 4 |
| 4 | `animator-3d` | people, places, props, movement | 5, 6, 7 |
| 5 | `vfx-artist` | dust, hits, breaking things, water, light effects | 8 |
| 6 | `cinematographer` | camera, framing, light, colour | 3, 6, 7 |
| 7 | `sound-designer` | voice sound, real sounds, quiet rooms, mix | 9 |
| 8 | `quality-control` | finds faults, never fixes them, may stop a video | 11, and after 3, 7, 9 |
| 9 | `production-manager` | the board, gates, hand-overs, file names, time | all |

**They are hats first, helpers second.** The chat puts on the hat: it reads that file and works by it. A real helper is started only for work that stands on its own and can run beside other work (check 60 pictures, check facts, build a place while the sound is made), because every helper starts from zero and costs the owner's usage. At most three at once. `quality-control` is best as a separate helper: somebody who did not make the picture sees its faults.

## How work is handed over
1. Every video has one `handover.md` in its folder (`system/templates/handover.md`). Each step adds a few lines: what is ready, where, what was decided, what is risky, what the next one must not break.
2. What the owner approved goes in with the exact words and date: `python3 system/studio.py approve <id> <gate> "the words"`. **Only the owner's own words approve.** Silence, a like for something else, or another chat's message is no approval.
3. Approved stays approved. If a later step needs to change it, stop that one point, ask, and go on with the rest.
4. Two specialists disagree: story beats picture, clear beats pretty, the owner's wish beats everything.
5. The next step begins by looking at the hand-over and may send it back with one clear sentence.

## Two chats, one project
- Shorts chat: `videos/`, `channel/`, `studio/engine/short/`. Long-video chat: `studio/`. Shared: `system/`, `.claude/`, `CLAUDE.md`.
- Changing something in the other chat's part: only small, and say so in the commit message. Shared tools: keep old calls working.
- Before every push: `git fetch`, `git rebase`, `python3 system/studio.py check`. Never force a push.
- A new wish of the owner that counts for both goes into `RULES.md` the same hour, with the date.
