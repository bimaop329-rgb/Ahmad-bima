# The studio
Home of the long-form animated story channel: one recurring boy, a new complete story in every video. **Start here.** (Shared rules of both chats: `system/README.md`.)

| Looking for | Go to |
|---|---|
| What is approved, proposed or still open | `00_BIBLE/decisions.md` |
| What the channel is | `00_BIBLE/series-concept.md` |
| The boy | `00_BIBLE/protagonist.md`, sheets in `01_CHARACTERS/CHAR_TOBI/` |
| The look | `00_BIBLE/visual-style.md` |
| Videos with only stick men | `00_BIBLE/study-stickman.md` |
| Movement: how the references do it and our rules | `00_BIBLE/study-movement.md` |
| Rules of the universe | `00_BIBLE/world-rules.md` |
| How we tell stories | `00_BIBLE/storytelling-framework.md` |
| Established facts | `00_BIBLE/continuity-ledger.md` |
| Software and the steps from idea to YouTube | `00_BIBLE/production-pipeline.md` |
| Places and props | `02_ENVIRONMENTS/library.md`, `03_PROPS/library.md` |
| Story ideas | `04_STORY_IDEAS/ideas.md` |
| Every asset with ID, version and status | `assets.csv` |
| What the first audit found | `00_BIBLE/audit-2026-12-31.md` |

## Commands
```
./setup-cloud.sh                                 once per new cloud container
studio/new_video.sh VID_001 short-name           start a video folder from the template
studio/make.sh videos/VID_001_short-name voice   voice and real timings
studio/make.sh videos/VID_001_short-name stills 1,12.5
studio/make.sh videos/VID_001_short-name all     voice, sound, picture, master, quality check
python3 studio/check.py                          are the records and files in step?
```

## Status words
**APPROVED**: the owner said yes, or asked for it in their own words. **PROPOSED**: the studio's idea, may change. **PLANNED**: needed, not made. **REPLACED**: kept only as a record.
Only the owner can make something APPROVED. Write the date and their words in `decisions.md`.
