# Voiceover with a different pace and pause for every line, so it sounds told, not read.
#   voice.py <out.wav>
import json, os, sys, numpy as np, soundfile as sf, espeakng_loader
from kokoro_onnx import Kokoro, EspeakConfig
KIT = os.path.realpath(os.path.join(os.path.dirname(os.path.realpath(__file__)), '../../animation-skills/kit'))
k = Kokoro(KIT + '/models/kokoro-v1.0.onnx', KIT + '/models/voices-v1.0.bin',
           espeak_config=EspeakConfig(lib_path=espeakng_loader.get_library_path(), data_path=espeakng_loader.get_data_path()))
N, R, O = 'am_fenrir', 'bm_george', 'am_michael'   # narrator, the rival boss, Otis
# each line: [(voice, text, speed), ...], pause after
L = [
 ([(N, "He stood on an elevator, high above a crowd, and told a man to cut the rope.", 1.1)], .3),
 ([(N, "Eighteen fifty-four, New York. Elevators mostly carry boxes. Because ropes snap.", 1.12)], 1.5),
 ([(N, "The rival boss has a fix. A thicker rope.", 1.1), (R, "My rope never breaks!", 1.05)], .25),
 ([(N, "But Elisha Otis asks a weird question. What if it does?", 1.06)], .3),
 ([(N, "So he takes a wagon spring, bolts it on top of his elevator, and ties the rope to that.", 1.14)], .2),
 ([(N, "Rope tight? The spring bends, and two steel teeth stay tucked in.", 1.12)], .15),
 ([(N, "Rope snaps? The spring jumps flat, and the teeth bite the rails!", 1.14)], .25),
 ([(N, "The rival laughs.", 1.08), (R, "That's not a brake. That's a mousetrap!", 1.05)], .2),
 ([(N, "And almost nobody buys it. So Otis goes to the biggest show in town.", 1.12)], .2),
 ([(N, "Next door, the rival loads up his elevator. One box. Ten boxes. A piano.", 1.1)], .25),
 ([(N, "One thread pops. Then two. Then, all of them!", 1.08)], .35),
 ([(N, "Boxes, piano, moustache. Straight through the floor.", 1.1)], .35),
 ([(N, "Now everyone looks up at Otis. Hanging from one rope. Next to a man with an axe.", 1.08)], .3),
 ([(O, "Cut it.", .95)], .8),
 ([(N, "The platform drops!", 1.12)], .45),
 ([(N, "A few inches. And stops.", 1.0)], .35),
 ([(O, "All safe, gentlemen. All safe.", 1.0)], .35),
 ([(N, "Three years later, a New York store opens the first safe elevator for people.", 1.12)], .2),
 ([(N, "And today, if yours ever falls too fast, steel jaws still grab the rails.", 1.1)], .3),
 ([(N, "And the rival? He takes the stairs.", 1.02)], 0),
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
