# Narration of the look test. python voice.py  -> audio/voice.wav + audio/lines.json (start, end, loudness per frame)
import json, os, numpy as np, soundfile as sf, espeakng_loader
from kokoro_onnx import Kokoro, EspeakConfig
D = os.path.dirname(os.path.realpath(__file__)); KIT = os.path.realpath(D + '/../../../animation-skills/kit')
k = Kokoro(KIT + '/models/kokoro-v1.0.onnx', KIT + '/models/voices-v1.0.bin', espeak_config=EspeakConfig(lib_path=espeakng_loader.get_library_path(), data_path=espeakng_loader.get_data_path()))
N, COLE, VIC = 'am_fenrir', 'am_puck', 'bm_george'
L = [('wake', N, "You wake up on a train.", 1.04, .22), ('remember', N, "You don't remember getting on.", 1.08, .4), ('nine', N, "There are nine people in this carriage.", 1.1, .22), ('nostops', N, "No driver. And no stops.", 1.02, .4),
 ('tunnel', N, "Then the train hits a tunnel, and every light goes out.", 1.08, 1.7), ('four', N, "Four seconds. That's all it takes.", 1.04, .75), ('eight', N, "Because when the lights come back on, there are eight.", 1.08, .4),
 ('cole', COLE, "Where's Ada? She was right there!", 1.12, .25), ('victor', VIC, "Count again.", .95, .35), ('nobody', N, "Nobody screamed. Nobody moved.", 1.06, .3), ('ticket', N, "And on your ticket, there's a line that wasn't there before.", 1.1, .45), ('left', N, "Eight tunnels left.", .96, 1.6)]
out, info, t = [np.zeros(int(.6 * 24000))], [], .6
for n, v, s, sp, gap in L:
    x, sr = k.create(s, voice=v, speed=sp, lang='en-us'); i = np.where(np.abs(x) > .01)[0]; x = x[max(0, i[0] - 400): i[-1] + 1200]; x = x * (.09 / (np.sqrt(np.mean(x ** 2)) + 1e-9)) ** .8; h = sr // 30; e = [float(np.sqrt(np.mean(x[a:a + h] ** 2))) for a in range(0, len(x), h)]; m = max(e); info.append(dict(id=n, who=v, text=s, start=round(t, 3), end=round(t + len(x) / sr, 3), env=[round(a / m, 2) for a in e])); out += [x, np.zeros(int(gap * sr))]; t += len(x) / sr + gap
x = np.concatenate(out); sf.write(D + '/audio/voice.wav', x / np.abs(x).max() * .9, 24000); json.dump(dict(total=round(t, 3), lines=info), open(D + '/audio/lines.json', 'w')); [print(l['id'], l['start'], l['end']) for l in info]; print(t)
