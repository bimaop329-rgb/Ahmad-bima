# Voiceover with a different pace and pause for every line, so it sounds told, not read.
#   voice.py <kokoro voice> <out.wav>
import json, os, sys, numpy as np, soundfile as sf, espeakng_loader
from kokoro_onnx import Kokoro, EspeakConfig
KIT = os.path.realpath(os.path.join(os.path.dirname(os.path.realpath(__file__)), '../../animation-skills/kit'))
k = Kokoro(KIT + '/models/kokoro-v1.0.onnx', KIT + '/models/voices-v1.0.bin',
           espeak_config=EspeakConfig(lib_path=espeakng_loader.get_library_path(), data_path=espeakng_loader.get_data_path()))
# (line, speed, pause after)
L = [
 ("Ever washed clothes by hand, and your fingers turned into this?!", 1.14, .22),
 ("In warm water, it only takes about three to five minutes.", 1.18, .14),
 ("And no, your skin isn't just soaking up water.", 1.14, .12),
 ("The real reason is way weirder.", 1.0, .32),
 ("Doctors noticed that when a finger's nerves are damaged, it often won't wrinkle at all!", 1.16, .28),
 ("Wait, what?! So who's doing this?", 1.08, .34),
 ("Your own nervous system.", .98, .26),
 ("It tells tiny blood vessels in your fingertips to squeeze tight.", 1.14, .12),
 ("The fingertip shrinks, and the skin on top folds.", 1.12, .24),
 ("But why would your body even do that?", 1.06, .3),
 ("Look at a tire. Those grooves push water away.", 1.12, .16),
 ("Some scientists think your wrinkles do the same thing!", 1.14, .2),
 ("So they tested it, with wet marbles.", 1.08, .2),
 ("And wrinkled fingers were twelve percent faster!", 1.12, .3),
 ("But then, another study tried it, and found no difference at all.", 1.08, .28),
 ("So who's right? Scientists still don't agree.", 1.08, .24),
 ("So next time you wash your clothes, look at your fingers.", 1.12, .16),
 ("You might be wearing rain tires!", 1.04, 0),
]
json.dump([l[0] for l in L], open('script.json', 'w'), indent=1)
out = []
for text, sp, gap in L:
    x, sr = k.create(text, voice=sys.argv[1], speed=sp, lang='en-us')
    i = np.where(np.abs(x) > .01)[0]; x = x[max(0, i[0] - int(.02 * sr)): i[-1] + int(.05 * sr)]
    x = x * (.09 / (np.sqrt(np.mean(x ** 2)) + 1e-9)) ** .6   # even out quiet lines
    out += [x, np.zeros(int(gap * sr), x.dtype)]
x = np.concatenate(out); x = x / np.abs(x).max() * .9; sf.write(sys.argv[2], x, sr)
# liveliness: spread of pitch in semitones over voiced frames
f = []; n = int(.04 * sr)
for i in range(0, len(x) - n, n // 2):
    w = x[i:i + n] - x[i:i + n].mean()
    if np.sqrt((w ** 2).mean()) < .03: continue
    a = np.correlate(w, w, 'full')[n - 1:]; lo, hi = sr // 320, sr // 65; j = lo + a[lo:hi].argmax()
    if a[j] > .5 * a[0]: f.append(sr / j)
f = 12 * np.log2(np.array(f) / np.median(f)); print(f'{sys.argv[1]:12s} {len(x)/sr:.1f}s  pitch spread 10-90%: {np.percentile(f,90)-np.percentile(f,10):.1f} semitones, sd {f[np.abs(f)<11].std():.2f}')
