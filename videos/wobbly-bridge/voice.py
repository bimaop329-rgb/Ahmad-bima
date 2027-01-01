# Voiceover with a different pace and pause for every line, so it sounds told, not read.
#   voice.py <out.wav>
import json, os, sys, numpy as np, soundfile as sf, espeakng_loader
from kokoro_onnx import Kokoro, EspeakConfig
KIT = os.path.realpath(os.path.join(os.path.dirname(os.path.realpath(__file__)), '../../animation-skills/kit'))
k = Kokoro(KIT + '/models/kokoro-v1.0.onnx', KIT + '/models/voices-v1.0.bin',
           espeak_config=EspeakConfig(lib_path=espeakng_loader.get_library_path(), data_path=espeakng_loader.get_data_path()))
N, R, O = 'am_fenrir', 'bm_george', 'am_michael'   # only the narrator speaks in this one
# each line: [(voice, text, speed), ...], pause after
L = [
 ([(N, "London built a footbridge that couldn't handle feet!", 1.14)], .2),
 ([(N, "Thousands of people step on, and the whole bridge starts to swing.", 1.14)], .15),
 ([(N, "Left.", .88)], .36),          # slow and easy: the owner asked for a real pause after each word
 ([(N, "Right.", .88)], .36),
 ([(N, "Left.", .88)], .36),
 ([(N, "Right.", .88)], .42),
 ([(N, "People grab the rails. They waddle like penguins.", 1.14)], .2),
 ([(N, "Too crowded, thinks the engineer.", 1.14)], .1),
 ([(N, "So the next day, he lets fewer people on. And it swings again!", 1.14)], .25),
 ([(N, "So after just two days, they lock the whole bridge.", 1.14)], .15),
 ([(N, "All of London laughs, and calls it the Wobbly Bridge.", 1.14)], .25),
 ([(N, "Is it the steel? The cables? He checks it all. Nothing is broken!", 1.12)], .2),
 ([(N, "So he sends a crowd back on. And this time, he watches their feet.", 1.12)], .2),
 ([(N, "Nobody is jumping. They're just walking. And it still swings!", 1.14)], .45),
 ([(N, "Then he sees it. The bridge tips a tiny bit. So everyone steps out, to not fall over.", 1.1)], .15),
 ([(N, "And all those feet push it even more!", 1.12)], .25),
 ([(N, "Like soup that's too full. You try to fix it, and it sloshes even more.", 1.12)], .25),
 ([(N, "So he adds giant shock absorbers. Then two thousand people walk on.", 1.14)], .9),
 ([(N, "Nothing. Not even the soup.", 1.0)], .25),
 ([(N, "And that's how you teach a bridge, to handle feet.", 1.08)], 0),
]
json.dump([' '.join(p[1] for p in l[0]) for l in L], open('script.json', 'w'), indent=1)
out = []; clock = 0
for parts, gap in L:
    print(f'{clock:5.1f}', parts[0][1][:60])
    for n, (v, text, sp) in enumerate(parts):
        x, sr = k.create(text, voice=v, speed=sp, lang='en-us')
        i = np.where(np.abs(x) > .01)[0]; x = x[max(0, i[0] - int(.02 * sr)): i[-1] + int(.05 * sr)]
        x = x * (.09 / (np.sqrt(np.mean(x ** 2)) + 1e-9)) ** .8
        clock += len(x) / sr + (gap if n == len(parts) - 1 else .1)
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
