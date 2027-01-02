# Narrators
All voices stay saved here. `current` is the narrator of every Short so far: never change or delete it.

| Name in `voices.py` | What it is |
|---|---|
| `current` | am_fenrir, as in all Shorts up to now |
| `current-deeper` | the same voice, 2 notes deeper and warmer, with more pauses |
| `storyteller` | Supertonic 3, voice 8: calm and warm |
| `confident` | Supertonic 3, voice 5, 2 notes deeper: strong pauses |
| `young` | am_liam: lively |

Goal for the sound (the owner's example of 2027-01-01): warm and low, about 125 Hz, lively pitch, a clear pause before the big word.
Always run `words.py` on a new recording: at high speed the first "S" of a line can disappear.
Samples to listen to are in `samples/`; `example.json` makes them again.

## New, more human narrators (2027-01-01: the owner chose number 6, `6-new-energetic`, as the narrator from now on)
Made with Qwen3-TTS 1.7B (Apache 2.0, free, commercial use allowed), on the CPU: about 7 s of work for 1 s of voice. No real person is copied.
| Sample | What it is |
|---|---|
| `5-new-deep-storyteller` | preset Aiden, 1.36 times faster, then `rubberband=pitch=0.855:formant=shifted`: 123 Hz, as deep as the owner's example |
| `6-new-energetic` | model VoiceDesign, the description `energy` in `qwen_test.py`, seed 7, 1.27 times faster |
| `7-new-ryan` | preset Ryan, 1.27 times faster |

`qwen_test.py <CustomVoice|VoiceDesign>` makes the raw voices (`pip install qwen-tts`; models from huggingface.co in `m/`). `qwen_finish.py` sets the pace, puts about 0.95 s between the beat words and finishes the sound.
Lessons: VoiceDesign does not obey "deep" (it gave about 200 Hz), so measure it. Cut for a pause after the "t" of "left", or it sounds like "left to right".

### The narrator now: energetic
`energetic-reference.mp3` is the voice itself (made up, no real person). `qwen_story.py` reads any text in it with the model Base: give it the reference and its exact words, 2 takes of every part, keep the take that is closest to the reference and has every word right.
Then `videos/wobbly-bridge/join_voice.py`: pace about 190 words a minute, no pause over about 0.4 s except on purpose, beat words about 0.95 s apart, even loudness, a little warmth. Measured beside the owner's favourite viral Short (roof): pace 189 and 204, pitch 207 and 194 Hz, same ups and downs.

### For every new video (1 Jan 2027)
`say.py parts.json` reads the script in the narrator's voice and checks the words; `join.py voice-plan.json audio/vo.wav` sets pace, pauses, slow beat words and the clear sound. Tested: the same takes give exactly the sound of the bridge Short. `qwen_story.py` and `qwen_finish.py` are the older steps they come from.

### Long videos: four own voices to choose from (2 Jan 2027)
`long-1.mp3` to `long-4.mp3`: made up with the model VoiceDesign after the qualities measured in `studio/00_BIBLE/study-sound.md` (no real person). The owner has not chosen yet. The Shorts narrator stays "energetic".

| File | Description in `studio/tests/film/tools/voice_design.py`, seed | Middle pitch, movement, fall at the end, pace |
|---|---|---|
| `long-1` | b, 5 | 114 Hz, 3.6 half tones, -8.1, 198 words a minute (closest) |
| `long-2` | a, 21 | 128 Hz, 3.5, -2.5, 158 |
| `long-3` | b, 21 | 139 Hz, 3.8, -5.3, 145 |
| `long-4` | c, 5 | 95 Hz, 2.4, -4.6, 113 |

The tone was made crisper with `voice_eq.py`; `voice_measure.py` gives the numbers. Read by `speak.py`, voice 1 rises to 136 to 149 Hz: bring it back to about 115 before it goes into the film.

`long-1-clean.flac` is the untouched first recording of our own long-1: `studio/tests/film/narrator.py` speaks the long videos from it (2 Jan 2027, heard in the fight clip, not yet approved).

### New samples for the Shorts (2 Jan 2027, the owner wants a better voice; NOT chosen yet)
The owner: "3 and 5 are good, but it can still be better. But keep 3 and 5". The cool narrator (1, and so 6) is not liked. Better versions of 3 and 5 are being made.
`samples/new-1-cool` to `new-6-cool-with-character-voices`, made up with Qwen VoiceDesign (1, 2, 3 and the people) and the presets Ryan and Aiden (`design.py`). `samples/raw-*.flac` are the untouched first recordings; use them as reference, never an mp3. `clean.py` replaces the old chain: nothing stretched, no echo, no made-up air. 1 to 4 kHz is about 6 dB stronger than in the old narrator. People in the story get their own voice; the boss is set 5 half tones lower.

Second round after "3 and 5 are good" (`design2.py`): `A-mix-of-3-and-5`, `B-better-3`, `C-better-5-with-a-smile`, `D-better-5-fast`; 169 to 200 words a minute without stretching.

### The narrator of the Shorts now: B, "better 3" (the owner, 2 Jan 2027: "Use B")
Reference `samples/raw-m_hype2_5.flac` (untouched, made up, no real person); read new text with Qwen Base like `say.py`, then only `clean.py`. All older voices stay saved.
