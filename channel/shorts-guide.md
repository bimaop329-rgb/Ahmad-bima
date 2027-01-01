# Shorts guide

Instructions for Claude Code. Follow this file for **every** YouTube Short you make for me.

**Goal:** people keep watching after second 15, and most of them reach the end.

The rules come from one creator (Fly Clips) who compared his hit Shorts with his flops, plus a look at his biggest hit (623,000 views). He checked only nine Shorts, so treat the rules as strong tips, not laws. My own numbers in `shorts-log.csv` matter more.

Use my own character, art style and voice from this project. Don't copy his characters, stories or lines.

## The numbers

| What | His hits | His flops |
|---|---|---|
| Still watching at second 15 (one of each) | 85% | 54% |
| Average part of the video watched | 74% or more | 66% or less |

In those two videos, the first 5 seconds were almost the same. The loss came between seconds 5 and 15. So check that part hardest.

## The six story rules

1. **A fight in the title.** Two things that don't fit together, so people need the answer.
   - Good shape: "[The best thing] did [the worst thing]" or "They laughed at [X]. Then [Y] happened."
   - Weak: a nice description with no question in it.
2. **Never go backwards.** Every line is the next thing that happens. Don't use "weeks earlier", "years before", "it all started when", "let me explain" or a date that restarts the story.
3. **One thing.** One hero, one object, one problem. At most one name in the first 15 seconds.
4. **Let him lose, then lose worse.** At least two failures before the win. Each time it looks finished, it isn't.
5. **Hide the answer.** Show the clue on screen early, but don't explain it. Give the answer after about two thirds of the video. In a 45 second Short, that's second 30 or later. In his hits, it came at 69% and about 78%.
6. **Explain with something from the kitchen.** One short comparison with a thing everybody has touched, such as a straw, bread, soap or a spoon.

## The shape of a 45 second Short

| Time | What happens |
|---|---|
| 0 to 2 s | The strangest picture of the story, already moving. The first line says the strange fact |
| 2 to 5 s | What he wants and why it looks stupid or impossible |
| 5 to 15 s | **First failure.** Something new on screen at least every 2 seconds. No background, no explaining |
| 15 to 30 s | He tries again and **loses worse**. Someone laughs, cheats or doubts him |
| 30 to 38 s | The big moment, then the answer with the kitchen comparison |
| 38 to 45 s | The result. The last line points back to the first line, so the video can loop |

Length: 40 to 65 seconds. His two hits were 48 and 67 seconds. Cut every line the story survives without. His voice is fast, about 3.5 words per second, so 45 seconds is about 140 to 155 words.

## Picture rules

These come from watching his biggest hit:

- Vertical, 1080 x 1920.
- Every sentence gets its own picture. Show the exact thing the voice is saying.
- The important object is big and in the middle. It is easy to understand with the sound off.
- Captions: **1 or 2 words at a time**, bold white with a thick black outline, just below the middle. They change exactly with the voice.
- Keep faces and captions away from the bottom fifth and the right edge. YouTube's buttons cover them.
- Move between places with a very fast blurred camera swing, or a straight cut. No slow fades.
- Mix wide, medium and close. Never keep two similar shots in a row.
- Characters react with big, clear faces: shock, laughing, pride, panic.
- Use `animation-movement-guide.md` and `outfit-guide.md` too, if they are in the project.

## Sound

- The voice starts on the first frame. No music intro, no logo, no greeting.
- A sound for every clear action. A short silence just before the big moment.
- Music stays quiet under the voice.

## How to work, every time

**Step 1. Ideas.** Read `shorts-log.csv` if it exists. Give me 5 ideas. For each: the title, the fight, the one object, the two failures, the hidden answer. Say which one you would choose and why. Wait for me to choose.

**Step 2. Script.** Write it line by line with times. Under it, show this check:

- The title makes me ask: ...
- Lines that go backwards: none
- Names before second 15: ...
- Failure 1 at second ..., failure 2 at second ...
- The answer comes at second ... of ...
- Kitchen comparison: ...
- Seconds 5 to 15: what is new every 2 seconds

Fix every problem before you show me. If the story is sold as true, check the facts and give me the sources. If it is made up, never say it is true. Wait for my OK.

**Step 3. Picture plan.** One row per sentence: time, picture, movement, caption words, sound.

**Step 4. Make it.** Render the first 15 seconds only. Save 2 frames per second and look at them. Fix what is unclear, then show me.

**Step 5. Finish.** Render the full Short. Check the captions, the sound and the loop. Give me the video, the title, a one line description and 2 or 3 hashtags.

**Step 6. Log.** Add a row to `shorts-log.csv`. Leave the result columns empty. I will fill them in.

## Learning from my results

Two days after posting, I will give you these numbers from YouTube Studio: views, "stayed to watch", percent still watching at second 15, and average percent watched.

- **Many people swipe away at the start:** change the first picture, first line and title.
- **Good start, big drop from second 5 to 15:** the story stopped, went backwards or got confusing. Find the exact line and rewrite that kind of line next time.
- **Drop in the middle:** failure 2 was weak or came too late.
- **Drop right after the answer:** the answer came too early, or the ending is too long.
- **Most people reach the end but views are low:** the topic may be too small. Keep the shape, change the topic.

Change one or two things at a time. After 10 Shorts, compare my best three with my worst three and update this file.

## Don't

- Don't make the same Short again with small changes. YouTube can refuse to pay channels for template-like videos.
- Don't promise something in the title that the video doesn't show.
- Don't use other people's clips, characters or music.
