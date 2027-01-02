"""Puts the voices together: narrator B and the people, nothing stretched. voice.py <folder with the raw takes>  (run in videos/one-bullet with the kit's python)
Writes audio/vo.wav. PLAN: take, first word, last word (None = to the end), half tones, pause after it in seconds, louder in dB."""
import sys, json, numpy as np, soundfile as sf; sys.path.insert(0, '../../channel/voices'); from clean import clean, level
V = sys.argv[1] + '/'; S = 48000; PLAN = json.load(open('voice-plan.json'))['pieces']; out = [np.zeros(int(.12 * S))]; cache = {}
def piece(f, a, b, semi, gap=.24):
    x, sr = sf.read(V + f + '.wav'); w = json.load(open(V + f + '.words.json')); b = len(w) - 1 if b is None else b; h = int(.01 * sr); E = np.array([np.sqrt(np.mean(x[i:i + h] ** 2)) for i in range(0, len(x), h)])
    def quiet(i):                    # the quietest place between two words
        if i == 0: return 0
        if i == len(w): return len(x)
        k = int((w[i - 1]['s'] + .12) * 100); z = int((w[i]['s'] + .06) * 100); z = max(z, k + 4); return (k + int(np.argmin(np.convolve(E[k:z], np.ones(3) / 3, 'same')))) * h
    return clean(x[quiet(a):quiet(b + 1)], sr, gap, semi)[0]
t = .12
for f, a, b, semi, after, *g in PLAN: g = g[0] if g else 0; y = piece(f, a, b, semi); print(f'{f:12} {t:6.2f} {len(y) / S:5.2f} s'); y *= 10 ** (g / 20); out += [y, np.zeros(int(after * S))]; t += len(y) / S + after
sf.write('audio/vo.wav', level(np.concatenate(out)), S, subtype='FLOAT'); print('length', round(t, 2))
