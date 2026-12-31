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
 ([(N, "Every night, I waited in the same field.", .94)], .55),
 ([(N, "Because that's where my brother disappeared.", .92)], .5),
 ([(N, "Everyone said he ran away.", .94)], 1.0),
 ([(N, "Then, one night... the light came back.", .9)], 2.6),
 ([(N, "On the other side, there were people.", .92)], .8),
 ([(N, "And one of them... was wearing his jacket.", .9)], 0),
]
json.dump([' '.join(p[1] for p in l[0]) for l in L], open('audio/script.json', 'w'), indent=1)
out = []
for parts, gap in L:
    for n, (v, text, sp) in enumerate(parts):
        x, sr = k.create(text, voice=v, speed=sp, lang='en-us')
        i = np.where(np.abs(x) > .01)[0]; x = x[max(0, i[0] - int(.02 * sr)): i[-1] + int(.05 * sr)]
        x = x * (.09 / (np.sqrt(np.mean(x ** 2)) + 1e-9)) ** .8
        out += [x, np.zeros(int((gap if n == len(parts) - 1 else .1) * sr), x.dtype)]
acc = 0
for q in out: print(round(acc / sr, 2), round(len(q) / sr, 2)); acc += len(q)
x = np.concatenate(out); x = x / np.abs(x).max() * .9; sf.write(sys.argv[1], x, sr)
# liveliness: spread of pitch in semitones over voiced frames
f = []; n = int(.04 * sr)
for i in range(0, len(x) - n, n // 2):
    w = x[i:i + n] - x[i:i + n].mean()
    if np.sqrt((w ** 2).mean()) < .03: continue
    a = np.correlate(w, w, 'full')[n - 1:]; lo, hi = sr // 320, sr // 65; j = lo + a[lo:hi].argmax()
    if a[j] > .5 * a[0]: f.append(sr / j)
f = 12 * np.log2(np.array(f) / np.median(f)); print(f'{len(x)/sr:.1f}s  pitch spread 10-90%: {np.percentile(f,90)-np.percentile(f,10):.1f} semitones, sd {f[np.abs(f)<11].std():.2f}')
