# Lines of the undo story. python voice.py [id ...] -> audio/<id>.wav and audio/lens.json (cues.json decides when each one starts, in story time)
# The narrator is a mix of two free Kokoro voices, brought to the pace, pitch range and clearness measured on the reference channels (00_BIBLE/study-sound.md).
import json, os, sys, numpy as np, soundfile as sf, espeakng_loader
from kokoro_onnx import Kokoro, EspeakConfig
D = os.path.dirname(os.path.realpath(__file__)); sys.path.insert(0, D + '/../../engine'); from voice_chain import polish
KIT = os.path.realpath(D + '/../../../animation-skills/kit'); os.makedirs(D + '/audio', exist_ok=True)
k = Kokoro(KIT + '/models/kokoro-v1.0.onnx', KIT + '/models/voices-v1.0.bin', espeak_config=EspeakConfig(lib_path=espeakng_loader.get_library_path(), data_path=espeakng_loader.get_data_path()))
mixv = lambda q: sum(k.get_voice_style(v) * w for v, w in q.items())
V = {'N': (mixv({'am_fenrir': .6, 'am_liam': .4}), 'en-us', 1.05, {}), 'G': (mixv({'bm_lewis': .7, 'bm_george': .3}), 'en-gb', .92, dict(pres=4, air=3.5, body=3)), 'B': (mixv({'am_liam': .55, 'am_puck': .45}), 'en-us', 1.12, dict(body=0))}
# id, who, words, pitch (1 = normal; higher = more excited, lower = quieter), seconds it may take
L = [('hook', 'N', "You have one undo button. And today, you already used it.", 1.03, 2.70),
 ('nine', 'N', "Eight days earlier, your grandpa puts it next to your breakfast.", 1.0, 2.85),
 ('rule', 'G', "One press takes back one minute. Once a day.", 1.0, 2.75), ('waste', 'G', "Don't waste it.", .97, 1.0),
 ('strange', 'N', "Grandpa is a little strange. He grabs things before they fall.", 1.02, 3.15),
 ('stop', 'N', "And every morning, he stands at your bus stop. For no reason. Everybody laughs at him.", 1.01, 4.45),
 ('one', 'N', "Day one. You call your teacher...", 1.0, 1.42), ('mom', 'B', "Mom?", 1.04, .4), ('undo1', 'N', "Undo.", 1.0, .5),
 ('only', 'N', "Nobody laughs. Nobody remembers. Only you.", .98, 2.3),
 ('four', 'N', "Day four. You wave at a girl. She was waving at someone else.", 1.04, 2.75), ('undo2', 'N', "Undo.", 1.03, .5),
 ('sorry', 'N', "Soon, you stop being careful. You stop saying sorry. Why would you?", 1.01, 3.3),
 ('nine2', 'N', "Day nine. Juice on your shirt. Undo.", 1.03, 1.75), ('silly', 'N', "Your one undo, gone before eight o'clock.", 1.0, 1.72),
 ('truck', 'N', "Then you step into the road, and you don't look.", .98, 1.95), ('press', 'N', "You press it.", 1.05, .75), ('nothing', 'N', "Nothing.", .94, .6),
 ('hand', 'N', "But this time, there's a hand on your hood.", .99, 1.78), ('how', 'B', "How did you know?", 1.0, 0.76),
 ('mine', 'G', "I never used mine on a shirt.", .98, 1.95),
 ('truth', 'N', "The kettle. The bus stop. Every single morning.", .97, 2.32), ('wait', 'N', "He was never strange. He'd already seen what happens.", .96, 2.55),
 ('next', 'N', "The next day, Grandpa reaches for his tea.", 1.02, 2.1), ('already', 'G', "You used it already?", 1.05, 1.2), ('worth', 'B', "Worth it.", .97, .65)]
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
