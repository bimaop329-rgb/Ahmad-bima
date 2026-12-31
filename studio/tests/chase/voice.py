# Lines of the movement test, each at a fixed time. python voice.py -> audio/voice.wav, audio/lines.json
import json, os, numpy as np, soundfile as sf, espeakng_loader
from kokoro_onnx import Kokoro, EspeakConfig
D = os.path.dirname(os.path.realpath(__file__)); KIT = os.path.realpath(D + '/../../../animation-skills/kit')
k = Kokoro(KIT + '/models/kokoro-v1.0.onnx', KIT + '/models/voices-v1.0.bin', espeak_config=EspeakConfig(lib_path=espeakng_loader.get_library_path(), data_path=espeakng_loader.get_data_path()))
L = [('out', 'am_fenrir', "The lights are dying, one by one! So you run!", 1.2, .3), ('go', 'am_puck', "Go! Go! Go!", 1.15, 4.3), ('locked', 'af_bella', "It's locked! It won't open!", 1.2, 9.65), ('vic', 'am_fenrir', "But Victor... isn't running.", 1.0, 11.25)]
out, info = np.zeros(int(14.6 * 24000)), []
for n, v, s, sp, t in L:
    x, sr = k.create(s, voice=v, speed=sp, lang='en-us'); i = np.where(np.abs(x) > .01)[0]; x = x[max(0, i[0] - 300): i[-1] + 1000]; x *= .1 / np.sqrt(np.mean(x ** 2)); h = sr // 30; e = [float(np.sqrt(np.mean(x[a:a + h] ** 2))) for a in range(0, len(x), h)]; m = max(e); a = int(t * sr); out[a:a + len(x)] += x; info.append(dict(id=n, text=s, start=t, end=round(t + len(x) / sr, 3), env=[round(q / m, 2) for q in e])); print(n, t, info[-1]['end'])
sf.write(D + '/audio/voice.wav', out / np.abs(out).max() * .9, 24000); json.dump(dict(total=14.6, lines=info), open(D + '/audio/lines.json', 'w'))
