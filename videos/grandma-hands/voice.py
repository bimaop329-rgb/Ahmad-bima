# Voiceover with a different pace and pause for every line, so it sounds told, not read.
#   voice.py <out.wav>
import json, os, sys, numpy as np, soundfile as sf, espeakng_loader
from kokoro_onnx import Kokoro, EspeakConfig
KIT = os.path.realpath(os.path.join(os.path.dirname(os.path.realpath(__file__)), '../../animation-skills/kit'))
k = Kokoro(KIT + '/models/kokoro-v1.0.onnx', KIT + '/models/voices-v1.0.bin',
           espeak_config=EspeakConfig(lib_path=espeakng_loader.get_library_path(), data_path=espeakng_loader.get_data_path()))
N, G, H = 'am_fenrir', 'bf_emma', 'am_puck'   # narrator, Grandma, the boy
# each line: [(voice, text, speed), ...], pause after
L = [
 ([(N, "He washes clothes for five minutes, and his hands turn into his grandma's!", 1.16)], .22),
 ([(N, "Grandma checks hers. Then his.", 1.1), (G, "Welcome to the club!", 1.1)], .22),
 ([(N, "So he panics, and hangs his hands out to dry.", 1.16)], .3),
 ([(N, "Nothing.", .95)], .28),
 ([(G, "Relax! It's just water soaking in.", 1.12)], .2),
 ([(N, "But Grandma's wrong.", 1.0)], .28),
 ([(N, "Because back in the nineteen thirties, doctors noticed something weird.", 1.18)], .16),
 ([(N, "When a hand's nerve was damaged, its fingers could soak, and stay perfectly smooth!", 1.16)], .26),
 ([(N, "So it's not just the water. It's him!", 1.06)], .24),
 ([(N, "His own nerves send a signal, and tiny blood vessels squeeze tight.", 1.18)], .12),
 ([(N, "The fingertip shrinks, and the skin has nowhere to go. So it folds.", 1.14)], .26),
 ([(N, "But why would his body even do that?", 1.06)], .24),
 ([(N, "Well, Grandma grabs the soap. It shoots away! She grabs it again. Gone!", 1.14)], .24),
 ([(N, "He gets it on the first try.", 1.04)], .26),
 ([(N, "See, some scientists think those wrinkles work like tire treads. Water squeezes out, so you can grip.", 1.18)], .2),
 ([(N, "In one test, wrinkled fingers moved wet marbles twelve percent faster!", 1.14)], .18),
 ([(N, "Another test found no difference. So they're still arguing.", 1.14)], .22),
 ([(N, "But he's convinced.", 1.08), (H, "I have super grip!", 1.05)], .28),
 ([(N, "His fingers do. His feet? Do not.", 1.0)], 0),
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
