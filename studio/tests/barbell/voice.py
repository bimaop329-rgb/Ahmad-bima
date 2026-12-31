# Lines of the barbell scene (Laughed At, scene 3). python voice.py [id ...] -> audio/<id>.wav and audio/lens.json (cues.json decides when each one starts)
# The narrator is a mix of two free Kokoro voices, brought to the pace, pitch range and clearness measured on the reference channels (00_BIBLE/study-sound.md).
import json, os, sys, numpy as np, soundfile as sf, espeakng_loader
from kokoro_onnx import Kokoro, EspeakConfig
D = os.path.dirname(os.path.realpath(__file__)); sys.path.insert(0, D + '/../../engine'); from voice_chain import polish
KIT = os.path.realpath(D + '/../../../animation-skills/kit'); os.makedirs(D + '/audio', exist_ok=True)
k = Kokoro(KIT + '/models/kokoro-v1.0.onnx', KIT + '/models/voices-v1.0.bin', espeak_config=EspeakConfig(lib_path=espeakng_loader.get_library_path(), data_path=espeakng_loader.get_data_path()))
mixv = lambda q: sum(k.get_voice_style(v) * w for v, w in q.items())
V = {'N': (mixv({'am_fenrir': .6, 'am_liam': .4}), 'en-us', 1.05, {}), 'M': (mixv({'am_michael': .6, 'am_puck': .4}), 'en-us', 1.02, {}), 'B': (mixv({'am_liam': .55, 'am_puck': .45}), 'en-us', 1.12, dict(body=0))}
# id, who, words, pitch, seconds it may take
L = [('ladies', 'M', "Ladies and gentlemen!", 1.04, 1.3), ('brother', 'M', "My little brother will now lift the teacher's barbell!", 1.02, 2.45),
 ('kilos', 'N', "A hundred and fifty kilos.", 1.0, 1.3), ('people', 'N', "Three hundred and twelve people.", 1.0, 1.45),
 ('pull', 'N', "You pull.", 1.03, .55), ('nothing', 'N', "Nothing moves.", .97, .8), ('harder', 'N', "You pull harder.", 1.05, .95),
 ('rip', 'N', "And your shorts rip.", .98, 1.15), ('back', 'N', "From the front to the back.", .95, 1.3),
 ('laugh', 'N', "Three hundred and twelve people laugh at you.", 1.0, 2.15), ('up', 'N', "And the bar goes up.", 1.04, 1.1),
 ('did', 'B', "Did I do that?", 1.02, .8), ('some', 'N', "Then somebody claps.", .98, 1.1), ('all', 'N', "Then all of them.", 1.02, .95),
 ('best', 'N', "It's the best sound you have ever heard.", 1.0, 1.95), ('four', 'N', "It lasts four seconds.", .96, 1.25),
 ('wake', 'N', "You wake up on the floor.", .97, 1.25), ('over', 'N', "Max is standing over you, white as paper, screaming at the whole school.", 1.02, 3.6),
 ('stop', 'M', "Stop clapping! Stop it!", 1.1, 1.5), ('wow', 'N', "Wow, you think.", .99, .85), ('give', 'N', "He can't even give me this.", .97, 1.35)]
F = D + '/audio/lens.json'; info = json.load(open(F)) if len(sys.argv) > 1 else {}
def trim(x, sr): i = np.where(np.abs(x) > .012 * np.abs(x).max() / .5)[0]; return x[max(0, i[0] - int(.008 * sr)): i[-1] + int(.05 * sr)]
for n, who, s, p, want in L:
    if len(sys.argv) > 1 and n not in sys.argv[1:]: continue
    st, lang, base, o = V[who]; r = p * base; sp = 1.12
    for _ in range(3):   # speak it again until it fits its place, never faster than people can follow
        x, sr = k.create(s, voice=st, speed=float(np.clip(sp, .8, 1.45)), lang=lang); x = trim(x, sr); d = len(x) / sr / r
        if abs(d - want) < .05: break
        sp *= d / want
    x = np.interp(np.arange(0, len(x) - 1, r), np.arange(len(x)), x); x, sr = polish(x, sr, **o); f = int(.006 * sr); x[:f] *= np.linspace(0, 1, f); x[-4 * f:] *= np.linspace(1, 0, 4 * f)
    h = sr // 30; e = [float(np.sqrt(np.mean(x[a:a + h] ** 2))) for a in range(0, len(x), h)]; m = max(e); sf.write(f'{D}/audio/{n}.wav', x / max(1, np.abs(x).max()), sr); info[n] = dict(text=s, len=round(len(x) / sr, 3), env=[round(q / m, 2) for q in e]); print(n, info[n]['len'], 'wanted', want, 'speed', round(sp, 2), flush=True)
print('total', round(sum(q['len'] for q in info.values()), 1)); json.dump(info, open(F, 'w'))
