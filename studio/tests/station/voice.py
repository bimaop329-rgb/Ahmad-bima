# Lines of the station test. python voice.py -> audio/<id>.wav and audio/lens.json (the scene decides when each one starts)
import json, os, numpy as np, soundfile as sf, espeakng_loader
from kokoro_onnx import Kokoro, EspeakConfig
D = os.path.dirname(os.path.realpath(__file__)); KIT = os.path.realpath(D + '/../../../animation-skills/kit'); os.makedirs(D + '/audio', exist_ok=True)
k = Kokoro(KIT + '/models/kokoro-v1.0.onnx', KIT + '/models/voices-v1.0.bin', espeak_config=EspeakConfig(lib_path=espeakng_loader.get_library_path(), data_path=espeakng_loader.get_data_path()))
L = [('last', 'am_fenrir', "The last train leaves in ten seconds.", 1.12), ('run', 'am_fenrir', "So you run!", 1.1), ('jump', 'am_fenrir', "You jump!", 1.1), ('duck', 'am_fenrir', "You duck!", 1.1), ('dive', 'am_fenrir', "And you dive!", 1.05), ('made', 'am_fenrir', "You made it.", 1.0), ('lock', 'am_fenrir', "Then the doors lock behind you.", 1.05), ('welcome', 'bm_george', "Welcome back.", .88), ('never', 'am_fenrir', "But you've never been here before.", .98)]; info = {}
for n, v, s, sp in L:
    x, sr = k.create(s, voice=v, speed=sp, lang='en-us'); i = np.where(np.abs(x) > .01)[0]; x = x[max(0, i[0] - 200): i[-1] + 1200]; x *= .1 / np.sqrt(np.mean(x ** 2)); h = sr // 30; e = [float(np.sqrt(np.mean(x[a:a + h] ** 2))) for a in range(0, len(x), h)]; m = max(e); sf.write(f'{D}/audio/{n}.wav', x / max(1, np.abs(x).max()) , sr); info[n] = dict(text=s, len=round(len(x) / sr, 3), env=[round(q / m, 2) for q in e]); print(n, info[n]['len'])
json.dump(info, open(D + '/audio/lens.json', 'w'))
