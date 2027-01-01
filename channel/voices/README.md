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
