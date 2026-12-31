# Lines of the sumo fight. python voice.py -> audio/<id>.wav and audio/lens.json (cues.json decides when each one starts)
import json, os, numpy as np, soundfile as sf, espeakng_loader
from kokoro_onnx import Kokoro, EspeakConfig
D = os.path.dirname(os.path.realpath(__file__)); KIT = os.path.realpath(D + '/../../../animation-skills/kit'); os.makedirs(D + '/audio', exist_ok=True)
k = Kokoro(KIT + '/models/kokoro-v1.0.onnx', KIT + '/models/voices-v1.0.bin', espeak_config=EspeakConfig(lib_path=espeakng_loader.get_library_path(), data_path=espeakng_loader.get_data_path()))
L = [('what', 'am_fenrir', "What if you had to fight a sumo wrestler?", 1.03), ('push', 'am_fenrir', "You push!", 1.08), ('nothing', 'am_fenrir', "Nothing.", .98), ('he', 'am_fenrir', "Then he pushes.", 1.0), ('step', 'am_fenrir', "One more step, and you lose.", 1.0), ('comes', 'am_fenrir', "Here he comes!", 1.12), ('dont', 'am_fenrir', "So don't push back.", 1.05), ('move', 'am_fenrir', "Move.", .9), ('win', 'am_fenrir', "You win!", 1.05), ('good', 'bm_george', "Good. Now, fight the champion.", .95)]; info = {}
for n, v, s, sp in L:
    x, sr = k.create(s, voice=v, speed=sp, lang='en-us'); i = np.where(np.abs(x) > .01)[0]; x = x[max(0, i[0] - 200): i[-1] + 1200]; x *= .1 / np.sqrt(np.mean(x ** 2)); h = sr // 30; e = [float(np.sqrt(np.mean(x[a:a + h] ** 2))) for a in range(0, len(x), h)]; m = max(e); sf.write(f'{D}/audio/{n}.wav', x / max(1, np.abs(x).max()), sr); info[n] = dict(text=s, len=round(len(x) / sr, 3), env=[round(q / m, 2) for q in e]); print(n, info[n]['len'])
json.dump(info, open(D + '/audio/lens.json', 'w'))
