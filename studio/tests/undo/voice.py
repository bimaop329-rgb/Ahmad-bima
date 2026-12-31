# Lines of the undo story. python voice.py -> audio/<id>.wav and audio/lens.json (cues.json decides when each one starts)
import json, os, numpy as np, soundfile as sf, espeakng_loader
from kokoro_onnx import Kokoro, EspeakConfig
D = os.path.dirname(os.path.realpath(__file__)); KIT = os.path.realpath(D + '/../../../animation-skills/kit'); os.makedirs(D + '/audio', exist_ok=True)
k = Kokoro(KIT + '/models/kokoro-v1.0.onnx', KIT + '/models/voices-v1.0.bin', espeak_config=EspeakConfig(lib_path=espeakng_loader.get_library_path(), data_path=espeakng_loader.get_data_path()))
N, G, B = 'am_fenrir', 'bm_lewis', 'am_puck'
L = [('hook', N, "You have one undo button. And today, you already used it.", 1.02),
 ('nine', N, "Eight days earlier, your grandpa puts it next to your breakfast.", 1.1),
 ('rule', G, "One press takes back one minute. Once a day.", .95), ('waste', G, "Don't waste it.", .9),
 ('strange', N, "Grandpa is a little strange. He grabs things before they fall.", 1.1),
 ('stop', N, "And every morning, he stands at your bus stop. For no reason. Everybody laughs at him.", 1.1),
 ('one', N, "Day one. You call your teacher...", 1.08), ('mom', B, "Mom?", 1.0), ('undo1', N, "Undo.", 1.0),
 ('only', N, "Nobody laughs. Nobody remembers. Only you.", 1.08),
 ('four', N, "Day four. You wave at a girl. She was waving at someone else.", 1.1), ('undo2', N, "Undo.", 1.0),
 ('sorry', N, "Soon, you stop being careful. You stop saying sorry. Why would you?", 1.08),
 ('nine2', N, "Day nine. Juice on your shirt. Undo.", 1.06), ('silly', N, "Your one undo, gone before eight o'clock.", 1.08),
 ('truck', N, "Then you step into the road, and you don't look.", 1.02), ('press', N, "You press it.", 1.0), ('nothing', N, "Nothing.", .92),
 ('hand', N, "But this time, there's a hand on your hood.", .98), ('how', B, "How did you know?", 1.0),
 ('mine', G, "I never used mine on a shirt.", .88),
 ('truth', N, "The kettle. The bus stop. Every single morning.", .96), ('wait', N, "He was never strange. He'd already seen what happens.", .96),
 ('next', N, "The next day, Grandpa reaches for his tea.", 1.0), ('already', G, "You used it already?", .95), ('worth', B, "Worth it.", .95)]; info = {}
for n, v, s, sp in L:
    x, sr = k.create(s, voice=v, speed=sp, lang='en-gb' if v == G else 'en-us')
    if v == G: x = np.interp(np.arange(0, len(x), .93), np.arange(len(x)), x)   # a little lower and older
    if v == B: x = np.interp(np.arange(0, len(x), 1.08), np.arange(len(x)), x)  # a little younger
    i = np.where(np.abs(x) > .01)[0]; x = x[max(0, i[0] - 200): i[-1] + 1200]; x *= .1 / np.sqrt(np.mean(x ** 2)); h = sr // 30; e = [float(np.sqrt(np.mean(x[a:a + h] ** 2))) for a in range(0, len(x), h)]; m = max(e); sf.write(f'{D}/audio/{n}.wav', x / max(1, np.abs(x).max()), sr); info[n] = dict(text=s, len=round(len(x) / sr, 3), env=[round(q / m, 2) for q in e]); print(n, info[n]['len'])
print('total', round(sum(q['len'] for q in info.values()), 1)); json.dump(info, open(D + '/audio/lens.json', 'w'))
