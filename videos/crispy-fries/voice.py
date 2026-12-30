# Voiceover with a different pace and pause for every line, so it sounds told, not read.
#   voice.py <out.wav>
import json, os, sys, numpy as np, soundfile as sf, espeakng_loader
from kokoro_onnx import Kokoro, EspeakConfig
KIT = os.path.realpath(os.path.join(os.path.dirname(os.path.realpath(__file__)), '../../animation-skills/kit'))
k = Kokoro(KIT + '/models/kokoro-v1.0.onnx', KIT + '/models/voices-v1.0.bin',
           espeak_config=EspeakConfig(lib_path=espeakng_loader.get_library_path(), data_path=espeakng_loader.get_data_path()))
N, K, M = 'am_fenrir', 'bm_george', 'am_puck'   # narrator, the king, the messenger
# each line: [(voice, text, speed), ...], pause after
L = [
 ([(N, "You make fries at home. And they come out like wet noodles!", 1.14)], .2),
 ([(N, "But the ones you order? Crunch! Same potato!", 1.1)], .22),
 ([(N, "So what's the trick?", 1.04)], .2),
 ([(N, "Legend says it started with a very late king.", 1.06)], .28),
 ([(N, "Eighteen thirty-seven, France. A chef is frying potatoes for a royal feast.", 1.16)], .16),
 ([(M, "Chef! The king is late!", 1.12)], .22),
 ([(N, "So he pulls them out, half cooked. And they go cold. And floppy.", 1.1)], .3),
 ([(N, "Then, the doors fly open!", 1.1), (K, "I am starving!", 1.0)], .24),
 ([(N, "No time for new potatoes! So he panics, and throws the cold ones back, into even hotter oil!", 1.2)], .3),
 ([(N, "And they puff up! Golden! Crispy!", 1.06)], .22),
 ([(N, "The king takes one bite.", 1.04), (K, "Again!", 1.0)], .3),
 ([(N, "Now, historians aren't sure that really happened. But the trick? Totally real.", 1.16)], .24),
 ([(N, "See, a potato is mostly water. Fry it once, and that water sneaks into the crust. Soggy.", 1.14)], .26),
 ([(N, "So the first fry is gentle. It just cooks the middle.", 1.14)], .14),
 ([(N, "Let them cool.", 1.0)], .2),
 ([(N, "Then the second fry is way hotter! It blasts the water off the outside, and leaves a dry, crunchy shell!", 1.18)], .24),
 ([(N, "So you try it. Fry. Wait. Fry again. And, crunch!", 1.04)], .3),
 ([(N, "Just don't tell the king.", 1.04), (K, "Again!", 1.0)], 0),
]
json.dump([' '.join(p[1] for p in l[0]) for l in L], open('script.json', 'w'), indent=1)
out = []
for parts, gap in L:
    for n, (v, text, sp) in enumerate(parts):
        x, sr = k.create(text, voice=v, speed=sp, lang='en-us')
        i = np.where(np.abs(x) > .01)[0]; x = x[max(0, i[0] - int(.02 * sr)): i[-1] + int(.05 * sr)]
        x = x * (.09 / (np.sqrt(np.mean(x ** 2)) + 1e-9)) ** .8
        out += [x, np.zeros(int((gap if n == len(parts) - 1 else .1) * sr), x.dtype)]
x = np.concatenate(out); x = x / np.abs(x).max() * .9; sf.write(sys.argv[1], x, sr)
# liveliness: spread of pitch in semitones over voiced frames
f = []; n = int(.04 * sr)
for i in range(0, len(x) - n, n // 2):
    w = x[i:i + n] - x[i:i + n].mean()
    if np.sqrt((w ** 2).mean()) < .03: continue
    a = np.correlate(w, w, 'full')[n - 1:]; lo, hi = sr // 320, sr // 65; j = lo + a[lo:hi].argmax()
    if a[j] > .5 * a[0]: f.append(sr / j)
f = 12 * np.log2(np.array(f) / np.median(f)); print(f'{len(x)/sr:.1f}s  pitch spread 10-90%: {np.percentile(f,90)-np.percentile(f,10):.1f} semitones, sd {f[np.abs(f)<11].std():.2f}')
