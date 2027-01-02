# How the reference channels sound, and how ours is made

**Newest rule (D-046, 1 Jan 2027), stronger than everything below:** minimal and natural. Voice in front, a quiet real room, at most two or three real sounds in a scene. No whoosh, creak, boing or laugh made in code. People who laugh: real-sounding voices (`tests/laughed-01/fx.py`), about 14 dB under the narrator. Example: `tests/laughed-01/sound.py`.

The owner, 31 Dec 2026: "i dont like the sound as before study the other channels sounds and voice thats the one we will use". Measured on five recordings the owner sent (three of Mikoif, one Goku video, one French video). Numbers are measured, not guessed.

| What | Reference channels | Our first sound (not liked) | Our new sound (`tests/undo/`) |
|---|---|---|---|
| Loudness | -13.8 to -14.6 LUFS, peak about -1.5 dB | -16.5 LUFS | -14.3 LUFS, peak -1.7 dB |
| Voice level | -18.6 to -19.4 dB | -24.4 dB | -18.0 dB |
| Between the words | -27 to -30 dB: there is always something | -38.6 dB: nearly empty | -28.1 dB |
| Narrator pitch (middle, low, high) | 140 to 165, 105 to 126, 225 to 232 Hz | 144, 104, 196 Hz | 140, 109, 208 Hz |
| Pace inside a sentence | about 200 words a minute | 178 | 193 |
| Clearness, 2 to 5 kHz and above 5 kHz | -7.5 and -11.5 dB | -14 and -20 dB | -10 and -12.5 dB |

## What we heard in them
1. **The narrator** is a young, lively man, close to the microphone, bright and even. He goes up on surprises and down on serious lines, with about 0.2 s between sentences.
2. **Music under every scene:** mostly long low chords that stay on one bass note for a whole scene, then change with the scene. There is no steady drum beat. It sits 8 to 10 dB below the voice.
3. **Few effects, but full ones:** a hit has a click, a body and a tail. Between words there are only about 2 to 11 clear hits in 150 s (the French video is much busier).
4. **Characters sound clearly different** from the narrator.
5. **Real silence** is rare and short, so it is felt.

## How ours is made
- Voice: `tests/undo/voice.py` speaks each line until it fits its place, then `engine/voice_chain.py` makes it clear and even. Narrator: Kokoro `am_fenrir` 60 % + `am_liam` 40 %, pitch 1.05.
- It is a free stock voice **in that style**. We never copy a real person's voice.
- Music and effects: `tests/undo/sound.py`, our own notes, made in code. Low strings hold each scene, a soft piano carries the feeling, and a climbing chord is cut dead at the black screen.
- `speed` in `cues.json` plays picture and sound 1.1 times faster than the time list, which matches their pace.
- Check: measure loudness, voice level and the level between words against the table, and let the speech recogniser read the finished mix. Every line must be understood.

## The narrator the owner wants (recording of 2 Jan 2027, 86 s, 33 sentences measured)
"I want this narrator's voice. Study it carefully." We make an own, made-up voice with these qualities; the real person is never copied.

| What | Measured | How it sounds |
|---|---|---|
| Pitch | middle 115 Hz, moves between 90 and 161 | a relaxed man of about thirty, medium-low, not a deep trailer voice |
| Melody | 4.3 half tones in a sentence | lively, never flat |
| End of a sentence | falls 5.6 half tones, often to 60 to 75 Hz with a little creak | like a secret; it makes every line sound certain |
| Pace | long sentences 180 to 245 words a minute, short ones 70 to 130 | he runs through the story, then stops on the short heavy line ("That was a mistake.") |
| Pauses | small inside a story, about 0.4 to 0.9 s before and after a short line | the picture changes in that gap |
| Sentences | 7 words on average | |
| Tone | 2 to 5 kHz at -7.7 dB, above 5 kHz -10.6 dB | close to the microphone, dry, every consonant clear |
| Feeling | calm, dry humour, never shouting, never an announcer | the story is strange, the voice is not |
